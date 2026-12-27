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

The decision ledger (issue 989) adds two steps around the relay in ``output``: ``record_scan`` appends an
``asked`` event for each own-project ask before ``relay.send`` runs, and the forward transcript reader
runs after it, on the time the module has left, and the mirror copy of each registered source into the
Coordinator folder runs last, with its own time reserve (``decision_store.MIRROR_RESERVE_S``). A ledger step that fails never stops the relay (design
decision D-2): the run ends ``degraded`` with a ledger token, and the next tick writes what is missing.

Reason tokens (``engine status`` shows them): ``scan_failed`` and ``lock_timeout`` (the relay's own lock)
end ``failed``; ``run_mismatch`` (no coordinator Run and no single Run in the scan), ``send_failed`` (a
send was not accepted), ``coverage_unknown`` (the scan could not tell it saw every ask) and
``send_deferred`` (the time budget ran out before an ask's send, so its delivery is still pending) end
``degraded``, and so do the ledger tokens below. The ``reason`` slot holds one token, the first present
in ``REASON_ORDER``; the payload's ``ledger_reasons`` lists every ledger token present. The send carries
``--from ask-relay`` (``policy.ASK_FROM``): the tick has no terminal.

``AsksModule`` and ``run_check`` are the manual ``asks relay --check``: ``relay.check`` called whole. It
stays a command a person can run; nothing schedules it any more.

``relay.run_sweep``, ``relay.check`` and ``relay.send`` are read through ``relay`` at call time, so a
test that patches them there still lands.
"""

from __future__ import annotations

import functools
from collections.abc import Iterable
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
    remaining_s,
)
from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS, LockTimeout
from superclaude.cli.sweep import ledger as run_ledger

from . import decision_ingest, decision_store, relay, store
from .decision_store import Failure, Source
from .policy import (  # noqa: F401  (the policies are named here: they are this module's data)
    ASK_CONTROL,
    ASK_READ_GIT,
    ASK_READ_ORCA,
    ASK_ROOT_GIT,
    ASK_SEND,
    ASK_WORKTREE_GIT,
)

REASON_SCAN = "scan_failed"
REASON_LOCK = "lock_timeout"
REASON_RUN = "run_mismatch"
REASON_SEND = "send_failed"
REASON_COVERAGE = "coverage_unknown"
REASON_DEFERRED = (
    "send_deferred"  # an ask waited because the time budget ran out before its send
)
# The decision ledger tokens (issue 989). ``REASON_LOCK`` is also the token of a busy ledger lock.
REASON_LEDGER = (
    "ledger_unwritten"  # an ask has no durable ``asked`` line yet; retried next tick
)
REASON_CHECKOUT_MISSING = "coordinator_checkout_missing"
REASON_CHECKOUT_AMBIGUOUS = "coordinator_checkout_ambiguous"
REASON_MIRROR_DIVERGED = (
    decision_store.MIRROR_DIVERGED
)  # a mirror that is not a byte prefix
REASON_MIRROR_PENDING = (
    decision_store.MIRROR_PENDING
)  # a mirror not brought up to date this tick
# The token of a stopped forward read: the label ``ForwardResult.behind`` stands for (requirements
# 6.11 step 6), set when the read stopped before the end of a transcript or before a transcript.
REASON_CURSOR_BEHIND = "cursor_behind"

# The one order of the single ``reason`` slot of ``ModuleOutput`` (review finding M-3): the four relay
# reasons keep their order and win; then the ledger tokens in this order.
RELAY_REASONS = (REASON_RUN, REASON_SEND, REASON_COVERAGE, REASON_DEFERRED)
LEDGER_REASONS = (
    REASON_LEDGER,
    REASON_LOCK,
    REASON_CHECKOUT_MISSING,
    REASON_CHECKOUT_AMBIGUOUS,
    REASON_MIRROR_DIVERGED,
    REASON_MIRROR_PENDING,
    REASON_CURSOR_BEHIND,
)
REASON_ORDER = (*RELAY_REASONS, *LEDGER_REASONS)

LEDGER_RESERVE_S = (
    5.0  # time the forward read leaves for the work after it (NFR-006 floor, M-3)
)
_NOT_LOSS = "transcript_unreadable"  # a transcript that vanished between listing and read loses nothing

# The git runner of the ledger lookups, read at call time so a test can replace it. It checks every
# argv against the module's git allowlist before a process starts.
git_runner = decision_store.default_git_runner


def pick_reason(present: Iterable[str]) -> str | None:
    """The first token of ``REASON_ORDER`` among ``present``, or None."""
    found = set(present)
    return next((t for t in REASON_ORDER if t in found), None)


def _loss_tokens(unwritten: Iterable[Any], lock_timeout: bool) -> set[str]:
    """The ledger tokens of what a ledger step could not write."""
    lost = [u.reason for u in unwritten if u.reason != _NOT_LOSS]
    tokens = {
        r for r in lost if r in (REASON_CHECKOUT_MISSING, REASON_CHECKOUT_AMBIGUOUS)
    }
    if lost:
        tokens.add(REASON_LEDGER)
    if lock_timeout:
        tokens.add(REASON_LOCK)
    return tokens


def _transcripts(registered: list[Source]) -> list[Path]:
    """The transcripts of the registered checkouts, newest first (the sweep's folder rule).

    A project folder that is a symlink to another folder is never read, as in ``probes._read_transcripts``.
    """
    projects = Path.home() / ".claude" / "projects"
    found: list[tuple[float, Path]] = []
    for source in registered:
        folder = projects / relay._project_key(str(source.root))
        try:
            if folder.resolve() != projects.resolve() / folder.name:
                continue
            for entry in folder.glob("*.jsonl"):
                if entry.is_file() and not entry.is_symlink():
                    found.append((entry.stat().st_mtime, entry))
        except OSError:
            continue
    return [
        path for _, path in sorted(found, key=lambda item: (-item[0], str(item[1])))
    ]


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
        sources, ledger = self._lookup(ctx)
        if sources is not None:
            ledger |= self._record(payload, result.run_id, sources, ctx)
        try:
            summary = relay.send(
                ctx.now.replace(microsecond=0),
                ledger_file,
                run_ledger_file,
                lambda: (payload, ""),
                run_id=result.run_id,
                ready=lambda: call_timeout(ctx, wanted) >= wanted,
                sources=sources,
            )
        except LockTimeout:
            return ModuleOutput(ok=False, payload=None, reason=REASON_LOCK, exit_code=3)
        folder_warning = False
        if sources is not None:
            ledger |= self._forward(result.run_id, sources, ctx)
            mirror_tokens, folder_warning = self._mirror(sources, ctx)
            ledger |= mirror_tokens
        present = set(ledger)
        if result.run_id is None and relay.single_run(payload) is None:
            present.add(REASON_RUN)
        if summary["failed"]:
            present.add(REASON_SEND)
        if summary["scan"] != "complete":
            present.add(REASON_COVERAGE)
        if summary["deferred"]:
            present.add(REASON_DEFERRED)
        return ModuleOutput(
            ok=True,
            payload={
                "scan": summary["scan"],
                "relayed": len(summary["relayed"]),
                "failed": len(summary["failed"]),
                "skipped": len(summary["skipped"]),
                "deferred": len(summary["deferred"]),
                "ledger_reasons": [t for t in LEDGER_REASONS if t in ledger],
                "mirror_folder_warning": folder_warning,
            },
            reason=pick_reason(present),
            exit_code=0,
        )

    def _lookup(
        self, ctx: ModuleContext
    ) -> tuple[decision_ingest.SourceMap | None, set[str]]:
        """The registered checkouts and the Coordinator checkout, and the tokens they already carry."""
        try:
            sources = decision_ingest.source_map(git_runner, ctx.root)
        except (
            Exception
        ):  # a ledger fault never stops the relay (D-2); the run is degraded
            return None, {REASON_LEDGER}
        coordinator = sources.coordinator
        found = set()
        if isinstance(coordinator, Failure) and coordinator.reason in (
            REASON_CHECKOUT_MISSING,
            REASON_CHECKOUT_AMBIGUOUS,
        ):
            found.add(coordinator.reason)
        return sources, found

    def _record(
        self,
        payload: dict[str, Any],
        run_id: str | None,
        sources: decision_ingest.SourceMap,
        ctx: ModuleContext,
    ) -> set[str]:
        """Step 1: one ``asked`` per ask, before the relay. Returns the ledger tokens of what failed."""
        try:
            summary = decision_ingest.record_scan(
                payload,
                ctx.now.replace(microsecond=0),
                sources=sources,
                run_id=run_id,
                lock_timeout=ctx.params.get(
                    "ledger_lock_timeout", LOCK_TIMEOUT_SECONDS
                ),
            )
        except Exception:  # D-2: the relay still goes out
            return {REASON_LEDGER}
        return _loss_tokens(summary.unwritten, summary.lock_timeout)

    def _forward(
        self, run_id: str | None, sources: decision_ingest.SourceMap, ctx: ModuleContext
    ) -> set[str]:
        """Step 3: the forward transcript read, on the time left; it runs after the relay."""
        if isinstance(sources.registered, Failure):
            return {
                REASON_LEDGER
            }  # the checkouts could not be listed: no transcript is known
        transcripts = _transcripts(sources.registered)
        if not transcripts:
            return set()
        budget = remaining_s(ctx) - LEDGER_RESERVE_S
        if budget <= 0:
            return {REASON_CURSOR_BEHIND}
        reader = decision_ingest.ForwardReader(
            ctx.state_dir / decision_ingest.CURSOR_NAME,
            sources=sources,
            run_id=run_id,
            lock_timeout=ctx.params.get("ledger_lock_timeout", LOCK_TIMEOUT_SECONDS),
        )
        try:
            out = reader.read(
                transcripts, budget_s=budget, now=ctx.now.replace(microsecond=0)
            )
        except Exception:  # D-2
            return {REASON_LEDGER}
        tokens = _loss_tokens(out.unwritten, out.lock_timeout)
        if out.behind:
            tokens.add(REASON_CURSOR_BEHIND)
        return tokens

    def _mirror(
        self, sources: decision_ingest.SourceMap, ctx: ModuleContext
    ) -> tuple[set[str], bool]:
        """Step 4: copy each registered source over its mirror in the Coordinator folder (requirements
        6.7 step 1). Runs last, after the forward reader, on the time the module has left (design
        6.4): a source is started only with ``MIRROR_RESERVE_S`` left, else it is ``mirror_pending``.
        Returns the ledger tokens and whether the Coordinator folder passed 75 percent of its cap."""
        coordinator = sources.coordinator
        if isinstance(
            coordinator, Failure
        ):  # nothing is copied; the lookup's own token is kept
            known = (REASON_CHECKOUT_MISSING, REASON_CHECKOUT_AMBIGUOUS)
            return {
                coordinator.reason if coordinator.reason in known else REASON_LEDGER
            }, False
        if isinstance(sources.registered, Failure):
            return {REASON_LEDGER}, False
        lock_timeout = ctx.params.get("ledger_lock_timeout", LOCK_TIMEOUT_SECONDS)
        tokens: set[str] = set()
        warning = False
        try:
            for source in sources.registered:
                copied = decision_store.copy_mirror(
                    source,
                    coordinator,
                    lambda: remaining_s(ctx),
                    lock_timeout=lock_timeout,
                    now=ctx.now,
                )
                warning = warning or copied.folder_warning
                if copied.status == "diverged":
                    tokens.add(REASON_MIRROR_DIVERGED)
                elif copied.status in ("pending", "failed"):
                    tokens.add(REASON_MIRROR_PENDING)
                    if copied.reason == "lock_timeout":
                        tokens.add(REASON_LOCK)
        except Exception:  # D-2: a ledger fault never stops the relay
            tokens.add(REASON_LEDGER)
        return tokens, warning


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
# ``relay.origin_repo_name``, the ``-C <root>`` read of the engine lookup and the ``-C <root> worktree
# list --porcelain`` read of the decision ledger. Data for the call-site tests.
ASK_ORCA = Policy(
    (*ASK_READ_ORCA.templates, *ASK_SEND.templates),
    {**ASK_READ_ORCA.placeholders, **ASK_SEND.placeholders},
)
ASK_GIT = Policy(
    (*ASK_READ_GIT.templates, *ASK_ROOT_GIT.templates, *ASK_WORKTREE_GIT.templates),
    ASK_ROOT_GIT.placeholders,
)

SPEC = ModuleSpec(
    name="asks",
    module="superclaude.cli.asks.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran (every 5 minutes)
    timeout_s=45.0,  # 100 (sweep) + 45 + 60 (coord_watch) + 65 (unstick) + 30 = 300 s of the 300 s tick
    allowlist=Allowlist(
        orca=ASK_ORCA.templates,
        git=ASK_GIT.templates,
        check_orca=functools.partial(check, ASK_ORCA),
        check_git=functools.partial(check, ASK_GIT),
    ),
    needs=("sweep",),
)
