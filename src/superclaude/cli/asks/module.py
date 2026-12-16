"""The ask relay as an engine module (issue 1210, Stage 1; issue 1399, the automation retired).

Two classes live here.

``AsksRelayModule`` is what the engine tick runs (``MODULE``, ``SPEC``): the work of ``superclaude asks
relay --send`` with no Claude session and no model. It needs the ``sweep`` module and reads that tick's
scan in process, from ``ctx.upstream["sweep"].payload["sweep"]`` (the way ``coord_watch`` does), so it
starts no sweep of its own. The four stages:

* ``gather`` takes the sweep JSON out of the hand-off (None when the sweep left nothing).
* ``ingest`` keeps it only when it holds an ``asks`` list, which ``relay.run_sweep`` also demands.
* ``process`` finds the coordinator Run named ``COORD-<RepoName>`` (``coord_watch.target``: a host
  process has no terminal and its working folder is ``/``, so the lookup reads ``git -C <root>``).
* ``output`` runs ``relay.send`` on that scan: observe the asks, record the time of a complete scan in the
  Run ledger, send each unrelayed ask once to the Run. Before every send it asks whether the module still
  has the 30 s an Orca call can take, so a send is never started that the deadline would cut short.

Reason tokens (``engine status`` shows them): ``scan_failed`` and ``lock_timeout`` end ``failed``;
``run_mismatch`` (no coordinator Run and no single Run in the scan), ``send_failed`` (a send was not
accepted), ``coverage_unknown`` (the scan could not tell it saw every ask) and ``send_deferred`` (the
time budget ran out before an ask's send, so its delivery is still pending) end ``degraded``. The
send carries ``--from ask-relay`` (``policy.ASK_FROM``): the tick has no terminal.

``AsksModule`` and ``run_check`` are the manual ``asks relay --check``: ``relay.check`` called whole. It
stays a command a person can run; nothing schedules it any more.

``relay.run_sweep``, ``relay.check`` and ``relay.send`` are read through ``relay`` at call time, so a
test that patches them there still lands.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import Policy, check
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
    call_timeout,
)
from superclaude.cli.engine.state import LockTimeout
from superclaude.cli.sweep import ledger as run_ledger

from . import relay, store
from .policy import (  # noqa: F401  (the policies are named here: they are this module's data)
    ASK_CONTROL,
    ASK_READ_GIT,
    ASK_READ_ORCA,
    ASK_ROOT_GIT,
    ASK_SEND,
)

REASON_SCAN = "scan_failed"
REASON_LOCK = "lock_timeout"
REASON_RUN = "run_mismatch"
REASON_SEND = "send_failed"
REASON_COVERAGE = "coverage_unknown"
REASON_DEFERRED = (
    "send_deferred"  # an ask waited because the time budget ran out before its send
)


@dataclass(frozen=True)
class Prepared:
    """What ``process`` hands to ``output``: the scan and the coordinator Run found for it (or None)."""

    payload: dict[str, Any]
    run_id: str | None


class AsksRelayModule:
    """``asks relay --send`` behind the four-stage contract, on the tick's own scan."""

    def gather(self, ctx: ModuleContext) -> Any:
        """The sweep's parsed JSON of this tick, or None when the hand-off holds none."""
        upstream = ctx.upstream.get("sweep")
        payload = upstream.payload if upstream is not None else None
        return payload.get("sweep") if isinstance(payload, dict) else None

    def ingest(self, raw: Any, ctx: ModuleContext) -> dict[str, Any] | None:
        """The scan when it is a dict with an ``asks`` list (the check of ``relay.run_sweep``)."""
        if isinstance(raw, dict) and isinstance(raw.get("asks"), list):
            return raw
        return None

    def process(
        self, rows: dict[str, Any] | None, ctx: ModuleContext
    ) -> Prepared | None:
        """Find the coordinator Run of a usable scan. A Run that cannot be found is no error here:
        ``relay.send`` then falls back to the one Run the scan read, and ``output`` says ``run_mismatch``
        when there is none."""
        if rows is None:
            return None
        # Imported here: ``coord_watch.target`` imports ``asks.relay``, so a top-level import would make
        # the two packages import each other.
        from superclaude.cli.coord_watch.target import find_coordinator_run

        found = find_coordinator_run(ctx)
        return Prepared(rows, found.run_id if found.kind == "found" else None)

    def output(self, result: Prepared | None, ctx: ModuleContext) -> ModuleOutput:
        if result is None:
            return ModuleOutput(ok=False, payload=None, reason=REASON_SCAN, exit_code=1)
        params = ctx.params
        ledger_file = params.get("ledger_file") or store.store_path(None)
        run_ledger_file = params.get("run_ledger_file") or run_ledger.ledger_path(None)
        wanted = orca.ORCA_TIMEOUT_SECONDS
        payload = result.payload
        try:
            summary = relay.send(
                ctx.now.replace(microsecond=0),
                ledger_file,
                run_ledger_file,
                lambda: (payload, ""),
                run_id=result.run_id,
                ready=lambda: call_timeout(ctx, wanted) >= wanted,
            )
        except LockTimeout:
            return ModuleOutput(ok=False, payload=None, reason=REASON_LOCK, exit_code=3)
        no_run = result.run_id is None and relay.single_run(payload) is None
        reason = None
        if no_run:
            reason = REASON_RUN
        elif summary["failed"]:
            reason = REASON_SEND
        elif summary["scan"] != "complete":
            reason = REASON_COVERAGE
        elif summary["deferred"]:
            reason = REASON_DEFERRED
        return ModuleOutput(
            ok=True,
            payload={
                "scan": summary["scan"],
                "relayed": len(summary["relayed"]),
                "failed": len(summary["failed"]),
                "skipped": len(summary["skipped"]),
                "deferred": len(summary["deferred"]),
            },
            reason=reason,
            exit_code=0,
        )


class AsksModule:
    """``asks relay --check`` behind the four-stage contract (the manual precheck)."""

    def gather(self, ctx: ModuleContext) -> dict[str, Any]:
        """Build the ``sweep`` callable of ``relay_command``; it is called later, inside ``check``."""
        params = ctx.params
        sweep = functools.partial(
            relay.run_sweep, params["run_id"], timeout_s=params["sweep_timeout_s"]
        )
        return {
            "sweep": sweep,
            "ledger_file": params["ledger_file"],
            "run_ledger_file": params["run_ledger_file"],
        }

    def ingest(self, raw: dict[str, Any], ctx: ModuleContext) -> dict[str, Any]:
        return raw

    def process(self, rows: dict[str, Any], ctx: ModuleContext) -> int:
        """``relay.check`` called whole: 0 means something may be unrelayed, 1 only a complete empty scan."""
        return relay.check(
            ctx.now, rows["ledger_file"], rows["run_ledger_file"], rows["sweep"]
        )

    def output(self, result: int, ctx: ModuleContext) -> ModuleOutput:
        return ModuleOutput(ok=True, payload=None, reason=None, exit_code=result)


def run_check(
    now: datetime,
    deadline: float,
    ledger_file: Path,
    run_ledger_file: Path,
    run_id: str | None,
    sweep_timeout_s: float,
) -> int:
    """Run the module for ``asks relay --check`` and return the exit code of ``relay.check``.

    The module ignores ``root`` and reads no engine state; ``state_dir`` is the folder of the ask
    ledger, which ``check`` already uses.
    """
    module = AsksModule()
    ctx = ModuleContext(
        now=now,
        deadline=deadline,
        root=Path("."),
        state_dir=Path(ledger_file).parent,
        params={
            "run_id": run_id,
            "sweep_timeout_s": sweep_timeout_s,
            "ledger_file": ledger_file,
            "run_ledger_file": run_ledger_file,
        },
    )
    rows = module.ingest(module.gather(ctx), ctx)
    return module.output(module.process(rows, ctx), ctx).exit_code


MODULE = AsksRelayModule()  # what the tick worker loads through ``SPEC.module``

# The module's whole Orca allowlist: the Run lookup and the send. Its git allowlist: the origin read of
# ``relay.origin_repo_name`` and the ``-C <root>`` read of the engine lookup. Data for the call-site tests.
ASK_ORCA = Policy(
    (*ASK_READ_ORCA.templates, *ASK_SEND.templates), ASK_SEND.placeholders
)
ASK_GIT = Policy(
    (*ASK_READ_GIT.templates, *ASK_ROOT_GIT.templates), ASK_ROOT_GIT.placeholders
)

SPEC = ModuleSpec(
    name="asks",
    module="superclaude.cli.asks.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran (every 5 minutes)
    timeout_s=45.0,  # 100 (sweep) + 45 + 60 (coord_watch) + 30 overhead = 235 s of the 240 s tick
    allowlist=Allowlist(
        orca=ASK_ORCA.templates,
        git=ASK_GIT.templates,
        check_orca=functools.partial(check, ASK_ORCA),
        check_git=functools.partial(check, ASK_GIT),
    ),
    needs=("sweep",),
)
