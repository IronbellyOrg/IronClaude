"""``asks relay --check`` through the ask module (issue 1210, Task 10 of the Stage 1 plan).

Every ``CliRunner`` test keeps the ledgers under ``tmp_path``: ``SUPERCLAUDE_RUN_LEDGER``,
``SUPERCLAUDE_ASK_LEDGER`` and ``XDG_STATE_HOME`` point there, ``--ledger`` is given, and the real
state paths are checked before and after (F5).
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands, net, relay, store
from superclaude.cli.main import main
from superclaude.cli.sweep import ledger as run_ledger

RUN = "run_000000000001"


@pytest.fixture
def state(tmp_path, monkeypatch):
    real = [run_ledger.ledger_path(None), store.store_path(None)]
    xdg = tmp_path / "xdg-state"
    xdg.mkdir()
    monkeypatch.setenv(
        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "run-state" / "rl.json")
    )
    monkeypatch.setenv(
        "SUPERCLAUDE_ASK_LEDGER", str(tmp_path / "asks-state" / "a.json")
    )
    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))

    def snapshot():
        return [(p.exists(), p.stat().st_mtime_ns if p.exists() else 0) for p in real]

    before = snapshot()
    yield SimpleNamespace(
        xdg=xdg, ask_ledger=tmp_path / "asks-state" / "a.json", real=real
    )
    assert snapshot() == before, "a test run touched the real state folder"


def invoke(state, *args):
    return CliRunner().invoke(
        main, ["asks", "relay", "--check", "--ledger", str(state.ask_ledger), *args]
    )


def complete_empty_payload(tmp_path):
    report = tmp_path / "r.md"
    report.write_text("ok\n")
    return {
        "asks": [],
        "ask_coverage": {"complete": True, "unknown_rows": []},
        "scope": {"runs": [RUN], "root": str(tmp_path)},
        "sources": [],
        "report_path": str(report),
    }


# --- exit codes and stderr are as before --------------------------------------------------------


def test_a_resolve_run_problem_exits_0_and_prints_it(state, monkeypatch):
    monkeypatch.setattr(commands, "_resolve_run", lambda run_opt: (None, "no Run: x"))
    sweep_calls = []
    monkeypatch.setattr(
        relay, "run_sweep", lambda *a, **k: sweep_calls.append(a) or (None, "x")
    )

    result = invoke(state)

    assert (result.exit_code, result.stderr) == (0, "no Run: x\n")
    assert sweep_calls == []


def test_a_complete_empty_scan_exits_1(state, tmp_path, monkeypatch):
    monkeypatch.setattr(
        relay, "run_sweep", lambda *a, **k: (complete_empty_payload(tmp_path), "")
    )

    result = invoke(state, "--run", RUN)

    assert (result.exit_code, result.stdout, result.stderr) == (1, "", "")


def test_a_failed_sweep_exits_0(state, monkeypatch):
    monkeypatch.setattr(relay, "run_sweep", lambda *a, **k: (None, "x"))

    result = invoke(state, "--run", RUN)

    assert (result.exit_code, result.stdout, result.stderr) == (0, "", "")


# --- the budget arithmetic is as on the base commit --------------------------------------------


def run_with_clock(state, monkeypatch, ticks):
    calls: list[float] = []
    values = iter(ticks)

    def clock():
        calls.append(1)
        return next(values)

    timeouts: list[float | None] = []

    def fake_sweep(run_id=None, timeout_s=relay.SWEEP_TIMEOUT_S):
        timeouts.append(timeout_s)
        return None, "x"

    monkeypatch.setattr(commands, "_monotonic", clock)
    monkeypatch.setattr(relay, "run_sweep", fake_sweep)
    result = invoke(state, "--run", RUN)
    return result, timeouts, len(calls)


def test_the_check_budget_is_the_precheck_limit_less_startup_and_two_lock_waits():
    # Issue 1324 item (e): the automation counts its limit from process start, but the command's
    # clock starts after the interpreter and imports are up, so the budget keeps a start-up allowance.
    assert commands.STARTUP_ALLOWANCE_S == 10
    assert commands.CHECK_BUDGET_S == (
        net.PRECHECK_TIMEOUT_S
        - commands.STARTUP_ALLOWANCE_S
        - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
    )
    assert (
        commands.STARTUP_ALLOWANCE_S
        + commands.CHECK_BUDGET_S
        + 2 * run_ledger.LOCK_TIMEOUT_SECONDS
        == net.PRECHECK_TIMEOUT_S
    )
    assert commands.CHECK_BUDGET_S == 90 and commands.MIN_SWEEP_S == 30


def test_the_deadline_for_the_module_and_the_sweep_timeout_follow_the_startup_budget(
    state, monkeypatch
):
    ticks = iter([1000.0, 1050.0])  # the Run lookup took 50 s
    monkeypatch.setattr(commands, "_monotonic", lambda: next(ticks))
    seen = {}

    def fake_run_check(
        now, deadline, ledger_file, run_ledger_file, run_id, sweep_timeout_s
    ):
        seen["deadline"], seen["timeout"] = deadline, sweep_timeout_s
        return 0

    monkeypatch.setattr(commands.ask_module, "run_check", fake_run_check)

    result = invoke(state, "--run", RUN)

    assert result.exit_code == 0
    assert seen == {
        "deadline": 1000.0 + commands.CHECK_BUDGET_S,
        "timeout": commands.CHECK_BUDGET_S - 50,
    }
    # start-up + lookup + sweep + the two lock waits after it end at the automation's limit
    assert (
        commands.STARTUP_ALLOWANCE_S
        + 50
        + seen["timeout"]
        + 2 * run_ledger.LOCK_TIMEOUT_SECONDS
        <= net.PRECHECK_TIMEOUT_S
    )


def test_the_sweep_gets_what_is_left_of_the_budget(state, monkeypatch):
    result, timeouts, clock_calls = run_with_clock(state, monkeypatch, [1000.0, 1050.0])

    assert result.exit_code == 0
    assert timeouts == [commands.CHECK_BUDGET_S - 50]
    assert clock_calls == 2  # the module makes no clock call


def test_the_sweep_never_gets_less_than_the_minimum(state, monkeypatch):
    _, timeouts, _ = run_with_clock(state, monkeypatch, [1000.0, 1095.0])  # 5 s left

    assert timeouts == [commands.MIN_SWEEP_S]


def test_the_sweep_never_gets_more_than_its_own_cap(state, monkeypatch):
    _, timeouts, _ = run_with_clock(state, monkeypatch, [1000.0, 1000.0])

    assert timeouts == [min(relay.SWEEP_TIMEOUT_S, commands.CHECK_BUDGET_S)]


# --- no engine state, no engine folder ---------------------------------------------------------


def test_check_creates_no_engine_folder_and_writes_no_engine_state(state, monkeypatch):
    monkeypatch.setattr(relay, "run_sweep", lambda *a, **k: (None, "x"))

    result = invoke(state, "--run", RUN)

    assert result.exit_code == 0
    assert not any(p.name == "engine" for p in state.xdg.rglob("*"))
    assert not (state.xdg / "superclaude" / "engine").exists()


def test_check_does_not_import_the_registry_or_start_a_worker(state, monkeypatch):
    import sys

    monkeypatch.delitem(sys.modules, "superclaude.cli.engine.registry", raising=False)
    monkeypatch.setattr(relay, "run_sweep", lambda *a, **k: (None, "x"))

    invoke(state, "--run", RUN)

    assert "superclaude.cli.engine.registry" not in sys.modules
    assert not hasattr(commands, "subprocess")
