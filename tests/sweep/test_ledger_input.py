"""``superclaude sweep run`` takes its Run ids from the Run ledger when none is given or bound.

Reuses the Orca seams and helpers of ``test_cli_contract.py``. The autouse fixture of
``conftest.py`` points ``SUPERCLAUDE_RUN_LEDGER`` at a missing file; each test here sets its own.
"""

from __future__ import annotations

import json
from datetime import datetime
from types import SimpleNamespace

import pytest

from superclaude.cli.sweep import commands, probes
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep.ledger import OrcaFailure, compute_counts
from tests.sweep.test_cli_contract import (
    RUN,
    RUN2,
    RUN_CURRENT,
    STEM,
    _canned,
    _failed,
    _orca_calls,
    _payload,
    _ps,
    _run,
    _worker_id,
    _worker_list,
)


def _world(env, *runs: str) -> None:
    """Like ``test_cli_contract._world``, but each Run holds one worker inside W.

    A ledger Run that lists no worktree ids is kept only when one of its workers works
    inside the project, so every Run here has one such worker row.
    """
    for n, run in enumerate(runs or (RUN,), start=1):
        worker = {
            "dispatchId": f"ctx_{n:012x}",
            "taskId": f"task_{n:012x}",
            "runId": run,
            "dispatchStatus": "completed",
            "resource": {"worktreeId": _worker_id(env)},
        }
        _canned(env, run, workers=[worker])
    _ps(env)


HINT = 'no Run bound: pass --run <id> run "superclaude sweep ledger" first\n'


@pytest.fixture
def env(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now):
    """The checkout stand-in of ``test_cli_contract.py``'s ``env`` (same recipe, own fixture).

    The fixture is defined here, not imported: importing a fixture function registers it twice
    under one name and location, which makes ``pytest --fixtures`` crash while sorting.
    """
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    patch_git.default = "## main\0"

    class _Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Clock)
    root = sweep_root.root.resolve()
    return SimpleNamespace(
        sweep_root=sweep_root,
        root=root,
        sweeps=root / ".dev" / "sweeps",
        orca=patch_orca,
        git=patch_git,
        now=fixed_now,
        tmp=sweep_root.base,
    )


def put_ledger(
    monkeypatch, tmp_path, run_ids, generated="2026-11-08T11:30:00Z", raw=None
):
    path = tmp_path / "run-ledger.json"
    runs = [{"id": r, "source": "build", "reasons": ["new"]} for r in run_ids]
    path.write_text(
        raw
        if raw is not None
        else json.dumps(
            {
                "version": 1,
                "generated_at": generated,
                "orca": {"runs_listed": 0, "worktrees_listed": 0},
                "counts": compute_counts(runs),
                "runs": runs,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))
    return path


def report_text(env) -> str:
    return (env.sweeps / f"{STEM}.md").read_text("utf-8")


def test_sweep_reads_ledger_when_no_run_and_no_binding(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [RUN, RUN2])
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _world(env, RUN, RUN2)

    payload = _payload(_run(env))

    assert payload["scope"]["runs"] == [RUN, RUN2]
    assert (
        "Run ids from the Run ledger built 2026-11-08T11:30:00Z"
        in report_text(env).splitlines()
    )


def test_explicit_run_ignores_ledger(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [RUN2])
    _world(env, RUN)

    payload = _payload(_run(env, "--run", RUN))

    assert payload["scope"]["runs"] == [RUN]
    assert RUN_CURRENT not in _orca_calls(env)
    assert "Run ledger" not in report_text(env)


def test_missing_ledger_exit_2_with_hint(env):
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _failed(_run(env), 2, HINT)


def test_corrupt_ledger_exit_2_with_hint(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [], raw="{not json")
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _failed(_run(env), 2, HINT)


def test_empty_runs_ledger_sweeps_with_empty_scope_exit_0(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [])
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _ps(env)

    payload = _payload(_run(env))

    assert payload["scope"]["runs"] == []
    text = report_text(env)
    assert "Scope: Runs none" in text
    assert "Run ids from the Run ledger built" in text


def test_malformed_id_in_ledger_rejected(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [RUN + "x"])
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _failed(_run(env), 2, HINT)


def test_duplicate_ids_in_ledger_swept_once(env, monkeypatch, tmp_path):
    put_ledger(monkeypatch, tmp_path, [RUN, RUN, RUN2, RUN])
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _world(env, RUN, RUN2)

    payload = _payload(_run(env))

    assert payload["scope"]["runs"] == [RUN, RUN2]
    assert _orca_calls(env).count(_worker_list(RUN)) == 1


@pytest.mark.parametrize(
    ("generated", "minutes"),
    [
        ("2026-11-08T10:00:00Z", 120),
        ("2026-11-08 10:28:00", 92),
    ],  # ISO form and SQLite form
)
def test_stale_ledger_over_90_minutes_adds_age_to_header(
    env, monkeypatch, tmp_path, generated, minutes
):
    # 2026-11-08 12:00:00 is the fixed clock of the ``env`` fixture.
    put_ledger(monkeypatch, tmp_path, [RUN], generated=generated)
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _world(env, RUN)

    _payload(_run(env))

    line = (
        f"Run ids from the Run ledger built {generated} . ledger is {minutes} min old"
    )
    assert line in report_text(env).splitlines()


@pytest.mark.parametrize(
    "generated", ["2026-11-08T11:45:00Z", "2026-11-08 10:30:00"]
)  # 15 min, exactly 90
def test_fresh_ledger_header_has_no_age(env, monkeypatch, tmp_path, generated):
    put_ledger(monkeypatch, tmp_path, [RUN], generated=generated)
    env.orca.respond(RUN_CURRENT, kind="no_binding")
    _world(env, RUN)

    _payload(_run(env))

    text = report_text(env)
    assert f"Run ids from the Run ledger built {generated}" in text.splitlines()
    assert "ledger is" not in text


# --- the worker-list cursor (issue 1324, item g) --------------------------------------------------

REFUSED_CURSORS = ["-x", "", "a" * 2049, "ab\ncd", "café"]
ACCEPTED_CURSORS = ["abc.DEF-123", "cur_1==", "a" * 2048]


def _paging_runner(cursor: str):
    """Page 1 says more follows at ``cursor``; any later page ends the list. Records each call."""
    calls: list[list[str]] = []

    def runner(args):
        calls.append(list(args))
        more = "--cursor" not in args
        page = {"hasMore": True, "nextCursor": cursor} if more else {"hasMore": False}
        return 0, json.dumps({"ok": True, "result": {"workers": [], "page": page}})

    return runner, calls


@pytest.mark.parametrize("cursor", REFUSED_CURSORS)
def test_a_cursor_outside_the_policy_form_fails_before_the_next_call(cursor):
    runner, calls = _paging_runner(cursor)
    with pytest.raises(OrcaFailure, match="cursor outside"):
        run_ledger._fetch_workers(runner, RUN)
    assert len(calls) == 1  # the refused cursor is never sent


@pytest.mark.parametrize("cursor", ACCEPTED_CURSORS)
def test_a_cursor_inside_the_policy_form_is_sent_back(cursor):
    runner, calls = _paging_runner(cursor)
    assert run_ledger._fetch_workers(runner, RUN) == []
    assert len(calls) == 2 and calls[1][-2:] == ["--cursor", cursor]


def test_the_ledgers_cursor_pattern_is_the_one_the_policy_uses():
    # ``ledger.py`` may not import it from ``probes`` (tests/run_ledger/test_imports.py)
    assert run_ledger._CURSOR_PATTERN == probes.CURSOR_RE
    assert run_ledger._DISPATCH_PATTERN == probes.DISPATCH_ID_RE
