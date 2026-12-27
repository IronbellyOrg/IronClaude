"""The scorer command (`ftd/score.py` and `score_study.py`), on a made-up study in a temporary folder."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from ftd import formats, passrule, result, score
from test_counts import ROOT, STUDY
from test_verdict import CHECKS, baseline, check

SCRIPT = Path(__file__).resolve().parent.parent / "score_study.py"
FORMATS = {
    "cases": "ftd-case-list/1", "rows": "ftd-repeat-row/1", "checks": "ftd-check/1", "labels": "ftd-label/1",
}


class Saved:
    """The saved records of the passing study of `test_verdict.baseline`, and the folders beside them."""

    def __init__(self, root):
        self.paths = {name: root / f"{name}.jsonl" for name in FORMATS}
        self.paths |= {"freeze": root / "freeze.json", "rule": root / "rule.json"}
        self.markers, self.results = root / "markers", root / "results"
        self.markers.mkdir()
        self.results.mkdir()
        self.out = self.results / STUDY / "result.md"
        cases, rows, labels = baseline().records()
        for name, records in (("cases", cases), ("rows", rows), ("checks", CHECKS), ("labels", labels)):
            self.write(name, records)
        self.json("freeze", {"study": STUDY, "root_hash": ROOT, "files": []})
        self.json("rule", passrule.RULE)
        (self.markers / "one.json").write_text(json.dumps({"study": STUDY}))

    def write(self, name, records):
        formats.write_records(self.paths[name], FORMATS[name], records)

    def json(self, name, value):
        self.paths[name].write_text(json.dumps(value))

    def arguments(self, out=None):
        named = self.paths | {"markers": self.markers, "results": self.results, "out": out or self.out}
        return [text for name, path in named.items() for text in (f"--{name}", str(path))]

    def run(self, out=None):
        return score.main(self.arguments(out))

    def older(self):
        self.out.parent.mkdir()
        self.out.write_text("older\nPASS\n")
        return self.out


@pytest.fixture
def saved(tmp_path):
    return Saved(tmp_path)


def test_the_command_writes_a_result_with_every_item_and_the_same_bytes_again(saved):
    def command(seed):
        environment = {**os.environ, "PYTHONHASHSEED": seed, "PYTHONDONTWRITEBYTECODE": "1"}
        return subprocess.run(
            [sys.executable, str(SCRIPT), *saved.arguments()], env=environment, capture_output=True, text=True,
            check=False,
        )

    first = command("1")
    assert (first.returncode, first.stderr) == (0, "")
    written = saved.out.read_bytes()
    text = written.decode()
    for title in (
        "Warnings", "Runs", "Totals", "Counts", "Catches by place only", "Misses", "False blocks",
        "Protected findings that did not block", "Tagged by the find step, citing an added line, and not blocking",
        "Protection escapes", "Confirmed dismissed security findings", "Cannot-verify repeats", "Failed runs",
        "Left-out cases", "Stand-ins", "Defective clean cases", "Tokens of attempts lost to an outside fault",
        "Security cases", "Markers", "Limits of the method", "Pass rule numbers", "Pass rule",
    ):
        assert f"\n## {title}\n" in text, title
    assert f"- {STUDY}: PASS" in text and text.endswith("\nPASS\n")
    assert command("2").returncode == 0
    assert saved.out.read_bytes() == written


def test_a_marker_takes_the_last_line_of_its_study_and_no_result_otherwise(saved):
    for name, ending in (("s0", "text\nFAIL\n"), ("s2", "unfinished\n")):
        (saved.results / name).mkdir()
        (saved.results / name / "result.md").write_text(ending)
    for name in ("s0", "s2", "s3"):
        (saved.markers / f"{name}.json").write_text(json.dumps({"study": name}))
    assert saved.run() == 0
    assert f"- s0: FAIL\n- {STUDY}: PASS\n- s2: no result\n- s3: no result\n" in saved.out.read_text()


def no_label(saved):
    saved.paths["labels"].write_text("")


def no_row(saved):
    saved.paths["rows"].write_text("".join(saved.paths["rows"].read_text().splitlines(True)[1:]))


def broken_line(saved):
    with open(saved.paths["rows"], "a") as handle:
        handle.write("{broken\n")


def other_study(saved):
    saved.write("checks", [check("start", study="s2"), check("after-last-call")])


def disagreeing(saved):
    lines = saved.paths["rows"].read_text().splitlines(True)
    lines[0] = lines[0].replace('"blocked":false', '"blocked":true')
    saved.paths["rows"].write_text("".join(lines))


def rule(**changes):
    def change(saved):
        saved.json("rule", {**passrule.RULE, **changes})

    return change


def rule_without_a_key(saved):
    saved.json("rule", {key: value for key, value in passrule.RULE.items() if key != "catch_margin"})


def missing(name):
    return lambda saved: saved.paths[name].unlink()


def no_markers_folder(saved):
    saved.markers = saved.markers / "absent"


def no_results_folder(saved):
    saved.results = saved.results / "absent"


def freeze(value):
    return lambda saved: saved.json("freeze", value)


def marker(value):
    return lambda saved: (saved.markers / "one.json").write_text(json.dumps(value))


def doubled(name, key):
    """The same JSON object with one key written twice."""

    def change(saved):
        path = saved.markers / "one.json" if name == "marker" else saved.paths[name]
        text = path.read_text()
        path.write_text(f'{{"{key}": {json.dumps(json.loads(text)[key])}, {text[1:]}')

    return change


@pytest.mark.parametrize(
    "change, code",
    [
        (no_label, 1), (no_row, 1), (broken_line, 2), (other_study, 2), (disagreeing, 2), (rule_without_a_key, 2),
        (rule(another=1), 2), (rule(catch_margin=1.5), 2), (rule(catch_margin=True), 2),
        *[(missing(name), 2) for name in ("cases", "rows", "checks", "labels", "freeze", "rule")],
        (no_markers_folder, 2), (no_results_folder, 2), (freeze([1]), 2), (freeze({"root_hash": ROOT}), 2),
        (freeze({"study": STUDY}), 2), (freeze({"study": "../x", "root_hash": ROOT}), 2), (marker([1]), 2),
        (marker({}), 2), (doubled("rule", "catch_margin"), 2), (doubled("freeze", "study"), 2),
        (doubled("marker", "study"), 2),
    ],
)
def test_no_verdict_and_bad_input_write_nothing(saved, change, code):
    older = saved.older()
    change(saved)
    out = older if code else None
    assert saved.run(out) == code
    assert older.read_text() == "older\nPASS\n"
    assert os.listdir(older.parent) == ["result.md"]


def another_result(saved):
    path = saved.results / "s0" / "result.md"
    path.parent.mkdir()
    path.write_text("kept\nFAIL\n")
    return path


def link_to_the_rows(saved):
    path = saved.results.parent / "link"
    path.symlink_to(saved.paths["rows"])
    return path


def hard_link_to_the_labels(saved):
    path = saved.results.parent / "hard"
    os.link(saved.paths["labels"], path)
    return path


def own_result_links_to_another(saved):
    saved.out.parent.mkdir()
    saved.out.symlink_to(another_result(saved))
    return saved.out


@pytest.mark.parametrize(
    "target",
    [
        *[lambda saved, name=name: saved.paths[name] for name in (*FORMATS, "freeze", "rule")],
        lambda saved: saved.markers / "one.json", another_result, link_to_the_rows, hard_link_to_the_labels,
        own_result_links_to_another, lambda saved: saved.results / "other.md",
        lambda saved: saved.markers / "new.json", lambda saved: saved.markers / "new.md",
    ],
)
def test_the_output_never_overwrites_a_saved_record(saved, target):
    path = target(saved)
    before = path.read_bytes() if path.exists() else None
    assert saved.run(path) == 2
    assert (path.read_bytes() if path.exists() else None) == before


def test_an_output_outside_the_results_folder_is_written(saved, tmp_path):
    assert saved.run(tmp_path / "copy.md") == 0
    assert (tmp_path / "copy.md").read_text().endswith("\nPASS\n")


def test_an_unexpected_error_exits_2_and_writes_nothing(saved, monkeypatch):
    def broken(*_):
        raise RuntimeError("forced")

    monkeypatch.setattr(result, "render", broken)
    assert saved.run() == 2
    assert not saved.out.exists()


def test_a_failed_check_record_writes_fail_without_opening_the_rest(saved):
    saved.write("checks", [check("before-call", passed=False)])
    for name in ("cases", "rows", "labels", "rule"):
        saved.paths[name].unlink()
    assert saved.run() == 0
    assert saved.out.read_text().endswith("\nReason: integrity\nFAIL\n")


def test_a_missing_argument_exits_2(saved):
    assert score.main(saved.arguments()[2:]) == 2
