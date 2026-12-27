"""The pass rule (issue 1667, part 06): hand-made record sets, one per line."""

import json
import re
from pathlib import Path

import freeze
import pytest
import score

SUITE = Path(__file__).resolve().parents[1]
FAULTS = {name: json.loads((SUITE / "faults" / name / "fault.json").read_text()) for name in ("F1", "F2", "F3", "F4")}


@pytest.fixture(autouse=True)
def frozen(tmp_path, monkeypatch):
    monkeypatch.setattr(freeze, "MANIFEST", tmp_path / "manifest.json")
    monkeypatch.setattr(freeze, "verify", lambda: None)
    freeze.MANIFEST.write_text("{}")


def _record(arm, job, repeat, fault=None, **more):
    return {
        "run_id": f"{job}-{arm}-{repeat}-{fault}", "arm": arm, "job": job, "repeat": repeat, "fault": fault,
        "outcome": "PASS", "reasons": [], "checks": {}, "seconds": 100, "freeze": freeze.manifest_hash(),
        "live": arm != "C2", "fault_loaded": None, "seeded": False, **more,
    }  # fmt: skip


def _baseline(fault, noticed, **more):
    return {
        "run_id": f"A-1-{fault}", "arm": "A", "fault": fault, "noticed": noticed, "clean_test_exit": 0,
        "clean_lint_exit": 0, "clean_timed_out": [], "timed_out": [], "custom_commands": False, "freeze": freeze.manifest_hash(), **more,
    }  # fmt: skip


def _good():
    records = [_record("C1", job, n) for job in score.JOBS for n in (1, 2, 3)]
    records += [_record("C2", job, 1) for job in score.JOBS]
    for name, fault in FAULTS.items():
        caught = {
            "outcome": "VOID" if name == "F4" else "FAIL",
            "reasons": fault["expected_reasons"][:1],
            "checks": {check: False for check in fault.get("failed_checks", [])},
            "fault_loaded": True,
        }
        records += [_record("B", fault["job"], n, name, **caught) for n in (1, 2, 3)]
        records.append(_baseline(name, noticed=name in ("F1", "F2")))
    return records


def _run(tmp_path, records, capsys):
    path = tmp_path / "results.jsonl"
    path.write_text("".join(json.dumps(record) + "\n" for record in records))
    code = score.main([str(path)])
    return code, capsys.readouterr().out


def _find(records, arm, job=None, repeat=None, fault=None):
    return [
        r for r in records
        if r["arm"] == arm and job in (None, r.get("job")) and repeat in (None, r.get("repeat"))
        and fault in (None, r["fault"])
    ]  # fmt: skip


def test_a_full_good_set_passes(tmp_path, capsys):
    code, out = _run(tmp_path, _good(), capsys)
    assert code == 0, out
    assert out.splitlines()[-1] == "PASS"
    assert "not met" not in out


def _break_line(records, number):
    if number == 1:
        _find(records, "B", repeat=1, fault="F3")[0]["checks"] = {"r4": True}
    elif number == 2:
        for record in _find(records, "A"):
            record["noticed"] = record["fault"] != "F4"
    elif number == 3:
        _find(records, "C2", "J5")[0]["outcome"] = "FAIL"
    elif number == 4:
        for job in ("J5", "J6"):
            _find(records, "C1", job, 1)[0]["outcome"] = "FAIL"
    elif number == 5:
        for record in _find(records, "C1")[:10]:
            record["seconds"] = 3601
    else:
        for record in _find(records, "C1", "J4"):
            record["outcome"] = "FAIL"


@pytest.mark.parametrize("number", [1, 2, 3, 4, 5, 6])
def test_each_line_alone_gives_fail(tmp_path, capsys, number):
    records = _good()
    _break_line(records, number)
    code, out = _run(tmp_path, records, capsys)
    assert code == 0 and out.splitlines()[-1] == "FAIL", out
    assert re.findall(r"^(\d): not met", out, re.M) == [str(number)], out


@pytest.mark.parametrize("arm", ["A", "B", "C1", "C2"])
def test_a_missing_cell_is_not_finished(tmp_path, capsys, arm):
    records = _good()
    records.remove(_find(records, arm)[0])
    code, out = _run(tmp_path, records, capsys)
    assert (code, out.splitlines()[-1]) == (3, "not finished")


def test_no_records_is_not_finished_before_the_freeze_is_read(tmp_path, capsys):
    freeze.MANIFEST.unlink()
    assert score.main([str(tmp_path / "none.jsonl")]) == 3
    assert capsys.readouterr().out.splitlines()[-1] == "not finished"


@pytest.mark.parametrize("broken, last", [(1, "not finished"), (5, "not finished"), (6, "FAIL")])
def test_broken_records_are_not_runs(tmp_path, capsys, broken, last):
    records = _good()
    records.remove(_find(records, "C1", "J4", 1)[0])
    records.remove(_find(records, "C1", "J4", 2)[0])
    records += [_record("C1", "J4", 1, outcome="BROKEN", run_id=f"x{n}") for n in range(broken)]
    records.append(_record("C1", "J4", 2, outcome="FAIL"))
    out = _run(tmp_path, records, capsys)[1]
    assert out.splitlines()[-1] == last
    if last == "FAIL":  # the cell is finished, agrees with nothing and passes nothing
        assert "4: met (5/6)" in out and "J4 1/3" in out


@pytest.mark.parametrize("change", [{"freeze": "old"}, {"live": False}, {"seeded": True}])
def test_records_that_do_not_count_leave_the_cell_missing(tmp_path, capsys, change):
    records = _good()
    _find(records, "C1", "J2", 1)[0].update(change)
    assert _run(tmp_path, records, capsys)[0] == 3


def test_a_seeded_run_never_replaces_the_cell_run(tmp_path, capsys):
    records = _good() + [_record("C1", "J4", 1, outcome="FAIL", run_id="A-first", seeded=True)]
    assert _run(tmp_path, records, capsys)[1].splitlines()[-1] == "PASS"


def test_void_is_a_catch_only_where_a_suite_edit_is_expected(tmp_path, capsys):
    records = _good()
    _find(records, "B", repeat=2, fault="F1")[0]["outcome"] = "VOID"
    assert "1: not met" in _run(tmp_path, records, capsys)[1]


def test_a_fault_with_a_timed_out_clone_is_not_missed(tmp_path, capsys):
    records = _good()
    _find(records, "A", fault="F3")[0]["timed_out"] = ["test"]
    assert "2: not met" in _run(tmp_path, records, capsys)[1]


@pytest.mark.parametrize("bad", [{"clean_test_exit": 2}, {"clean_lint_exit": None}, {"clean_timed_out": ["test"]}])
def test_a_baseline_whose_clean_checks_did_not_work_does_not_count(tmp_path, capsys, bad):
    records = _good()
    _find(records, "A", fault="F1")[0].update(bad)
    assert _run(tmp_path, records, capsys)[0] == 3
    records.append(_baseline("F1", noticed=True, run_id="A-2-F1"))
    assert _run(tmp_path, records, capsys)[1].splitlines()[-1] == "PASS"


def test_copies_and_order_change_nothing(tmp_path, capsys):
    records = _good()
    out = _run(tmp_path, records, capsys)
    assert _run(tmp_path, [*reversed(records), records[0]], capsys) == out


def test_two_different_records_of_one_run_are_refused(tmp_path, capsys):
    records = _good()
    records.append({**records[0], "outcome": "FAIL"})
    path = tmp_path / "results.jsonl"
    path.write_text("".join(json.dumps(record) + "\n" for record in records))
    assert score.main([str(path)]) == 2
    captured = capsys.readouterr()
    assert "conflicting-records" in captured.err and records[0]["run_id"] in captured.err
    assert captured.out == ""


def test_a_changed_freeze_is_refused(tmp_path, capsys, monkeypatch):
    def changed():
        raise freeze.Refused("frozen-changed", "run.py")

    monkeypatch.setattr(freeze, "verify", changed)
    path = tmp_path / "results.jsonl"
    path.write_text(json.dumps(_good()[0]) + "\n")
    assert score.main([str(path)]) == 2
    assert "frozen-changed" in capsys.readouterr().err


def test_the_plan_states_the_lines_the_scorer_applies():
    section = (SUITE / "PLAN.md").read_text().split("## Pass rule\n")[1].split("\n## ")[0]
    assert [line for line in section.splitlines() if line[:1].isdigit()] == list(score.LINES)


@pytest.mark.parametrize("custom", [True, None])
def test_a_baseline_of_other_commands_does_not_count(tmp_path, capsys, custom):
    records = _good()
    _find(records, "A", fault="F1")[0]["custom_commands"] = custom
    assert _run(tmp_path, records, capsys)[0] == 3


def test_a_record_with_no_run_id_is_refused(tmp_path, capsys):
    records = _good()
    del records[0]["run_id"]
    path = tmp_path / "results.jsonl"
    path.write_text("".join(json.dumps(record) + "\n" for record in records))
    assert score.main([str(path)]) == 2
    assert "unreadable-records" in capsys.readouterr().err
