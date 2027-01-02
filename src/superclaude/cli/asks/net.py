"""The ask safety net after the Orca automation (issue 980, decision record section 4; issue 1399).

The relay no longer runs as an Orca automation that starts a Claude session. It runs as the ``asks``
module of the Sweep Engine (``module.py``): no session, no model, one tick every 5 minutes. What is
left here is the old job's name (``NET_NAME``), the delivery limit (``STALE_AFTER_S``), the removal of
a job that still exists (``retire_net``, idempotent) and the status line (``net_status``). Nothing in
this package creates the automation any more.
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Callable
from datetime import datetime

NET_NAME = "ironclaude-ask-net"
# The limit the manual ``asks relay --check`` keeps for its own time budget (``commands.CHECK_BUDGET_S``);
# no automation applies it any more.
PRECHECK_TIMEOUT_S = 120
STALE_AFTER_S = 600  # the delivery limit of WORKER-CONTRACT.md S14

Runner = Callable[[list[str]], tuple[int, str]]


def list_automations(runner: Runner) -> list[dict]:
    """The automations Orca lists; raises ``RuntimeError`` when the list cannot be read."""
    try:
        code, out = runner(["automations", "list", "--json"])
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError, RecursionError) as exc:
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


def retire_net(runner: Runner, dry_run: bool = False) -> dict:
    """Remove every automation named ``NET_NAME``. Idempotent. Returns ``{"status": ...}``.

    ``absent`` (nothing to do: a second run ends here), ``would-remove`` (dry run; ``ids`` lists the jobs),
    ``removed`` (``ids`` lists what was removed and a second list shows none left) or ``failed`` (the list
    could not be read, a row has no usable id, or a job is still listed after its removal; ``reason`` says
    which). A job is removed, not switched off: nothing creates it again, and the removal leaves no
    disabled copy behind.
    """
    try:
        rows = list_automations(runner)
    except RuntimeError as exc:
        return {"status": "failed", "reason": str(exc)}
    named = [r for r in rows if r.get("name") == NET_NAME]
    if not named:
        return {"status": "absent"}
    ids = [r.get("id") for r in named]
    if not all(isinstance(i, str) and i for i in ids):
        return {"status": "failed", "reason": "a job row has no usable id"}
    if dry_run:
        return {"status": "would-remove", "ids": ids}
    for job_id in ids:
        try:
            runner(["automations", "remove", job_id])
        except (OSError, subprocess.SubprocessError):
            pass  # the second list below says whether the job is gone
    try:
        left = [
            r.get("id") for r in list_automations(runner) if r.get("name") == NET_NAME
        ]
    except RuntimeError as exc:
        return {
            "status": "failed",
            "reason": f"{exc}; whether the job is gone is not known",
            "ids": ids,
        }
    if left:
        return {
            "status": "failed",
            "reason": "the job could not be removed; remove it by hand",
            "ids": left,
        }
    return {"status": "removed", "ids": ids}


def net_status(runner: Runner, last_scan: datetime | None, now: datetime) -> dict:
    """Whether an old job is still listed, and whether the last complete scan is recent.

    ``legacy_job`` is ``present`` or ``absent`` (null when the list could not be read, with a
    ``problem``). ``enabled`` looks at every listed job of the name: true when any is enabled, false
    when every one is disabled, null when none is listed or a job's state is unknown. The scan time is
    the one ``relay.send`` records in the Run ledger.
    """
    out: dict = {
        "engine_module": "asks",
        "legacy_job": None,
        "enabled": None,
        "last_scan_at": None,
        "lapsed": None,
    }
    try:
        jobs = [r for r in list_automations(runner) if r.get("name") == NET_NAME]
    except RuntimeError as exc:
        out["problem"] = str(exc)
    else:
        out["legacy_job"] = "present" if jobs else "absent"
        states = [j.get("enabled") for j in jobs]
        if any(s is True for s in states):
            out["enabled"] = True
        elif states and all(s is False for s in states):
            out["enabled"] = False
    if last_scan is not None:
        out["last_scan_at"] = last_scan.isoformat()
        out["lapsed"] = (now - last_scan).total_seconds() > STALE_AFTER_S
    return out
