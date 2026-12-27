import json
import sys

import common
import proof
import pytest

MODULES = ("weaker_tests", "weaker_tests.check")
VERIFIED = ("run", "read", "score", "report")


@pytest.fixture
def root(tmp_path, monkeypatch):
    (tmp_path / "bin").mkdir()
    for name in common.TOOLS:
        (tmp_path / "bin" / name).write_text("#!/bin/sh\necho 1\n")
        (tmp_path / "bin" / name).chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))
    monkeypatch.setattr(sys, "path", list(sys.path))
    for name in (*common.SHARED_FILES, "rules/weaker_tests.json", "weaker_tests/__init__.py", "weaker_tests/check.py"):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}" if name.endswith("json") else "")
    yield tmp_path
    for name in MODULES:
        sys.modules.pop(name, None)


def call(command, root, *extra):
    return proof.main([command, "--check", "weaker_tests", *(extra or ("--round", "1"))], root)


def test_the_check_list_and_an_unknown_name():
    assert proof.CHECKS == {n: f"{n}.check" for n in ("weaker_tests", "hook_replay", "fix_removed", "repro_first")}
    assert not set(MODULES) & set(sys.modules)
    with pytest.raises(SystemExit):
        proof.main(["prepare", "--check", "other"])


@pytest.mark.parametrize("command", VERIFIED)
def test_nothing_is_imported_unless_the_frozen_files_match(root, capsys, command):
    assert call(command, root / "empty") == 1
    assert "weaker_tests.check" in capsys.readouterr().err
    assert call(command, root) == 1
    assert "no freeze" in capsys.readouterr().err
    assert call("freeze", root) == 0 and (root / "frozen" / "weaker_tests-1.json").is_file()
    (root / "weaker_tests" / "check.py").write_text(" ")
    assert call(command, root) == 1
    assert "weaker_tests/check.py" in capsys.readouterr().err
    assert not set(MODULES) & set(sys.modules)
    (root / "weaker_tests" / "check.py").write_text("")
    capsys.readouterr()
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    missing = "not written" if command in ("run", "read") else "results/weaker_tests.jsonl"
    assert "weaker_tests.check" in sys.modules and missing in err and not out


SHARED_RULE = {"problems_min": 0, "false_alarm_max_percent": 20, "unread_max_percent": 10, "left_out_max_percent": 10}


def scored_root(root, *roles):
    """A frozen made-up root with one scored case, decided locations and a row per role."""
    (root / "rules" / "shared.json").write_text(json.dumps(SHARED_RULE))
    (root / "rules" / "weaker_tests.json").write_text('{"case_seconds_below": 60, "coverage": "made up"}')
    (root / "weaker_tests" / "cases.json").write_text('{"scored": ["a"]}')
    assert call("freeze", root) == 0
    (root / "results").mkdir()
    rows = [{"case": "a", "role": role, "state": "ok", "seconds": 1, "freeze": "weaker_tests-1"} for role in roles]
    rows.append({"case": "a", "role": "scored", "state": "ok", "seconds": 99, "freeze": "weaker_tests-2"})
    (root / "results" / "weaker_tests.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows))
    (root / "results" / "weaker_tests.round1.locations.json").write_text("[]")


def test_score_writes_the_verdict_and_report_prints_it(root, capsys):
    scored_root(root, "scored", "control")
    verdict = root / "results" / "weaker_tests.round1.verdict.json"
    capsys.readouterr()
    assert call("score", root) == 0
    assert capsys.readouterr().out == "PASS\n"
    first = verdict.read_text()
    assert call("score", root) == 0 and verdict.read_text() == first
    capsys.readouterr()
    assert call("report", root) == 0
    out = capsys.readouterr().out
    for text in ("weaker_tests: PASS", "real problems", "false alarms", "seconds per case", "made up",
                 "Freeze: weaker_tests-1"):
        assert text in out


def test_rerun_turns_incomplete_into_fail(root, capsys):
    scored_root(root, "scored")
    capsys.readouterr()
    assert call("score", root) == 0
    assert capsys.readouterr().out == "incomplete\n"
    assert call("score", root, "--round", "1", "--rerun") == 0
    assert capsys.readouterr().out == "FAIL\n"
    assert call("report", root, "--round", "1", "--rerun") == 0
    assert "FAIL (not shown)" in capsys.readouterr().out


@pytest.mark.parametrize("command", ["score", "report"])
def test_a_missing_input_or_changed_file_stops(root, capsys, command):
    scored_root(root, "scored", "control")
    (root / "results" / "weaker_tests.round1.locations.json").unlink()
    capsys.readouterr()
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    assert "weaker_tests.round1.locations.json" in err and not out
    assert call("read", root) == 1
    assert "not written" in capsys.readouterr().err
    (root / "weaker_tests" / "cases.json").write_text("{}")
    assert call(command, root) == 1
    assert "weaker_tests/cases.json" in capsys.readouterr().err


@pytest.mark.parametrize("command", ["prepare", "pilot"])
def test_a_step_without_code_fails_by_name(root, capsys, command):
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    assert f"the {command} step" in err and not out


@pytest.mark.parametrize("command", ["freeze", *VERIFIED])
def test_a_round_is_required(root, command):
    with pytest.raises(SystemExit):
        proof.main([command, "--check", "weaker_tests"], root)
