"""The ask safety net: one recurring Orca automation (issue 980, decision record section 4).

Orca owns the schedule, so no coordinator session re-arms it and no session's memory holds it.
What can lapse is the job itself (deleted, disabled, or Orca closed). ``install_net`` is
idempotent: it creates the job only when none by that name exists, so running it again after a
deletion defines a new job for the next run. The first creation needs the owner's go in chat
(WORKER-CONTRACT.md, "The sweep"); the command itself does not ask.
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Callable
from datetime import datetime

NET_NAME = "ironclaude-ask-net"
TRIGGER = "*/5 * * * *"
PRECHECK = "superclaude asks relay --check"
PRECHECK_TIMEOUT_S = 120
MODEL_ARGS = "--model sonnet"
PROMPT = (
    "Run: superclaude asks relay --send. Report its output. Change nothing else: never "
    "answer, type into, restart or close a worker."
)
STALE_AFTER_S = 600  # the delivery limit of WORKER-CONTRACT.md S14

Runner = Callable[[list[str]], tuple[int, str]]


def create_args(workspace: str) -> list[str]:
    """The ``orca automations create`` argv; ``workspace`` is the coordinator's worktree selector."""
    return [
        "automations",
        "create",
        "--name",
        NET_NAME,
        "--trigger",
        TRIGGER,
        "--provider",
        "claude",
        "--workspace",
        workspace,
        "--fresh-session",
        f"--extra-agent-args={MODEL_ARGS}",
        "--precheck",
        PRECHECK,
        "--precheck-timeout",
        str(PRECHECK_TIMEOUT_S),
        "--prompt",
        PROMPT,
        "--enabled",
        "--json",
    ]


def list_automations(runner: Runner) -> list[dict]:
    """The automations Orca lists; raises ``RuntimeError`` when the list cannot be read."""
    try:
        code, out = runner(["automations", "list", "--json"])
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise RuntimeError(
            f"orca automations list failed: {type(exc).__name__}"
        ) from None
    result = data.get("result") if isinstance(data, dict) else None
    rows = result.get("automations") if isinstance(result, dict) else None
    if code != 0 or not isinstance(rows, list):
        raise RuntimeError("orca automations list returned no automations list")
    return [r for r in rows if isinstance(r, dict)]


def find_net(rows: list[dict]) -> dict | None:
    return next((r for r in rows if r.get("name") == NET_NAME), None)


def install_net(runner: Runner, workspace: str, dry_run: bool = False) -> dict:
    """Create the job when it is absent. Returns ``{"status": ...}``.

    ``exists`` (nothing changed), ``created``, ``would-create`` (dry run) or ``failed``. An
    existing job that is disabled is reported (``enabled`` false), never switched on here.
    """
    try:
        existing = find_net(list_automations(runner))
    except RuntimeError as exc:
        return {"status": "failed", "reason": str(exc)}
    if existing is not None:
        return {"status": "exists", "enabled": existing.get("enabled")}
    argv = create_args(workspace)
    if dry_run:
        return {"status": "would-create", "argv": argv}
    try:
        code, out = runner(argv)
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError):
        return {"status": "failed", "reason": "orca automations create did not answer"}
    if code != 0 or not isinstance(data, dict) or data.get("ok") is not True:
        return {"status": "failed", "reason": "orca automations create was refused"}
    return {"status": "created"}


def net_status(runner: Runner, last_scan: datetime | None, now: datetime) -> dict:
    """Whether the job exists and is enabled, and whether the last complete scan is recent."""
    out: dict = {
        "installed": None,
        "enabled": None,
        "last_scan_at": None,
        "lapsed": None,
    }
    try:
        found = find_net(list_automations(runner))
    except RuntimeError as exc:
        out["problem"] = str(exc)
        found = None
    else:
        out["installed"] = found is not None
        out["enabled"] = None if found is None else found.get("enabled")
    if last_scan is not None:
        out["last_scan_at"] = last_scan.isoformat()
        out["lapsed"] = (now - last_scan).total_seconds() > STALE_AFTER_S
    return out
