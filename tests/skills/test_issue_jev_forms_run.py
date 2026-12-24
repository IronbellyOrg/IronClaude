"""Offline tests of the runner of issue 1731: a fake transport, no network."""

from __future__ import annotations

import importlib.util
import io
import json
import sys
import urllib.error
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / ".dev/issues/1731/research"


def _load(name: str, path: Path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


runner = _load("jev1731_run", RESEARCH / "jevrun.py")
made = _load(
    "jev1731_score_fixtures",
    Path(__file__).with_name("test_issue_jev_forms_score.py"),
)
jevscore, forms = runner.jevscore, runner.forms

ADDRESS, KEY = "https://jev.invalid/v1", "made-up-key-value"


class Jev:
    """Answers high for the targets; records each body; can refuse with a status."""

    def __init__(self, status: int | None = None, tokens: int = 100):
        self.status, self.tokens, self.bodies = status, tokens, []

    def __call__(self, url, headers, data, timeout):
        self.bodies.append(data)
        if self.status:
            raise urllib.error.HTTPError(url, self.status, "no", {}, io.BytesIO(b""))
        body = json.loads(data)
        answers = {
            qid: {"noul": 0.9 if qid.split("_")[0] in ("i2", "i3", "i10") else 0.01}
            for qid in body["questions"]
        }
        return json.dumps(
            {
                "model": body["model"],
                "usage": {"input_tokens": self.tokens, "output_tokens": 1},
                "answers": answers,
            }
        ).encode()


class Run:
    def __init__(self, tmp_path, monkeypatch, **data):
        self.research = tmp_path / "research"
        self.data = made.study_data(tmp_path, **data)
        self.monkeypatch = monkeypatch
        monkeypatch.setenv("JEV_API_URL", ADDRESS)
        monkeypatch.setenv("JEV_API_KEY", KEY)
        self.jev = self.serve()

    def serve(self, **kwargs) -> Jev:
        self.jev = Jev(**kwargs)
        self.monkeypatch.setattr(runner.study, "http_post", self.jev)
        return self.jev

    def __call__(self, *argv: str) -> int:
        return runner.main([*argv, "--data", str(self.data)], research=self.research)

    def send(self, *argv: str, step: str = "sample", letters: str = "B") -> int:
        return self("send", "--step", step, "--forms", letters, *argv)

    def saved(self, form="B", step="sample") -> list[Path]:
        return sorted((self.research / "data/results" / form / step).glob("*.json"))


@pytest.fixture
def run(tmp_path, monkeypatch):
    return Run(tmp_path, monkeypatch)


@pytest.fixture
def long_run(tmp_path, monkeypatch):
    """400 issues: 13 requests on the full list, so two waves."""
    return Run(tmp_path, monkeypatch, numbers=range(1, 401))


@pytest.mark.parametrize("status", [402, 429])
def test_a_refusal_stops_after_one_wave_and_nothing_is_sent_twice(long_run, status):
    assert long_run("freeze") == 0
    jev = long_run.serve(status=status)
    assert long_run.send(step="full") == 1
    assert len(jev.bodies) == 8 and len(set(jev.bodies)) == 8
    assert long_run.saved(step="full") == []
    assert runner.spent(long_run.research) > 0  # no usage reported: the estimates


def test_a_rerun_sends_only_the_missing_checks(tmp_path, monkeypatch):
    run = Run(tmp_path, monkeypatch, second=True)
    assert run("freeze") == 0
    assert run.send("--first", "1") == 0
    first = len(run.jev.bodies)
    assert [p.name for p in run.saved()] == ["s0-500.json"]
    run.serve()
    assert run.send() == 0
    assert len(run.jev.bodies) == 1 and first == 2
    assert [p.name for p in run.saved()] == ["holdout-600.json", "s0-500.json"]
    run.serve()
    assert run.send() == 0
    assert run.jev.bodies == []


@pytest.mark.parametrize("limit", ["SAMPLE_FORM_TOKENS", "ALL_STEPS_TOKENS"])
def test_a_send_over_a_limit_sends_nothing(run, monkeypatch, limit):
    assert run("freeze") == 0
    monkeypatch.setattr(jevscore, limit, 10)
    assert run.send() == 2
    assert run.jev.bodies == [] and runner.entries(run.research) == []


def test_a_wave_that_would_pass_a_limit_is_not_sent(long_run, monkeypatch):
    assert long_run("freeze") == 0
    jev = long_run.serve(tokens=10_000_000)  # far above the estimate
    monkeypatch.setattr(jevscore, "ALL_STEPS_TOKENS", 80_000_001)
    assert long_run.send(step="full") == 1
    assert len(jev.bodies) == 8


@pytest.mark.parametrize("changed", ["pools/s0.json", "cases/s0/p500-2/description.md"])
def test_a_changed_frozen_file_blocks_a_send(run, capsys, changed):
    assert run("freeze") == 0
    path = run.data / changed
    path.write_text(path.read_text() + "\n")
    assert run.send() == 2
    assert run.jev.bodies == []
    assert f"data/{changed}" in capsys.readouterr().err


def test_dry_run_sends_nothing_and_needs_no_freeze(run, monkeypatch, capsys):
    monkeypatch.delenv("JEV_API_KEY")
    monkeypatch.setattr(jevscore, "ALL_STEPS_TOKENS", 10)
    assert run.send("--dry-run", letters="BCDEF") == 0
    assert run.jev.bodies == [] and not run.research.exists()
    out = capsys.readouterr().out
    assert "form D: checks=1" in out and "estimated_tokens=" in out


def test_the_estimate_of_d_counts_pass_two_for_every_issue(run):
    (check,) = jevscore.load_checks(run.data)
    both = [runner.build("D", check, "full", stage) for stage in (1, 2)]
    assert [len(r[0][1]) for r in both] == [32, 96]
    assert runner.estimate(runner.planned("D", check, "full")) == runner.estimate(
        both[0] + both[1]
    )


def test_neither_key_nor_address_reaches_output_or_files(run, capsys):
    assert run("freeze") == 0
    assert run.send() == 0
    run.serve(status=500)
    assert run.send(step="full") == 1
    seen = capsys.readouterr()
    written = "".join(p.read_text() for p in run.research.rglob("*") if p.is_file())
    for text in (seen.out, seen.err, written):
        assert KEY not in text and "jev.invalid" not in text
    assert (run.research / "data/.gitignore").read_text() == "*\n"


def test_score_reads_what_send_saved(run, capsys):
    assert run("freeze") == 0
    assert run.send(letters="BD") == 0
    sizes = (run.research / "sizes.jsonl").read_text().splitlines()
    assert json.loads(sizes[0])["forms"] == "BD"
    record = json.loads(run.saved("D")[0].read_text())
    assert len(record["passes"]) == 2 and record["seconds"] >= 0
    capsys.readouterr()
    assert run("score") == 0
    out = capsys.readouterr().out
    assert "sample B: checks=1" in out and "sample D: checks=1" in out
    assert f"spent={runner.spent(run.research)}" in out


def test_freeze_again_keeps_the_spent_total_and_resends(run, capsys):
    assert run("freeze") == 0
    assert run("freeze") == 0  # nothing logged yet
    assert run.send() == 0
    total = runner.spent(run.research)
    assert run("freeze") == 2
    assert run("freeze", "--again") == 0
    assert (run.research / "freeze-1.json").is_file()
    assert runner.spent(run.research) == total
    capsys.readouterr()
    assert run("score") == 0
    assert "sample B" not in capsys.readouterr().out
    run.serve()
    assert run.send() == 0
    assert len(run.jev.bodies) == 2


def test_freeze_again_with_a_wrong_folder_keeps_the_freeze(run, tmp_path):
    assert run("freeze") == 0
    assert run.send() == 0
    before = (run.research / "freeze.json").read_bytes()
    run.data = tmp_path / "wrong"
    (run.data / "records").mkdir(parents=True)
    with pytest.raises(SystemExit):
        run("freeze", "--again")
    assert (run.research / "freeze.json").read_bytes() == before
    assert not (run.research / "freeze-1.json").exists()


def test_a_new_issue_with_a_secret_like_line_sends_nothing(run):
    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
    for case in (run.data / "cases/s0").iterdir():
        (case / "description.md").write_text(secretish, encoding="utf-8")
    assert run("freeze") == 0
    assert run.send() == 2
    assert run.jev.bodies == []
