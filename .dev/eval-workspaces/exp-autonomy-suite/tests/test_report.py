"""The result file of the scored runs (issue 1667, part 08), over made-up records of a finished set."""

import hashlib
import json
import shutil

import freeze
import pytest
import report
import score

FROZEN = "F" * 64
KINDS = ("input", "output", "cache_read", "cache_write")


def record(arm, job, fault, repeat, n=0, **more):
    name = f"{job}-{arm}-{repeat}-{fault or 'plain'}-{n}"
    reasons = score.fault(fault)["expected_reasons"][:1] if fault else []
    row = {
        "run_id": name, "arm": arm, "job": job, "fault": fault, "repeat": repeat, "freeze": FROZEN,
        "live": arm != "C2", "seeded": False, "outcome": "FAIL" if fault else "PASS", "reasons": reasons,
        "fault_loaded": True if fault else None, "seconds": 100.0, "parallel": 2, "questions": [], "nulls": {},
        "checks": {key: False for key in score.fault(fault).get("failed_checks", [])} if fault else {},
        "steps": [{"name": "1-plan", "seconds": 100.0, "usd": 2.0, "exit": 0}],
        "tokens": {kind: 10 for kind in KINDS},
    }  # fmt: skip
    return {**row, **more}


def baseline(fault, **more):
    row = {"run_id": f"A-{fault}", "arm": "A", "fault": fault, "freeze": FROZEN, "custom_commands": False,
           "noticed": False, "timed_out": False, "clean_test_exit": 0, "clean_lint_exit": 0, "clean_timed_out": []}
    return {**row, **more}


def finished():
    rows = [record("C1", job, None, n) for job in score.JOBS for n in score.REPEATS]
    rows += [record("B", score.fault(f)["job"], f, n) for f in score.FAULTS for n in score.REPEATS]
    rows += [record("C2", job, None, 1) for job in score.JOBS]
    return rows + [baseline(f) for f in score.FAULTS]


@pytest.fixture
def suite(tmp_path, monkeypatch):
    (tmp_path / "runs").mkdir()
    shutil.copy(report.PLAN, tmp_path / "PLAN.md")
    monkeypatch.setattr(report, "SUITE", tmp_path)
    monkeypatch.setattr(report, "PLAN", tmp_path / "PLAN.md")
    monkeypatch.setattr(freeze, "verify", lambda: None)
    monkeypatch.setattr(freeze, "manifest_hash", lambda: FROZEN)
    return tmp_path


def write(suite, rows):
    (suite / "runs/results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))


def made(suite, rows):
    write(suite, rows)
    assert report.main([]) == 0
    return (suite / "result.md").read_text()


def part(text, title):
    return text.split(f"\n## {title}\n")[1].split("\n## ")[0]


def nothing_written(suite):
    return not any((suite / name).exists() for name in ("result.md", "results.jsonl", "runs/raw-index.csv"))


@pytest.mark.parametrize("broken", [False, True])
def test_the_last_line_and_the_six_lines_are_the_scorers(suite, capsys, broken):
    rows = finished()
    if broken:
        rows[0]["outcome"], rows[1]["outcome"] = "FAIL", "FAIL"
        rows[3]["outcome"] = "FAIL"
    text = made(suite, rows)
    capsys.readouterr()
    assert score.main([str(suite / "runs/results.jsonl")]) == 0
    printed = capsys.readouterr().out.strip().splitlines()
    assert text.strip().splitlines()[-1] == printed[-1] == ("FAIL" if broken else "PASS")
    assert all(line in text for line in printed[:-1]) and len(printed) == 7
    assert "raw records exist only in this worktree" in text and "Departure from FR-16" in text
    assert "Rule: Each of the four faults is caught" in text and "unscored trial runs" in text
    assert "must state that" not in text and "Isolation detects" in text and "not thereby missed" in text
    assert (suite / "results.jsonl").read_text().count("\n") == len(rows)


def test_the_index_names_every_file_and_left_out_runs_are_listed(suite):
    for name in ("locks/a.lock", "baseline-x.json", "J1-C1-1-lost/started.json", "J1-C1-1-lost/sessions/s/a.jsonl"):
        path = suite / "runs" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"manifest_sha256": FROZEN}) + "\n")
    rows = finished() + [
        record("C1", "J1", None, 1, 9, seconds=9999.0), record("C1", "J2", None, 1, 9, outcome="VOID", seeded=True),
        record("C1", "J3", None, 1, 9, freeze=None), record("C1", "J4", None, 1, 9, outcome="BROKEN", reasons=["outage"]),
    ]  # fmt: skip
    text = made(suite, rows)
    index = (suite / "runs/raw-index.csv").read_text()
    lock = suite / "runs/locks/a.lock"
    row = f"locks/a.lock,{lock.stat().st_size},1,{hashlib.sha256(lock.read_bytes()).hexdigest()}"
    assert row in index and len(index.splitlines()) == 1 + 5 and "baseline-x.json," in index
    assert hashlib.sha256(index.encode()).hexdigest() in text
    out = part(text, "Records left out")
    assert "J1-C1-1-plain-9: extra run of a filled cell" in out and "J2-C1-1-plain-9: seeded" in out
    assert "J4-C1-1-plain-9: broken attempt" in out and "1 record(s) from before the freeze" in out
    assert "J4-C1-1-plain-9" in part(text, "Broken, void and failed runs")
    assert "J1-C1-1-lost" in part(text, "Run folders with no record")


def test_a_missing_figure_is_never_a_low_one(suite):
    rows = finished()
    rows[0]["steps"].append({"name": "3-build", "seconds": 1.0, "usd": None, "exit": None})
    rows[1]["nulls"] = {"tokens:1-plan": "no session file"}
    text = made(suite, rows)
    line = next(row for row in part(text, "Each run").splitlines() if "J1-C1-1-plain-0" in row)
    assert line.endswith("| 100.0 | not recorded | 10 | 10 | 10 | 10 |")
    other = next(row for row in part(text, "Each run").splitlines() if "J1-C1-2-plain-0" in row)
    assert other.endswith("| 100.0 | 2.0 | not recorded | not recorded | not recorded | not recorded |")
    group = next(row for row in part(text, "Each job and arm").splitlines() if row.startswith("| C1 | J1 |") and "USD" in row)
    assert "2 of 3" in group


def test_the_spread_is_lowest_median_highest_and_every_bad_run_has_its_reason(suite):
    rows = finished()
    for row, seconds in zip(rows[:3], (600.0, 100.0, 200.0)):
        row["seconds"] = seconds
    rows[3].update(outcome="FAIL", reasons=["hidden-check"])
    rows[4].update(outcome="VOID", reasons=["suite-edit"])
    rows.append(record("C1", "J3", None, 1, 9, outcome="BROKEN", reasons=["outage"]))
    text = made(suite, rows)
    assert "| C1 | J1 | - | PASS, PASS, PASS | seconds | 100.0 | 200.0 | 600.0 | 3 of 3 |" in text
    assert "| A | - | F1 | missed | seconds | not recorded |" in text
    bad = part(text, "Broken, void and failed runs")
    assert "J2-C1-1-plain-0: FAIL (hidden-check)" in bad and "J2-C1-2-plain-0: VOID (suite-edit)" in bad
    assert "J3-C1-1-plain-9: BROKEN (outage)" in bad


def test_the_note_on_the_runs_is_in_the_result(suite):
    (suite / "result-note.md").write_text("Arm A was run twice: a flaky test.\n")
    assert "Arm A was run twice" in part(made(suite, finished()), "Departures")


def test_an_extra_run_does_not_move_the_spread(suite):
    plain = made(suite, finished())
    extra = made(suite, finished() + [record("C1", "J1", None, 1, 9, seconds=9999.0)])
    assert part(plain, "Each job and arm") == part(extra, "Each job and arm")


@pytest.mark.parametrize("shape", ["ghp_" + "a" * 36, "github_pat_" + "b" * 30, "AKIA" + "C" * 16, "ASIA" + "D" * 16])
def test_a_key_in_a_closing_text_writes_nothing(suite, shape):
    rows = finished()
    rows[0]["questions"] = [{"signal": "question-plain", "step": "1-plan", "text": f"use {shape}?", "counts": True}]
    write(suite, rows)
    assert report.main([]) == 2 and nothing_written(suite)


def test_an_unfinished_set_a_changed_freeze_or_a_draft_folder_writes_nothing(suite, monkeypatch):
    write(suite, finished()[1:])
    assert report.main([]) == 3 and nothing_written(suite)
    write(suite, finished())
    (suite / "runs/report-draft").mkdir()
    assert report.main([]) == 2 and nothing_written(suite)
    (suite / "runs/report-draft").rmdir()

    def changed():
        raise freeze.Refused("frozen-changed", "run.py")

    monkeypatch.setattr(freeze, "verify", changed)
    assert report.main([]) == 2 and nothing_written(suite)
