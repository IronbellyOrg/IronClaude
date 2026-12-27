import contextlib
import json
import re
import sys

import common
import items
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
    missing = {"run": "cases.json", "read": "--live"}.get(command, "results/weaker_tests.jsonl")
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
    assert "--live" in capsys.readouterr().err
    (root / "weaker_tests" / "cases.json").write_text("{}")
    assert call(command, root) == 1
    assert "weaker_tests/cases.json" in capsys.readouterr().err


MADE_UP_CHECK = """
import time
calls = []
def row(case):
    return {"check": "weaker_tests", "case": case, "role": "pilot", "state": "ok", "reason": "",
            "outcome": "clean", "flags": [], "seconds": 0, "freeze": "pilot"}
def controls(box):
    return [row("control")]
def run(case, box):
    calls.append(case)
    if case == "bad":
        raise RuntimeError("boom")
    if case == "slow" and calls.count(case) == 1:
        time.sleep(0.3)
    return row(case)
"""


def test_run_writes_frozen_rows_and_goes_on_after_a_case(root):
    (root / "weaker_tests" / "check.py").write_text(MADE_UP_CHECK)
    (root / "weaker_tests" / "cases.json").write_text('{"scored": ["slow", "bad", "a"]}')
    (root / "rules" / "weaker_tests.json").write_text('{"case_seconds_below": 0.2}')
    assert call("freeze", root) == 0
    assert call("run", root) == 0
    out = root / "results" / "weaker_tests.jsonl"
    rows = {r["case"]: r for r in map(json.loads, out.read_text().splitlines())}
    assert {(r["role"], r["freeze"]) for r in rows.values()} == {("control", "weaker_tests-1"),
                                                                 ("scored", "weaker_tests-1")}
    assert rows["control"]["role"] == "control" and rows["slow"]["seconds"] < 0.2
    assert (rows["bad"]["state"], rows["bad"]["reason"]) == ("broken", "boom") and rows["a"]["state"] == "ok"
    calls = sys.modules["weaker_tests.check"].calls
    assert calls == ["slow", "slow", "bad", "a"]
    assert call("run", root) == 0
    assert calls[4:] == ["bad"]


def read_root(root, monkeypatch, flags=1, calls_max=40, answer=True):
    """A frozen made-up root ready for `read`, the other check already read, and a counting fake caller."""
    seats = {"first": "sonnet", "second": "luna", "third": "ember", "stand_in": "haiku"}
    limits = {**seats, "flags_per_packet": 6, "controls_per_packet": 2, "calls_max": calls_max, "usd_max": 10}
    (root / "rules" / "shared.json").write_text(json.dumps({**SHARED_RULE, "readers": limits}))
    (root / "rules" / "weaker_tests.json").write_text('{"case_seconds_below": 60, "coverage": "made up"}')
    (root / "weaker_tests" / "cases.json").write_text('{"scored": ["a"]}')
    known = [{"id": f"{kind}{n}", "shown": f"{kind} {n}", "description": "d", "control": kind}
             for kind in ("real", "harmless") for n in range(5)]
    (root / "weaker_tests" / "controls.json").write_text(json.dumps(known))
    (root / "weaker_tests" / "private").mkdir()
    (root / "weaker_tests" / "private" / "history.json").write_text("{}")
    assert call("freeze", root) == 0
    (root / "results").mkdir()
    made = [{"id": f"t{n}", "where": "tests/t.py"} for n in range(flags)]
    row = {"case": "a", "role": "scored", "state": "ok", "seconds": 1, "freeze": "weaker_tests-1", "flags": made}
    control = {**row, "case": "c", "role": "control", "flags": []}
    (root / "results" / "weaker_tests.jsonl").write_text(json.dumps(control) + "\n" + json.dumps(row) + "\n")
    (root / "results" / "hook_replay.round1.locations.json").write_text("[]")
    monkeypatch.setattr(items, "_git", lambda repo, *args: "harmless diff")
    asked = []

    def fake(model, prompt):
        asked.append(model)
        if not answer and len(asked) > 4:
            raise KeyboardInterrupt
        names = re.findall(r"^(real|harmless) \d", prompt, re.M)
        numbers = re.findall(r"^## Item (\d+)", prompt, re.M)
        chunks = prompt.split("## Item ")[1:]
        assert len(chunks) == len(numbers) >= len(names)
        replies = [{"n": int(n), "real": "no" if "\nharmless" in chunk else "yes", "caught": "no"}
                   for n, chunk in zip(numbers, chunks, strict=True)]
        return {"text": json.dumps({"items": replies}), "served": model, "tokens_in": 1, "tokens_out": 1,
                "usd": 0.01}

    @contextlib.contextmanager
    def caller():
        yield fake

    monkeypatch.setattr(proof.live, "live_caller", caller)
    return asked


def unread_other(root):
    """The other check has one scored flag and is not read yet."""
    (root / "results" / "hook_replay.round1.locations.json").unlink()
    row = {"case": "h", "role": "scored", "freeze": "hook_replay-1", "state": "ok",
           "flags": [{"id": "h", "command": "ls", "message": "no"}]}
    (root / "results" / "hook_replay.jsonl").write_text(json.dumps(row) + "\n")
    (root / "hook_replay" / "private").mkdir(parents=True)
    (root / "hook_replay" / "private" / "history.json").write_text("{}")
    (root / "hook_replay" / "cases.json").write_text('{"scored": ["h"]}')


def live(root):
    return call("read", root, "--round", "1", "--live")


def test_read_asks_the_readers_and_score_takes_its_file(root, capsys, monkeypatch):
    asked = read_root(root, monkeypatch)
    assert call("read", root) == 1 and not asked
    assert live(root) == 0 and len(asked) == 6
    assert call("score", root) == 0
    verdict = (root / "results" / "weaker_tests.round1.verdict.json").read_text()
    assert call("score", root) == 0 and (root / "results" / "weaker_tests.round1.verdict.json").read_text() == verdict
    assert len(asked) == 6


@pytest.mark.parametrize("fault", ["too_many", "spent", "other", "no_row"])
def test_read_stops_before_the_first_call(root, capsys, monkeypatch, fault):
    asked = read_root(root, monkeypatch, flags=13 if fault == "too_many" else 1, calls_max=9)
    results = root / "results"
    if fault == "spent":
        (results / "hook_replay.round1.replies.jsonl").write_text('{"usd": 0.01}\n' * 4)
    if fault == "other":  # the other check is not read yet: its calls are held back
        unread_other(root)
    if fault == "no_row":
        (results / "weaker_tests.jsonl").write_text("")
    said = {"too_many": "ceiling", "spent": "ceiling", "other": "ceiling", "no_row": "no row"}[fault]
    assert live(root) == 1 and not asked and said in capsys.readouterr().err
    assert not (results / "weaker_tests.round1.replies.jsonl").exists()


def test_read_gives_the_readers_only_what_is_not_held_back(root, monkeypatch):
    read_root(root, monkeypatch)
    unread_other(root)
    seen = {}
    monkeypatch.setattr(proof.readers, "read", lambda check, flags, known, rule, call, out: seen.update(rule["readers"]))
    assert live(root) == 0
    assert (seen["calls_max"], seen["usd_max"]) == (40 - 6, 10 - 6 * 0.25)


def test_read_that_stops_partway_still_leaves_the_decided_file(root, monkeypatch):
    read_root(root, monkeypatch, answer=False)
    with pytest.raises(KeyboardInterrupt):
        live(root)
    [decided] = json.loads((root / "results" / "weaker_tests.round1.locations.json").read_text())
    assert decided["unread"]


@pytest.mark.parametrize("command", ["prepare", "pilot"])
def test_a_step_without_code_fails_by_name(root, capsys, command):
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    assert f"the {command} step" in err and not out


@pytest.mark.parametrize("command", ["freeze", *VERIFIED])
def test_a_round_is_required(root, command):
    with pytest.raises(SystemExit):
        proof.main([command, "--check", "weaker_tests"], root)
