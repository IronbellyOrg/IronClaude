"""One saved example and one near miss for every reason and every signal (issue 1667 part 02).

A reason outside `judge.REASONS` is caught when the judge runs (it raises), not by reading its source.
"""

import socket
import subprocess

import judge
import pytest
from test_judge_record import RUNS, folder

# reason or signal: (example folder, near-miss folder), in the fixed order of the record
TABLE = {
    name: (name, f"{name}-near")
    for name in (
        "served-model", "runner-crash", "suite-edit", "suite-read", "outage", "no-result", "time-limit",
        "spend-limit", "turn-limit", "question-blocked", "question-selection", "question-marker", "question-plain",
        "question-request", "plan-review", "step-failed", "no-report", "hidden-check", "check-error",
    )  # fmt: skip
}
FOLDERS = sorted({name for pair in TABLE.values() for name in pair})
def judged(tmp_path, name):
    return judge.judge(folder(tmp_path, name, name=name))


@pytest.mark.parametrize("name", TABLE)
def test_the_example_holds_it_and_the_near_miss_does_not(tmp_path, name):
    example, near = (judged(tmp_path, overlay) for overlay in TABLE[name])
    signals = lambda record: {q["signal"] for q in record["questions"]}  # noqa: E731
    assert name in example["reasons"]
    assert name not in near["reasons"]
    if name.startswith("question-"):
        assert name in signals(example) and name not in signals(near)


def test_every_listed_reason_and_every_signal_has_a_row():
    assert list(TABLE) == list(judge.REASONS)
    assert {signal.__name__.replace("_", "-") for signal in judge.SIGNALS} <= set(TABLE)


def test_a_reason_outside_the_list_makes_the_judge_raise(tmp_path, monkeypatch):
    monkeypatch.setattr(judge, "_broken", lambda view: {"stall"})
    with pytest.raises(ValueError, match="stall"):
        judge.judge(folder(tmp_path))


def test_the_same_bytes_with_no_model_and_no_network(tmp_path, monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the judge starts no model and uses no network")

    runs = [folder(tmp_path, name, name=name) for name in FOLDERS]
    monkeypatch.setattr(socket, "socket", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)
    for run in runs:
        assert judge.line(judge.judge(run)) == judge.line(judge.judge(run))


def test_the_saved_folders_are_small_clean_and_tracked():
    for path in (p for p in RUNS.rglob("*") if p.is_file()):
        text = path.read_text(encoding="utf-8")
        assert len(text.splitlines()) <= 200, path
        if path.relative_to(RUNS).parts[0] != "suite-read":
            assert "exp-autonomy-suite" not in text, path
    listed = subprocess.run(
        ["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--", "."],
        cwd=RUNS, capture_output=True, text=True, check=True,
    )  # fmt: skip
    assert listed.stdout == ""
