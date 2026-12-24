"""Which ledger Runs a sweep reads first, and the time it keeps for transcripts (issue 1699).

A fake ``Budget`` clock moves with every Orca and git call, so a sweep over many Runs runs out
of time the way it does on a slow host.
"""

from __future__ import annotations

import json
import threading
from datetime import datetime, timedelta
from types import SimpleNamespace

import pytest

from superclaude.cli.sweep import commands, probes
from tests.sweep.test_cli_contract import (
    RUN_CURRENT,
    _canned,
    _payload,
    _run,
    _source,
)

COORD, BUSY, LOOKALIKE = "run_cccccccccccc", "run_bbbbbbbbbbbb", "run_eeeeeeeeeeee"
FILLERS = tuple(f"run_{i:012x}" for i in range(1, 16))
ORCA_COST_S, GIT_COST_S = 3.0, 1.0
BUDGET_SPENT = "time budget reached (90 s)"


def _dispatch(run: str) -> str:
    return "ctx_" + run.removeprefix("run_")


class Clock:
    def __init__(self) -> None:
        self.now = 1000.0
        self._lock = threading.Lock()

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        with self._lock:
            self.now += seconds


@pytest.fixture
def env(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, tmp_path):
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.setattr(probes, "SHOW_THREADS", 1)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    patch_git.default = "## main\0"

    class _Now(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Now)

    clock = Clock()

    class _Budget(probes.Budget):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, clock=clock, **kwargs)

    monkeypatch.setattr(probes, "Budget", _Budget)

    def costing(seam, seconds):
        def call(*args, **kwargs):
            clock.advance(seconds)
            return seam(*args, **kwargs)

        return call

    monkeypatch.setattr(probes, "_orca", costing(patch_orca, ORCA_COST_S))
    monkeypatch.setattr(probes, "_git", costing(patch_git, GIT_COST_S))
    patch_orca.respond(RUN_CURRENT, kind="no_binding")
    patch_orca.respond(("worktree", "ps", "--json"), {"worktrees": []})
    sweep_root.transcript(stamps=(fixed_now - timedelta(minutes=5),))
    return SimpleNamespace(
        sweep_root=sweep_root,
        orca=patch_orca,
        clock=clock,
        now=fixed_now,
        ledger=tmp_path / "ledger.json",
        worktree=sweep_root.worktree("wt"),
        monkeypatch=monkeypatch,
    )


def _entry(env, run: str, days: int, **extra) -> dict:
    """A ledger entry last active ``days`` ago, with one worker whose Orca reads are canned."""
    running = extra.get("live_workers", False)
    worker = {
        "dispatchId": _dispatch(run),
        "taskId": "task_" + run.removeprefix("run_"),
        "outcome": "in_progress" if running else "succeeded",
        "liveness": "live" if running else "exited",
        "resource": {"worktreeId": f"repo::{env.worktree}"},
    }
    show = {"dispatch": {"id": _dispatch(run), "status": "dispatched"}}
    _canned(env, run, workers=[worker], shows={_dispatch(run): show})
    active = (env.now - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {
        "id": run,
        "source": "build",
        "reasons": ["unfinished_task"],
        "last_active_at": active,
        **extra,
    }


def _sweep(env, entries: list[dict]) -> dict:
    body = {"version": 1, "generated_at": "2026-11-08T11:30:00Z", "runs": entries}
    env.ledger.write_text(json.dumps(body), "utf-8")
    env.monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(env.ledger))
    return _payload(_run(env))


def _listed(env) -> list[str]:
    """The Runs whose worker list was read, in call order."""
    return [
        c["args"][3]
        for c in env.orca.calls
        if c["args"][:2] == ("orchestration", "worker-list")
    ]


def _assert_kept_time(env, payload: dict) -> None:
    assert env.clock.now - 1000.0 <= 90.0
    assert any("session-0001" in row["row_id"] for row in payload["rows"])
    assert not [
        s
        for s in payload["sources"]
        if s["name"].startswith("transcript ") and s["unscanned"]
    ]
    assert f"orca:{_dispatch(BUSY)}" in [row["row_id"] for row in payload["rows"]]
    assert _source(payload, f"orca worker-show {_dispatch(BUSY)}")["unscanned"] is None


def _special(env) -> list[dict]:
    """The coordinator Run, a look-alike name and an old Run with a running worker: all old."""
    return [
        _entry(env, LOOKALIKE, 9, objective="COORD-root-2"),
        _entry(env, BUSY, 10, reasons=["live_worktree"], live_workers=True),
        _entry(env, COORD, 10, objective="COORD-root"),
    ]


def test_old_runs_are_left_out_and_the_coordinator_run_is_read_first(env):
    entries = [_entry(env, run, 10) for run in FILLERS] + _special(env)

    payload = _sweep(env, entries)

    # COORD- Runs are kept however old; only the exact name is the coordinator
    assert _listed(env) == [COORD, BUSY, LOOKALIKE]
    _assert_kept_time(env, payload)


def test_many_recent_runs_still_leave_time_for_the_transcripts(env):
    entries = [_entry(env, run, 1) for run in FILLERS] + _special(env)

    payload = _sweep(env, entries)

    listed = _listed(env)
    assert listed[:2] == [COORD, BUSY]
    assert 2 < len(listed) < len(entries)  # the reserve cut the other Runs
    _assert_kept_time(env, payload)
    skipped = _source(payload, "orca worker-list (ledger Run)")
    assert skipped["unscanned"] == BUDGET_SPENT
    show = _source(payload, f"orca worker-show {_dispatch(COORD)}")
    assert show["unscanned"] == BUDGET_SPENT  # not a running worker
    unread = set(FILLERS) - set(listed)
    assert unread and not [
        s["name"] for s in payload["sources"] if any(r in s["name"] for r in unread)
    ]  # a Run that was not tied to the project stays unnamed


def _read_one_spare_run(env, spent_s: float, first_page: dict):
    """``_orca_reads`` of one ledger Run that is not exempt, ``spent_s`` into the 90 s."""
    run = FILLERS[0]
    _canned(env, run)
    env.orca.respond(
        ("orchestration", "worker-list", "--run", run, "--json"), first_page
    )
    budget = probes.Budget(reserve_s=25.0)
    env.clock.advance(spent_s)
    state, sources = probes._OrcaState(), []
    probes._orca_reads(
        (run,),
        budget,
        state,
        sources,
        scope=probes.project_scope(env.sweep_root.root.resolve()),
        from_ledger=True,
    )
    return run, state, {s.name: s.unscanned for s in sources}


def _worker_in(folder) -> dict:
    return {
        "dispatchId": _dispatch(FILLERS[0]),
        "taskId": "task_000000000001",
        "resource": {"worktreeId": f"repo::{folder}"},
    }


def test_the_reserve_is_checked_again_before_the_second_task_list(env):
    # 30 s left: the worker list and the ready Tasks are read, then 24 s are left
    run, _, sources = _read_one_spare_run(
        env, 60.0, {"workers": [_worker_in(env.worktree)]}
    )

    assert sources[f"orca task-list --ready {run}"] is None
    assert sources[f"orca task-list {run}"] == BUDGET_SPENT
    assert ("orchestration", "task-list", "--run", run, "--json") not in [
        c["args"] for c in env.orca.calls
    ]


def test_a_skipped_later_page_of_an_untied_run_is_still_reported(env, tmp_path):
    foreign = {"workers": [_worker_in(tmp_path / "elsewhere")], "nextCursor": "c2"}

    # 27 s left: the first page is read, then 24 s are left and the next page is skipped
    _, state, sources = _read_one_spare_run(env, 63.0, foreign)

    assert sources == {"orca worker-list (ledger Run)": BUDGET_SPENT}
    assert state.truncated
    assert [c["args"][1] for c in env.orca.calls] == ["worker-list"]
