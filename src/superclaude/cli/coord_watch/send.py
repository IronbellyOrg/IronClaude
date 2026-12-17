"""The wake send (issue 1347, Task 9; DA-7, P2).

``send_wake`` sends one ``[SWEEP-CHANGE]`` event to the Run's coordinator with ``orca orchestration
send --type status`` and tells three outcomes apart, unlike ``asks.relay.orca_send``, which folds
all of them into one false:

* ``ACCEPTED``: the command ran and Orca answered ``ok`` true.
* ``REFUSED``: the command ran and Orca said no (``ok`` false, with any exit code).
* ``UNCERTAIN``: no answer to trust: a timeout, a crash, the Orca command missing, or an answer that
  is not JSON or has no ``ok``. The event may or may not be stored.

The call uses the fixed 30 s runner of ``engine/orca.py``. When the module has less than that left
before its own deadline, nothing is started and the result is ``SKIPPED``: the slot is kept and the
same event is sent on the next tick (a send must never be cut by the module deadline, which would
leave it half done).
"""

from __future__ import annotations

import json
import subprocess
from typing import Any

from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.engine.contract import ModuleContext, call_timeout

from .pending import ACCEPTED, REFUSED, SKIPPED, UNCERTAIN, Sender
from .policy import send_runner


def send_wake(
    ctx: ModuleContext,
    run_id: str,
    subject: str,
    body: str,
    payload: dict[str, Any],
) -> str:
    """Send one event; return ``ACCEPTED``, ``REFUSED``, ``UNCERTAIN`` or ``SKIPPED``."""
    wanted = orca.ORCA_TIMEOUT_SECONDS
    if call_timeout(ctx, wanted) < wanted:
        return SKIPPED  # not enough time left for a send that cannot be cut short
    args = [
        "orchestration",
        "send",
        "--to",
        f"run:{run_id}",
        "--type",
        "status",
        "--subject",
        subject,
        "--body",
        body,
        "--payload",
        json.dumps(payload, sort_keys=True, separators=(",", ":")),
        "--from",
        "coord-watch",  # the same literal as policy.WATCH_FROM: a fixed name that is no terminal
        "--json",
    ]
    try:
        code, out = send_runner(args)
    except ArgvRejected:
        raise  # a bug in this file, not a send failure: never retried silently
    except (OSError, subprocess.SubprocessError):
        return UNCERTAIN  # no Orca command, or no answer in time
    try:
        data = json.loads(out)
    except ValueError:
        return UNCERTAIN
    ok = data.get("ok") if isinstance(data, dict) else None
    if not isinstance(ok, bool):
        return UNCERTAIN
    if not ok:
        return REFUSED
    return (
        ACCEPTED if code == 0 else UNCERTAIN
    )  # ok true with a failing exit is not trusted


def sender(ctx: ModuleContext, run_id: str) -> Sender:
    """The ``Sender`` of ``pending.tick`` for one module run and one target Run."""

    def send(subject: str, body: str, payload: dict[str, Any]) -> str:
        return send_wake(ctx, run_id, subject, body, payload)

    return send
