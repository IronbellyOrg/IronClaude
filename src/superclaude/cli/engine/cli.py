"""``superclaude engine``: ``tick`` runs the due modules once, ``status`` reads their records.

Nothing starts ``engine tick`` in Stage 1: no crontab line, no coordinator call and no automation
change. ``tick`` never reads the working folder: the checkout comes from ``--root``, or each ready
checkout of a folder from ``--workspace`` (issue 1561; exactly one of the two). It prints one JSON
object. The worker runs in ``/``, and a root that holds ``/`` exits 1. ``status`` writes nothing,
repairs nothing and takes no lock.
"""

from __future__ import annotations

import dataclasses
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import click

from .clock import iso_utc, parse_time, utc_now
from .state import module_state_path, read_module_state, root_key

SCHEMA_VERSION = 1
HEALTH_STALE_S = (
    600  # a tick module whose last complete scan is older than this is unhealthy
)
WARN_DEGRADED_S = 3600  # degraded for this long: ``status`` adds a warning line


@click.group("engine")
def engine_group() -> None:
    """Run the periodic modules of the sweep engine and show their state."""


def _emit(obj: dict[str, Any]) -> None:
    click.echo(json.dumps(obj, sort_keys=True))


def _workspace_tick(workspace: str, only: str | None, specs: list) -> None:
    """``tick --workspace``: scan each ready checkout of the folder, print one JSON object (issue 1561).

    Exit 1, after the JSON, for a project whose controller failed or an exclude file that cannot be read.
    """
    from . import registry, worker
    from .workspace import run_workspace

    try:
        result = run_workspace(
            workspace,
            only=only,
            specs=specs,
            refs=list(registry.MODULES),
            runner=worker.run_tick,  # looked up now, so a test can replace it
        )
    except Exception as exc:  # the controller itself failed: the one case of exit 1
        click.echo(f"[engine tick] {type(exc).__name__}", err=True)
        sys.exit(1)
    status = result.status
    if result.projects:  # the overall word is "ran" when any project's worker ran
        words = {p.status for p in result.projects}
        if "ran" in words:
            status = "ran"
        elif result.failed:
            status = "failed"
        elif "skipped_overlap" in words:
            status = "skipped_overlap"
        else:
            status = "nothing_due"
    body: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": status,
        "workspace": result.workspace,
        "candidates": result.candidates,
    }
    if result.candidates:
        body["projects"] = [
            {
                "root": p.root,
                "status": p.status,
                "modules": list(p.modules),
                **({"error": p.error} if p.error else {}),
            }
            for p in result.projects
        ]
        body["deferred"] = list(result.deferred)
    _emit(body)
    if result.failed:
        names = [p.error for p in result.projects if p.error]
        for name in names or ["ExcludeUnreadable"]:  # only these two cases set the flag
            click.echo(f"[engine tick] {name}", err=True)
        sys.exit(1)


@engine_group.command("tick")
@click.option(
    "--root",
    default=None,
    type=click.Path(exists=True, file_okay=False),
    help="The checkout to scan (give this or --workspace).",
)
@click.option(
    "--workspace",
    default=None,
    type=click.Path(),
    help="A folder of checkouts: scan each ready one, least recently scanned first (give this or --root).",
)
@click.option("--module", "only", default=None, help="Run only this tick module.")
def tick_command(root: str | None, workspace: str | None, only: str | None) -> None:
    """Run every due module once (exit 0 also when a module's own attempt failed)."""
    from . import registry
    from .worker import UntrustedCwd, run_tick

    if (root is None) == (workspace is None):
        raise click.UsageError("give exactly one of --root and --workspace")
    specs = list(registry.modules())
    if only is not None and only not in {
        s.name for s in specs if s.trigger == "engine-tick"
    }:
        raise click.UsageError(f"{only!r} is not a registered engine-tick module")
    if workspace is not None:
        _workspace_tick(workspace, only, specs)
        return
    assert root is not None  # exactly one of the two is set
    try:
        result = run_tick(root, specs=specs, refs=list(registry.MODULES), only=only)
    except Exception as exc:  # the controller itself failed: the one case of exit 1
        why = f": {exc}" if isinstance(exc, UntrustedCwd) else ""  # a fixed token
        click.echo(f"[engine tick] {type(exc).__name__}{why}", err=True)
        sys.exit(1)
    _emit(
        {
            "schema_version": SCHEMA_VERSION,
            "status": result.status,
            "root": str(Path(root).resolve()),
            "modules": list(result.modules),
        }
    )


def _health(state: Any, problem: str, now: datetime) -> dict[str, Any]:
    if state is None:
        return {"healthy": False, "problem": problem}
    stamp = parse_time(state.last_complete_scan_at or "")
    if stamp is None:
        return {"healthy": False, "problem": "no complete scan yet"}
    if (now - stamp).total_seconds() > HEALTH_STALE_S:
        return {
            "healthy": False,
            "problem": f"last complete scan older than {HEALTH_STALE_S} s",
        }
    return {"healthy": True, "problem": ""}


def _age_s(state: Any, now: datetime) -> int | None:
    """Seconds since the last attempt ended, or since it began while it is still ``running``."""
    if state is None:
        return None
    stamp = parse_time(state.finished_at or state.started_at or "")
    if stamp is None:
        return None
    return max(0, int((now - stamp).total_seconds()))


def _warning(name: str, state: Any, now: datetime) -> str | None:
    """The warning line of a module with no success for an hour since it first ended degraded."""
    since = None if state is None else parse_time(state.degraded_since or "")
    if since is None or (now - since).total_seconds() < WARN_DEGRADED_S:
        return None
    return (
        f"WARNING: {name} degraded: no successful run since {state.degraded_since} "
        f"({int((now - since).total_seconds() // 60)} min), "
        f"reason_code={state.reason_code or 'none recorded'}"
    )


def _status(root: Path, now: datetime) -> dict[str, Any]:
    from . import registry

    key = root_key(root)
    rows = []
    for spec in registry.modules():
        row: dict[str, Any] = {
            "name": spec.name,
            "trigger": spec.trigger,
            "cadence_s": spec.cadence_s,
        }
        if spec.trigger == "engine-tick":  # the other triggers keep no engine record
            state, problem = read_module_state(module_state_path(key, spec.name))
            row["state"] = None if state is None else dataclasses.asdict(state)
            row["state_problem"] = problem
            row["health"] = _health(state, problem, now)
            row["age_s"] = _age_s(state, now)
            if warning := _warning(spec.name, state, now):
                row["warning"] = warning
        rows.append(row)
    return {
        "schema_version": SCHEMA_VERSION,
        "root": str(root),
        "checked_at": iso_utc(now),
        "modules": rows,
    }


def _echo_rows(rows: list[dict[str, Any]]) -> None:
    for row in rows:
        line = f"{row['name']}: trigger={row['trigger']} cadence_s={row['cadence_s']:g}"
        if "health" in row:
            health = row["health"]
            line += (
                " healthy" if health["healthy"] else f" UNHEALTHY ({health['problem']})"
            )
        record = row.get("state")
        if (
            record is not None
        ):  # the last attempt's outcome, so a degraded module shows why
            line += f" status={record['status']} reason_code={record['reason_code']}"
            line += f" last_attempt_finished_at={record['finished_at']}"
            if row["age_s"] is not None:
                line += f" age={row['age_s']}s"
            if record["status"] == "running":  # a killed attempt stays running
                line += f" running_since={record['started_at']}"
        click.echo(line)
        if "warning" in row:
            click.echo(row["warning"])


def _workspace_status(workspace: str, as_json: bool) -> None:
    """``status --workspace``: one block of module rows per ready project of the folder (writes nothing).

    Projects come from the discovery the tick uses, run only through ``_isolated_orca`` (the worker's
    folder and filtered environment), so a read-only command never runs an ``orca`` found in the
    caller's path or folder. No ready project, a missing folder or an unreadable exclude file is a fault.
    """
    from .discover import ExcludeUnreadable, NoWorkspace, discover
    from .workspace import _isolated_orca

    folder = Path(workspace)
    try:
        roots = discover(folder, runner=_isolated_orca(folder))
    except (NoWorkspace, ExcludeUnreadable) as exc:
        click.echo(f"[engine status] {type(exc).__name__}", err=True)
        sys.exit(1)
    if not roots:
        click.echo("[engine status] no_project", err=True)
        sys.exit(1)
    now = utc_now()
    reports = [_status(root, now) for root in roots]
    if as_json:
        _emit(
            {
                "schema_version": SCHEMA_VERSION,
                "workspace": workspace,
                "checked_at": iso_utc(now),
                "projects": [
                    {"root": r["root"], "modules": r["modules"]} for r in reports
                ],
            }
        )
        return
    for report in reports:
        click.echo(f"project: {report['root']}")
        _echo_rows(report["modules"])


@engine_group.command("status")
@click.option(
    "--root",
    default=None,
    type=click.Path(exists=True, file_okay=False),
    help="The checkout (default: the current folder; give this or --workspace).",
)
@click.option(
    "--workspace",
    default=None,
    type=click.Path(),
    help="A folder of checkouts: show one block per ready project (give this or --root).",
)
@click.option("--json", "as_json", is_flag=True, help="Print one JSON object.")
def status_command(root: str | None, workspace: str | None, as_json: bool) -> None:
    """Show each module's trigger, cadence, record and health (writes nothing)."""
    if root is not None and workspace is not None:
        raise click.UsageError("give at most one of --root and --workspace")
    if workspace is not None:
        _workspace_status(workspace, as_json)
        return
    report = _status(Path(root or ".").resolve(), utc_now())
    if as_json:
        _emit(report)
        return
    _echo_rows(report["modules"])
