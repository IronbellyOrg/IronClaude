"""The sender as an engine job (issue 1264): at most one proven session per tick, off by default.

Per tick: close the incidents a crash left unfinished (nothing is sent for them), then run the proof
over the sweep's output of this tick and act on the first candidate, if the time left covers the
whole sequence. It sends only from the project's main checkout, and only when the environment
variable ``SUPERCLAUDE_UNSTICK_SEND`` holds that checkout's absolute path. Without that it runs the
first check, records what it would do and sends nothing.

The payload names the outcome of the tick and never holds log or screen text.
"""

from __future__ import annotations

import functools
import os
import time
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.coord_watch.policy import WATCH_READ_GIT
from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
    remaining_s,
)
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.scope import project_scope

from . import proof, record
from .act import INTERRUPTED, Deps, Target, act
from .policy import UNSTICK_ORCA
from .state import SenderState

SWITCH = "SUPERCLAUDE_UNSTICK_SEND"

# The whole sequence: 11 terminal calls of at most 4 s, 5 waits of 2 s and 7 reads of a full log.
UNSTICK_STEP_BUDGET_S = 59.0
# what runs before the sequence: closing, the proof and the state writes
UNSTICK_MARGIN_S = 6.0


def may_send(root: Path) -> bool:
    """Only the main checkout of the project the switch names (M-15)."""
    scope = project_scope(root)
    value = os.environ.get(SWITCH, "")
    if scope.main is None or scope.main != scope.root or not os.path.isabs(value):
        return False
    return Path(value) == scope.main


def _terminals(session_id: str) -> list[str] | None:
    """Every terminal record that names the session; None when they cannot all be read."""
    state = Path(os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state"))
    entries, problem = probes._tab_map(state)
    if problem:
        return None
    return sorted({e.terminal_handle for e in entries if e.session_id == session_id})


def _target(output: Mapping, verdict: proof.Verdict) -> Target:
    """The candidate's log and terminal; the proof has checked the fields' types."""
    row = next(r for r in output["rows"] if r.get("row_id") == verdict.row_id)
    loop = row["detail"]["request_loop"]
    return Target(
        key=verdict.key,
        session_id=verdict.session_id,
        first_request_at=datetime.fromisoformat(verdict.first_request_at),
        log_path=Path(loop["log_path"]),
        terminal=loop["terminals"][0],
    )


class UnstickModule:
    """``unstick`` behind the four-stage contract."""

    now = staticmethod(lambda: datetime.now(timezone.utc))
    sleep = staticmethod(time.sleep)

    def gather(self, ctx: ModuleContext) -> Any:
        upstream = ctx.upstream.get("sweep")
        payload = upstream.payload if upstream is not None else None
        return payload.get("sweep") if isinstance(payload, dict) else None

    def ingest(self, raw: Any, ctx: ModuleContext) -> Mapping | None:
        """The sweep's output when it has rows, else None: no candidate."""
        usable = isinstance(raw, Mapping) and isinstance(raw.get("rows"), list)
        return raw if usable else None

    def process(self, rows: Mapping | None, ctx: ModuleContext) -> Mapping | None:
        return rows

    def output(self, result: Mapping | None, ctx: ModuleContext) -> ModuleOutput:
        state = SenderState.load(ctx.state_dir)
        if state.damaged:  # never overwritten, and nothing is sent while it is there
            return _done("state_damaged", "state_damaged", file=str(state.path))
        sending = may_send(ctx.root)
        for key in state.unfinished():  # no continuation: report it, send nothing
            state.close(key, INTERRUPTED)
        for key, ended, clause in state.unreported():
            record.note(state, key, ended, self.now(), clause=clause, owe=sending)
        done = self._act(result, state, ctx, sending)
        if sending:  # after the keys, so message work never stops them (M-05)
            record.send_owed(ctx, state)
        return done

    def _act(
        self,
        result: Mapping | None,
        state: SenderState,
        ctx: ModuleContext,
        sending: bool,
    ) -> ModuleOutput:
        if result is None:
            state.store_scan(
                ()
            )  # this scan marked nothing: P3 needs two scans in a row
            return _done("no_sweep")
        verdicts = proof.decide(result, state.record(), ctx.now)
        state.store_scan(verdicts)
        first = next((v for v in verdicts if v.verdict == proof.CANDIDATE), None)
        if first is None:
            return _done("no_candidate")
        row = next(r for r in result["rows"] if r.get("row_id") == first.row_id)
        state.incident(first.key).update(
            row_id=first.row_id, kind=row["detail"]["request_loop"]["kind"]
        )
        state.save()
        deps = Deps(
            now=self.now,
            sleep=self.sleep,
            remaining_s=lambda: remaining_s(ctx),
            terminals=_terminals,
        )
        acted = act(
            _target(result, first),
            state,
            deps,
            send_enabled=sending,
            step_budget_s=UNSTICK_STEP_BUDGET_S,
        )
        if acted is None:
            return _done("no_time", row_id=first.row_id)
        record.note(
            state,
            first.key,
            acted.outcome,
            self.now(),
            clause=acted.clause,  # also why a session was left interrupted
            owe=sending,
        )
        return _done(acted.outcome, row_id=first.row_id, clause=acted.clause)


def _done(outcome: str, reason: str | None = None, **facts: object) -> ModuleOutput:
    return ModuleOutput(
        ok=True, payload={"outcome": outcome, **facts}, reason=reason, exit_code=0
    )


MODULE = UnstickModule()  # what the tick worker loads through ``SPEC.module``

SPEC = ModuleSpec(
    name="unstick",
    module="superclaude.cli.unstick.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
    # 100 (sweep) + 45 (asks) + 60 (coord_watch) + 65 + 30 overhead = 300 s of the 300 s tick
    timeout_s=UNSTICK_STEP_BUDGET_S + UNSTICK_MARGIN_S,
    allowlist=Allowlist(
        orca=UNSTICK_ORCA.templates,  # the keys, the reads, the Run list and the report
        git=WATCH_READ_GIT.templates,  # the origin read of the Run lookup
        check_orca=functools.partial(check, UNSTICK_ORCA),
        check_git=functools.partial(check, WATCH_READ_GIT),
    ),
    needs=("sweep",),
)
