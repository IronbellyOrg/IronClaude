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
        status = (
            "ran" if any(p.status == "ran" for p in result.projects) else "nothing_due"
        )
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
        rows.append(row)
    return {
        "schema_version": SCHEMA_VERSION,
        "root": str(root),
        "checked_at": iso_utc(now),
        "modules": rows,
    }


@engine_group.command("status")
@click.option(
    "--root",
    default=None,
    type=click.Path(exists=True, file_okay=False),
    help="The checkout (default: the current folder).",
)
@click.option("--json", "as_json", is_flag=True, help="Print one JSON object.")
def status_command(root: str | None, as_json: bool) -> None:
    """Show each module's trigger, cadence, record and health (writes nothing)."""
    report = _status(Path(root or ".").resolve(), utc_now())
    if as_json:
        _emit(report)
        return
    for row in report["modules"]:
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
        click.echo(line)
