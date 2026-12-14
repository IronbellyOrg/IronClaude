"""The change watcher as the third engine module (issue 1347, Task 10; DA-4 to DA-6).

``coord_watch`` needs the ``sweep`` module and reads its scan in process, from
``ctx.upstream["sweep"].payload["sweep"]``; it reads no file under the checkout and never asks for the
current folder. Its own data is ``watch.json`` in ``ctx.state_dir`` (``state.py``).

The four stages:

* ``gather`` takes the sweep JSON out of the hand-off (None when the sweep left nothing).
* ``ingest`` validates it (``observation.observe``), comparing the window with the recorded one.
* ``process`` ends the tick early when the Run cannot be a send target (``run_mismatch``).
* ``output`` runs one watcher tick (``pending.tick``: detect, state (a), send, state (b)) and maps the
  result to a ``ModuleOutput``. The send happens there, because it has to sit between the two state
  writes. Every problem is ``ok`` true with a reason token, so the engine records ``degraded``; an
  exception ends as ``failed``.

Reason tokens (DA-6). With a single valid Run they win in this order: ``state_invalid``,
``send_refused``, ``send_uncertain`` (also a send skipped for lack of time), ``not_seeded`` (a first
scan that was read but is not complete, so no ``watch.json`` exists yet), ``input_unusable``,
``watch_degraded``, ``stuck_partial`` (a row left unread for ``STUCK_TICKS`` scans in a row; the
detector counts it in ``unread_ticks``). Without one, ``run_mismatch`` ends the tick before
``watch.json`` is read.
"""

from __future__ import annotations

import functools
import re
from typing import Any

from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.clock import iso_utc
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
)
from superclaude.cli.sweep.ledger import RUN_ID_RE

from . import pending, state
from .changes import STUCK_TICKS
from .observation import RUN_MISMATCH, Observation, Unusable, observe
from .policy import WATCH_SEND
from .send import send_wake

WATCH_DEGRADED = "watch_degraded"
STUCK_PARTIAL = "stuck_partial"


def _sender(ctx: ModuleContext) -> pending.Sender:
    """The send of one tick. The target is the Run named in the event itself, so a resend of an
    event that is still pending goes where it was first addressed."""

    def send(subject: str, body: str, payload: dict[str, Any]) -> str:
        return send_wake(ctx, payload["run"], subject, body, payload)

    return send


def _reason(obs: Observation | Unusable, result: pending.TickResult) -> str | None:
    if result.outcome is not None:
        return result.outcome
    if isinstance(obs, Unusable):
        return obs.reason
    if result.state is not None and result.state.degraded:
        return WATCH_DEGRADED
    if result.state is not None and any(
        count >= STUCK_TICKS for count in result.state.unread_ticks.values()
    ):
        return STUCK_PARTIAL  # a row nobody could read for 6 scans in a row: coverage has stalled
    return None


class CoordWatchModule:
    """``coord_watch`` behind the four-stage contract."""

    def gather(self, ctx: ModuleContext) -> Any:
        """The sweep's parsed JSON of this tick, or None when the hand-off holds none."""
        upstream = ctx.upstream.get("sweep")
        payload = upstream.payload if upstream is not None else None
        return payload.get("sweep") if isinstance(payload, dict) else None

    def ingest(self, raw: Any, ctx: ModuleContext) -> Observation | Unusable:
        loaded = state.load(ctx.state_dir)
        recorded = loaded.state.window if loaded.state is not None else ""
        return observe(raw, ctx.root, recorded or None)

    def process(self, rows: Observation | Unusable, ctx: ModuleContext) -> Any:
        """A Run id that could not be a send target is a Run problem, not an input one."""
        if isinstance(rows, Observation) and not re.fullmatch(RUN_ID_RE, rows.run):
            return Unusable(RUN_MISMATCH, "run_id")
        return rows

    def output(
        self, result: Observation | Unusable, ctx: ModuleContext
    ) -> ModuleOutput:
        if isinstance(result, Unusable) and result.reason == RUN_MISMATCH:
            # no Run to send to: no tick, no state change, no send
            return ModuleOutput(
                ok=True,
                payload={"outcome": RUN_MISMATCH, "event_id": None},
                reason=RUN_MISMATCH,
                exit_code=0,
            )
        tick = pending.tick(
            ctx.state_dir,
            ctx.root,
            result,
            send=_sender(ctx),
            now=iso_utc(ctx.now),
        )
        return ModuleOutput(
            ok=True,
            payload={"outcome": tick.outcome, "event_id": tick.event_id},
            reason=_reason(result, tick),
            exit_code=0,
        )


MODULE = CoordWatchModule()  # what the tick worker loads through ``SPEC.module``

SPEC = ModuleSpec(
    name="coord_watch",
    module="superclaude.cli.coord_watch.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
    timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick
    allowlist=Allowlist(
        orca=WATCH_SEND.templates,
        check_orca=functools.partial(check, WATCH_SEND),
    ),
    needs=("sweep",),
)
