"""Scan every project of a workspace, one after the other (issue 1561).

``run_workspace`` finds the ready checkouts under a workspace (``discover.discover``) and calls the
existing ``worker.run_tick`` once for each. It changes neither ``run_tick`` nor the tick lock: each
project keeps its own ``tick.lock``, its state folder ``engine/<sha256(resolved root)>/`` and its
reports in ``<root>/.dev/sweeps``. There is no lock for the workspace as a whole, and the only file
keyed by the workspace is the small ``engine/workspace-<sha256>.json`` that keeps the stderr log quiet.

One invocation shares the ``TICK_BUDGET_S - TICK_OVERHEAD_S`` seconds of one cron tick: the clock
starts before discovery, and each project gets ``min(cap, remaining - 35)`` seconds as its
``term_after_s`` (``cap`` is the summed timeouts of the tick modules the run may start: 100 s for
``--module sweep``; 30 s of overhead and the 5 s kill grace come on top). A project that
would get under 20 s, and every later one, is ``deferred`` to the next tick. The one that went
longest ago without a complete scan goes first, so a deferred project is not starved. Like every
engine file it imports nothing from ``superclaude.cli.sweep`` or ``superclaude.cli.asks``.
"""

from __future__ import annotations

import json
import os
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from .clock import iso_utc, parse_time, utc_now
from .contract import ModuleSpec
from .discover import ExcludeUnreadable, NoWorkspace, discover
from .orca import orca_runner
from .registry import TICK_BUDGET_S, TICK_OVERHEAD_S
from .registry import modules as registry_modules
from .state import (
    module_state_path,
    private_umask,
    read_module_state,
    root_key,
    state_base,
    write_atomic,
)
from .worker import (
    _absolute_entries,
    _with_needs,
    _worker_env,
    run_tick,
    worker_cwd,
)

SWEEP_TERM_S = 100.0  # the sweep module's own timeout; the cap only when no tick module is selected
PROJECT_OVERHEAD_S = 35.0  # 30 s for state writes and the controller, 5 s of kill grace
MIN_TERM_S = 20.0  # a project is not started with less than this
LOG_EVERY_S = 3600.0  # while there are projects, say so at least this often
# the variables with which the sweep binds to the Run of the terminal that started it
ORCA_IDENTITY = ("ORCA_AGENT_SESSION_ID", "ORCA_TERMINAL_HANDLE")
ORDER_MODULE = "sweep"  # the module whose record says when a project was last scanned

# ``status`` of the whole run, then of one project
NO_WORKSPACE = "no_workspace"
EXCLUDE_UNREADABLE = "exclude_unreadable"
NO_PROJECT = "no_project"
RAN = "ran"
DEFERRED = (
    "deferred"  # overall: every candidate was left for the next tick, so nothing ran
)
CONTROLLER_FAILED = "controller_failed"


@dataclass(frozen=True)
class ProjectResult:
    """What one project's tick did: a ``TickResult`` status, or ``controller_failed`` (``error`` = class name)."""

    root: str
    status: str
    modules: tuple[dict[str, Any], ...] = ()
    error: str | None = None


@dataclass(frozen=True)
class WorkspaceResult:
    """What one invocation did. ``failed`` is the exit-1 flag; ``deferred`` lists roots left for the next tick."""

    status: str
    workspace: str
    candidates: int = 0
    projects: tuple[ProjectResult, ...] = ()
    deferred: tuple[str, ...] = ()
    failed: bool = False


def _stderr(line: str) -> None:
    print(line, file=sys.stderr)  # looked up at call time, so a test can capture it


def _last_scan(root: Path, state_home: Path) -> str:
    """The ``last_complete_scan_at`` of the project's sweep record; ``""`` when there is none (it sorts first)."""
    record, _problem = read_module_state(
        module_state_path(root_key(root), ORDER_MODULE, state_home)
    )
    return (record.last_complete_scan_at if record else None) or ""


def _isolated_orca(workspace: Path) -> Callable[[list[str]], tuple[int, str]]:
    """The Orca runner of discovery, started the way the worker starts its children.

    Discovery runs in the controller, which may have been started from inside a checkout. Orca is
    therefore looked up and run in the worker's folder with the worker's filtered environment: no
    ``PATH`` entry or ``ORCA_CLI_COMMAND`` under the workspace or under the checkout the controller
    was started in (a relative entry such as ``.`` is the controller's folder), and no loader variable
    or ``NODE_OPTIONS`` that points there. A controller started from a folder that is no checkout (a
    cron job's home folder) keeps its own installations, as every project's worker does.
    ``UntrustedCwd`` (a ``ValueError``) makes Orca ``failed`` and the folder scan goes on.
    """

    def run(args: list[str]) -> tuple[int, str]:
        return orca_runner(args, cwd=worker_cwd(workspace), env=_launch_env(workspace))

    return run


def _launch_env(workspace: Path) -> dict[str, str]:
    """The controller's environment as every child of a workspace run may see it.

    Filtered as the worker filters its own: nothing under the workspace and nothing under the
    checkout the controller was started in, so a project's worker cannot reach another checkout's code
    through an inherited ``PATH``, ``ORCA_CLI_COMMAND``, loader variable or ``PYTHONPATH`` (``run_tick``
    filters its own project on top of this, but carries ``PYTHONPATH`` as it finds it, so it is filtered
    here). The caller's Orca terminal identity is dropped: the sweep of project B must not bind to the
    Run of the terminal that started a tick for project A.
    """
    started_in = _outermost_checkout(Path.cwd())
    roots = [workspace] if started_in is None else [workspace, started_in]
    env = dict(os.environ)
    if "PYTHONPATH" in env:
        for root in roots:
            env["PYTHONPATH"] = _absolute_entries(env["PYTHONPATH"], outside=root)
    for root in roots:
        env = _worker_env(env, root)
    for name in ORCA_IDENTITY:
        env.pop(name, None)
    return env


def _outermost_checkout(folder: Path) -> Path | None:
    """The topmost folder at or above ``folder`` that holds a ``.git``, or None.

    The topmost one, so a submodule or nested clone also treats the repository around it as untrusted.
    shortcut: a ``.git`` of any kind counts, and a home folder that is itself a git work tree is a
    checkout here; upgrade when a trusted launch folder of that kind is deployed.
    """
    found = None
    for p in (folder, *folder.parents):
        if (p / ".git").exists():
            found = p
    return found


def _term_cap(specs: list[ModuleSpec] | None, only: str | None) -> float:
    """The most one project's worker may take: the summed timeouts of the modules it may run.

    One worker process runs every due module under one ``term_after_s``, so the cap is the sum of the
    ``timeout_s`` of the tick modules (all of them, or ``only`` and the modules it needs, which
    ``plan_tick`` runs first in the same worker), not the sweep's alone.
    """
    every = registry_modules() if specs is None else specs
    keep = _with_needs(every, only)  # the same rule ``plan_tick`` applies; None for all
    chosen = [
        s
        for s in every
        if s.trigger == "engine-tick" and (keep is None or s.name in keep)
    ]
    return sum(s.timeout_s for s in chosen) or SWEEP_TERM_S


def _memory_path(workspace: Path, state_home: Path) -> Path:
    return (
        state_home / "superclaude" / "engine" / f"workspace-{root_key(workspace)}.json"
    )


def _remembered(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _note_discovery(
    workspace: Path,
    roots: list[str],
    orca_states: list[str],
    state_home: Path,
    now: datetime,
    log: Callable[[str], None],
) -> None:
    """Log one line when the set of projects or the Orca state changed, or an hour passed; remember it.

    The memory file is written only when there are projects or the file exists, so a workspace that
    has always been empty leaves nothing behind. An Orca state of ``missing`` is silent: it keeps the
    remembered one. The first ``ok`` or ``failed`` after a run with no Orca is remembered without a
    line, so the next change between the two is a change.
    """
    path = _memory_path(workspace, state_home)
    prior = _remembered(path)
    seen = [s for s in orca_states if s in ("ok", "failed")]
    old_orca = (prior or {}).get("orca")
    orca = seen[-1] if seen else old_orca
    reasons = []
    if roots != (prior or {}).get("roots", []):
        reasons.append("set_changed")
    if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
        reasons.append("orca_" + orca)
    if roots and not reasons:
        logged = parse_time((prior or {}).get("logged_at") or "")
        if logged is None or (now - logged).total_seconds() >= LOG_EVERY_S:
            reasons.append("hourly")
    if not reasons and orca == old_orca:
        return
    if reasons:
        log(
            f"[engine workspace] projects={len(roots)} orca={orca or 'none'} "
            f"reason={','.join(reasons)}"
        )
    if roots or prior is not None:
        with private_umask():
            write_atomic(
                path,
                {
                    "schema_version": 1,
                    "roots": roots,
                    "orca": orca,
                    "logged_at": iso_utc(now)
                    if reasons
                    else (prior or {}).get("logged_at"),
                },
            )


def run_workspace(
    workspace: str | Path,
    *,
    only: str | None,
    specs: list[ModuleSpec] | None,
    refs: list[str] | None,
    state_home: str | Path | None = None,
    now: Callable[[], datetime] = utc_now,
    clock: Callable[[], float] = time.monotonic,
    runner: Callable[..., Any] = run_tick,
    find: Callable[..., list[Path]] | None = None,
    log: Callable[[str], None] | None = None,
) -> WorkspaceResult:
    """Tick every ready project of ``workspace`` once, least recently scanned first.

    Returns before any ``run_tick``, lock, state folder or report exists when the workspace is
    missing (``no_workspace``), the exclude file cannot be read (``exclude_unreadable``, failed) or no
    project is ready (``no_project``). A project whose tick raises is ``controller_failed`` and the loop
    goes on; a project that is busy is ``skipped_overlap`` and the next one starts at once.
    """
    started = clock()
    log = log or _stderr
    where = str(workspace)
    home = state_base(state_home)
    orca_states: list[str] = []
    find = find or (
        lambda ws, on_orca: discover(
            ws, on_orca=on_orca, runner=_isolated_orca(Path(ws))
        )
    )
    try:
        found = find(workspace, on_orca=orca_states.append)
    except NoWorkspace:
        return WorkspaceResult(NO_WORKSPACE, where)
    except ExcludeUnreadable:
        return WorkspaceResult(EXCLUDE_UNREADABLE, where, failed=True)
    roots = sorted(str(p) for p in found)
    _note_discovery(Path(workspace).resolve(), roots, orca_states, home, now(), log)
    if not found:
        return WorkspaceResult(NO_PROJECT, where)

    # a record with no complete scan sorts as "" and so goes first; ties by path
    order = sorted(found, key=lambda p: (_last_scan(p, home), str(p)))
    usable = TICK_BUDGET_S - TICK_OVERHEAD_S
    projects: list[ProjectResult] = []
    deferred: list[str] = []
    failed = False
    cap = _term_cap(specs, only)
    env = _launch_env(
        Path(workspace)
    )  # one filtered environment for every project's worker
    for root in order:
        left = usable - (clock() - started) - PROJECT_OVERHEAD_S
        if deferred or left < MIN_TERM_S:  # once one is deferred, so is every later one
            deferred.append(str(root))
            continue
        term = min(cap, left)
        try:
            tick = runner(
                root,
                specs=specs,
                refs=refs,
                only=only,
                state_home=state_home,
                now=now,
                env=env,
                term_after_s=term,
            )
        except (
            Exception
        ) as exc:  # one project's controller failure never stops the others
            projects.append(
                ProjectResult(str(root), CONTROLLER_FAILED, error=type(exc).__name__)
            )
            failed = True
            continue
        projects.append(ProjectResult(str(root), tick.status, tuple(tick.modules)))
        if (
            tick.status == "ran"
        ):  # only now is it known that a scan started (``plan_tick`` decides inside)
            log(f"[engine workspace] ran project={root}")
    # every project deferred: nothing ran, so the overall word is not "ran" (the CLI keeps it as is)
    return WorkspaceResult(
        RAN if projects else DEFERRED,
        where,
        len(found),
        tuple(projects),
        tuple(deferred),
        failed,
    )
