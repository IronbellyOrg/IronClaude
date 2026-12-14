ac41a1c1793f68f74b92574bcb35be76040321a2
Review one task for spec compliance.

Task brief: ## Task 8: Build the watcher's state file and pending-wake slot

Depends on: Task 7

Create src/superclaude/cli/coord_watch/state.py, src/superclaude/cli/coord_watch/pending.py and tests/coord_watch/test_state.py, test_pending.py. `watch.json` (DA-6) holds `schema_version` 1, `epoch`, `seq`, `run`, `root`, `window` (the recorded window that Task 6 compares; P9), the baseline rows, the candidates, the unread counters, one pending slot and the retained obligations. A missing file keeps every row in the baseline silently and sends one capped `bootstrap` change of the outstanding decisions only, or nothing when there are none (N3), except next to a `watch.json.invalid-*` file, where it starts a new epoch and sends one capped `bootstrap` change (DA-9, F2). When that bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` (bytes kept); until then it stays (N1). Both bootstraps are built only from a complete observation; on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). An unreadable, non-object or unknown-version file is kept unchanged: the module ends `degraded` with the reason token `state_invalid`, sends nothing, and every later tick does the same until the owner runs the recovery entry of the runbook (B2). The pending slot follows design sections 8.1 to 8.4: state (a) is on disk before any send; an accepted send writes state (b) (baseline from the event snapshot, `seq` plus one, candidates for the sent changes cleared); a refused or uncertain send keeps the slot and the next run resends the same payload first; new changes replace the slot with one combined event that names `supersedes`; at 50 obligations the watcher sets `degraded` rather than drop one. The send is a callable passed in, so these tests start no process.

Acceptance criteria:
- T8.AC1: Crash-injection tests stop the run before and after each of the two writes and each send; in every case the next run sends the same event id once more or not at all as the table of design section 8.2 says, and never loses a change.
- T8.AC2: A test shows a failed state write prevents the send.
- T8.AC3: A test shows an uncertain send sets `duplicate_possible` true on the resend payload and a replacement keeps it.
- T8.AC4: A test shows an invalid `watch.json` (unreadable, non-object or unknown version) has byte-identical contents after a tick, the module ends `degraded` with `state_invalid`, and the send callable is never called (B2).
- T8.AC5: A test shows a missing `watch.json` next to a `watch.json.invalid-*` file starts a new epoch, sends exactly one capped bootstrap change and renames the sibling only after the accepted send (N1), while a missing file with no such sibling and no outstanding decision sends nothing, and with outstanding decisions sends one capped bootstrap of those decisions only, and an incomplete first tick seeds nothing and sends nothing (F2, N3, N2).
- T8.AC6: `uv run pytest tests/coord_watch/test_state.py tests/coord_watch/test_pending.py -q` passes.
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: ac41a1c1793f68f74b92574bcb35be76040321a2
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/pending.py b/src/superclaude/cli/coord_watch/pending.py
new file mode 100644
index 000000000..bdd7819c0
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/pending.py
@@ -0,0 +1,358 @@
+"""The pending wake and its delivery (issue 1347, Task 8; design-spec.md sections 8.1 to 8.4).
+
+One slot holds the one event that is not delivered yet. The rules, in the words of the design:
+
+* State (a), with the slot in it, is on disk *before* any send; a failed write raises and nothing is
+  sent.
+* A tick that finds a slot resends the same payload first.
+* An accepted send writes state (b): the baseline of the event's snapshot, ``seq`` plus one, the
+  obligations cleared, ``send_refusals`` back to 0.
+* A refused send keeps the slot (``attempts`` and ``send_refusals`` count up; two in a row give the
+  outcome ``send_refused``). An uncertain send (no answer, timeout, an answer that cannot be read)
+  keeps the slot with ``duplicate_possible`` true and gives the outcome ``send_uncertain``.
+* New changes before a successful send replace the slot with one combined event that names the old
+  id in ``supersedes``. Positive facts of the old event that the new list no longer holds stay as
+  obligations until a send that carries them is accepted; at 50 of them the watcher sets ``degraded``
+  and adds a ``watch_degraded`` change instead of dropping any.
+
+The send is a callable passed in, so nothing here starts a process, and the writer is injectable so a
+test can stop the run at any write.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+from collections.abc import Callable
+from dataclasses import dataclass, replace
+from pathlib import Path
+from typing import Any
+
+from . import state as watch_state
+from .changes import BOOTSTRAP_LINES, Detection, detect
+from .observation import Observation, Unusable
+from .state import WatchState
+
+ACCEPTED, REFUSED, UNCERTAIN = "accepted", "refused", "uncertain"
+STATE_INVALID = "state_invalid"
+SEND_REFUSED = "send_refused"
+SEND_UNCERTAIN = "send_uncertain"
+OBLIGATION_BOUND = 50
+# class_changed is not kept as an obligation: a class change that is still true is found again after
+# the hysteresis floor, and one that reverted is dropped (section 8.3).
+OBLIGATION_KINDS = (
+    "bootstrap",
+    "new_row",
+    "new_decision",
+    "result_changed",
+    "row_gone",
+    "watch_degraded",
+    "watch_recovered",
+)
+HEADER = "[SWEEP-CHANGE]"
+
+Sender = Callable[
+    [str, str, dict[str, Any]], str
+]  # (subject, body, payload) -> ACCEPTED|REFUSED|UNCERTAIN
+Saver = Callable[[Path, WatchState], None]
+
+
+@dataclass(frozen=True)
+class TickResult:
+    """What one watcher tick did: ``outcome`` is a reason token or None."""
+
+    outcome: str | None
+    event_id: str | None
+    state: WatchState | None
+
+
+def _text(value: Any) -> str:
+    if value is None:
+        return "none"
+    if isinstance(value, str):
+        return value
+    return json.dumps(value, sort_keys=True, separators=(",", ":"))
+
+
+def _lines(changes: list[dict[str, Any]]) -> list[str]:
+    lines: list[str] = []
+    for c in changes:
+        if c["kind"] == "bootstrap":
+            for r in c["rows"]:
+                lines.append(
+                    f"bootstrap {r['row_id']} {r['class']} {_text(r['waiting_kind'])}"
+                )
+        else:
+            lines.append(
+                f"{c['kind']} {c['row_id']} {_text(c['from'])} -> {_text(c['to'])}".rstrip()
+            )
+    return lines
+
+
+def event_id(
+    root: str, run: str, epoch: int, seq: int, changes: list[dict[str, Any]]
+) -> str:
+    """The first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq, changes."""
+    canonical = json.dumps(
+        {"root": root, "run": run, "epoch": epoch, "seq": seq, "changes": changes},
+        sort_keys=True,
+        separators=(",", ":"),
+    )
+    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
+
+
+def build_event(
+    s: WatchState,
+    changes: list[dict[str, Any]],
+    snapshot: dict[str, dict[str, Any]],
+    *,
+    observed_at: str,
+    complete: bool,
+    now: str,
+    supersedes: str | None = None,
+    duplicate_possible: bool = False,
+    recovery: bool = False,
+) -> dict[str, Any]:
+    """The slot for one event. The payload is immutable once written."""
+    eid = event_id(s.root, s.run, s.epoch, s.seq, changes)
+    lines = _lines(changes)
+    shown = lines[:BOOTSTRAP_LINES]
+    # a bootstrap already cut its own row list; its `more` rows count as hidden lines too
+    hidden = (
+        len(lines)
+        - len(shown)
+        + sum(c.get("more", 0) for c in changes if c["kind"] == "bootstrap")
+    )
+    if hidden:
+        shown.append(f"and {hidden} more")
+    payload: dict[str, Any] = {
+        "source": "coord-watch",
+        "version": 1,
+        "run": s.run,
+        "epoch": s.epoch,
+        "seq": s.seq,
+        "event_id": eid,
+        "kinds": sorted({c["kind"] for c in changes}),
+        "changes": changes,
+        "coverage": {"complete": complete},
+        "snapshot_observed_at": observed_at,
+    }
+    if supersedes is not None:
+        payload["supersedes"] = supersedes
+        payload["duplicate_possible"] = duplicate_possible
+    return {
+        "event_id": eid,
+        "seq_at_create": s.seq,
+        "subject": f"Sweep change {eid}",
+        "body": "\n".join([f"{HEADER} {eid}", *shown]),
+        "payload": payload,
+        "changes": changes,
+        "snapshot": snapshot,
+        "supersedes": supersedes,
+        "duplicate_possible": duplicate_possible,
+        "first_tried_at": now,
+        "attempts": 0,
+        "recovery": recovery,
+    }
+
+
+def _accept(s: WatchState, slot: dict[str, Any]) -> WatchState:
+    """State (b): the baseline of the event's snapshot, ``seq`` plus one, the obligations cleared.
+
+    A candidate for a row the new baseline does not hold is dropped: it has nothing to compare with.
+    """
+    return replace(
+        s,
+        candidates={
+            k: v
+            for k, v in s.candidates.items()
+            if k.split(":", 1)[1] in slot["snapshot"]
+        },
+        baseline=slot["snapshot"],
+        seq=s.seq + 1,
+        pending=None,
+        obligations=[],
+        send_refusals=0,
+    )
+
+
+def _after_failure(
+    s: WatchState, slot: dict[str, Any], result: str
+) -> tuple[WatchState, str | None]:
+    slot = {**slot, "attempts": slot["attempts"] + 1}
+    if (
+        result != REFUSED
+    ):  # anything but a clear refusal (or an unknown answer) is uncertain
+        slot["duplicate_possible"] = True  # the event may already be stored
+        return replace(s, pending=slot), SEND_UNCERTAIN
+    refusals = s.send_refusals + 1
+    return replace(s, pending=slot, send_refusals=refusals), (
+        SEND_REFUSED if refusals >= 2 else None
+    )
+
+
+def _wire(slot: dict[str, Any]) -> tuple[str, str, dict[str, Any]]:
+    """What goes to the sender. After an uncertain send the payload also says ``duplicate_possible``.
+
+    The stored payload is never changed (it is immutable once written); only this copy is.
+    """
+    payload = slot["payload"]
+    if slot["duplicate_possible"] and payload.get("duplicate_possible") is not True:
+        payload = {**payload, "duplicate_possible": True}
+    return slot["subject"], slot["body"], payload
+
+
+def _obligations(
+    old: dict[str, Any], fresh: list[dict[str, Any]], kept: list[dict[str, Any]]
+) -> list[dict[str, Any]]:
+    """Positive facts of the old event that the fresh list does not hold, plus the ones already kept."""
+    have = {(c["kind"], c["row_id"]) for c in fresh}
+    out: list[dict[str, Any]] = []
+    for c in [*kept, *old["changes"]]:
+        key = (c["kind"], c["row_id"])
+        if c["kind"] in OBLIGATION_KINDS and key not in have:
+            have.add(key)
+            out.append(c)
+    return out
+
+
+def deliver(
+    s: WatchState,
+    d: Detection,
+    *,
+    observed_at: str,
+    now: str,
+    send: Sender,
+    save: Saver,
+    state_dir: Path,
+    recovery: bool = False,
+    exists: bool = True,
+) -> TickResult:
+    """Apply one detection to the stored state and send what has to go. See the module docstring.
+
+    ``exists`` is False when ``s`` is not on disk yet, so even a quiet seed is written.
+    """
+    before = s
+    s = s.with_detector(d.state())
+    slot = s.pending
+    if slot is not None:
+        result = send(*_wire(slot))  # the same payload first
+        if result == ACCEPTED:
+            # This tick's own changes were dropped with the resend. Row changes come back from the
+            # baseline, but a health change is emitted only on the flag moving, so keep the
+            # pre-tick health and let the next tick report the move.
+            done = replace(
+                _accept(s, slot),
+                degraded=before.degraded,
+                consecutive_unreadable=before.consecutive_unreadable,
+            )
+            save(state_dir, done)
+            if slot.get("recovery"):
+                watch_state.mark_recovered(state_dir)
+            return TickResult(None, slot["event_id"], done)
+        s, outcome = _after_failure(s, slot, result)
+        slot = s.pending
+        fresh = list(d.changes)
+        obligations = _obligations(slot, fresh, s.obligations)
+        merged = [*fresh, *obligations]
+        if not merged:  # nothing left to say: drop the slot
+            s = replace(s, pending=None, obligations=[])
+        else:
+            if len(obligations) >= OBLIGATION_BOUND and not s.degraded:
+                merged.append(
+                    {
+                        "kind": "watch_degraded",
+                        "row_id": "",
+                        "from": None,
+                        "to": "bound",
+                    }
+                )
+                s = replace(s, degraded=True)
+            if event_id(s.root, s.run, s.epoch, s.seq, merged) != slot["event_id"]:
+                snapshot = {
+                    **{
+                        k: v for k, v in slot["snapshot"].items() if k not in d.snapshot
+                    },
+                    **d.snapshot,
+                }
+                new = build_event(
+                    s,
+                    merged,
+                    snapshot,
+                    observed_at=observed_at,
+                    complete=d.complete,
+                    now=now,
+                    supersedes=slot["event_id"],
+                    duplicate_possible=slot["duplicate_possible"],
+                    recovery=slot.get("recovery", False) or recovery,
+                )
+                s = replace(s, pending=new, obligations=obligations)
+        save(state_dir, s)
+        return TickResult(outcome, s.pending["event_id"] if s.pending else None, s)
+
+    if not d.changes:  # a quiet tick: the state is written only when it moved
+        if not exists or s != before:
+            save(state_dir, s)
+        return TickResult(None, None, s)
+
+    new = build_event(
+        s,
+        list(d.changes),
+        d.snapshot,
+        observed_at=observed_at,
+        complete=d.complete,
+        now=now,
+        recovery=recovery,
+    )
+    s = replace(s, pending=new)
+    save(state_dir, s)  # state (a): a failed write raises here and nothing is sent
+    result = send(*_wire(new))
+    if result == ACCEPTED:
+        done = _accept(s, new)
+        save(state_dir, done)
+        if recovery:
+            watch_state.mark_recovered(state_dir)
+        return TickResult(None, new["event_id"], done)
+    s, outcome = _after_failure(s, new, result)
+    save(state_dir, s)
+    return TickResult(outcome, new["event_id"], s)
+
+
+def tick(
+    state_dir: Path,
+    root: Path,
+    obs: Observation | Unusable,
+    *,
+    send: Sender,
+    now: str,
+    save: Saver = watch_state.save,
+) -> TickResult:
+    """One watcher tick over one observation: load, detect, deliver.
+
+    An invalid state file is left exactly as it is: nothing is written and nothing is sent, and the
+    outcome is ``state_invalid``. A missing file is seeded only from a complete observation; on an
+    incomplete tick nothing is seeded or sent and the file stays missing.
+    """
+    loaded = watch_state.load(state_dir)
+    if loaded.status == "invalid":
+        return TickResult(STATE_INVALID, None, None)
+    recovering = loaded.status == "missing" and loaded.recovering
+    base = loaded.state or WatchState(
+        epoch=loaded.epoch, root=str(Path(root).resolve())
+    )
+    d = detect(obs, base.detector(), now, recovery=recovering)
+    if loaded.status == "missing" and not d.seeded:
+        return TickResult(None, None, None)  # the missing state stays missing
+    if isinstance(obs, Observation):
+        base = replace(base, run=obs.run, window=obs.window)
+    return deliver(
+        base,
+        d,
+        observed_at=obs.observed_at if isinstance(obs, Observation) else "",
+        now=now,
+        send=send,
+        save=save,
+        state_dir=Path(state_dir),
+        recovery=recovering,
+        exists=loaded.status == "ok",
+    )
diff --git a/src/superclaude/cli/coord_watch/state.py b/src/superclaude/cli/coord_watch/state.py
new file mode 100644
index 000000000..afbb09c5c
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/state.py
@@ -0,0 +1,203 @@
+"""The watcher's state file ``watch.json`` (issue 1347, Task 8; DA-6, DA-9).
+
+One JSON object in the module's state folder, written with the engine's atomic writer while the tick
+lock is held (so the engine tick is the single writer). A missing file is not an error: the first
+complete observation seeds it. A file that cannot be read, is not an object, has an unknown version or
+the wrong shape is *kept unchanged* and reported as invalid: nothing here rewrites or deletes it. The
+owner's recovery entry of the runbook renames it to ``watch.json.invalid-<UTC time>``; the next
+complete tick then starts a new epoch (``load`` reports ``recovering``), and once that bootstrap is
+accepted ``mark_recovered`` renames each sibling to ``watch.json.recovered-<its own suffix>``.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+from dataclasses import dataclass, field, replace
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.engine.state import write_atomic
+
+from .changes import DetectorState
+
+STATE_NAME = "watch.json"
+SCHEMA_VERSION = 1
+MAX_BYTES = 8 * 1024 * 1024  # a larger file is invalid, never read whole
+INVALID_PREFIX = f"{STATE_NAME}.invalid-"
+RECOVERED_PREFIX = f"{STATE_NAME}.recovered-"
+
+
+@dataclass(frozen=True)
+class WatchState:
+    """Everything the watcher keeps between ticks (JSON types only)."""
+
+    epoch: int = 1
+    seq: int = 0
+    run: str = ""
+    root: str = ""
+    window: str = ""
+    baseline: dict[str, dict[str, Any]] = field(default_factory=dict)
+    candidates: dict[str, dict[str, Any]] = field(default_factory=dict)
+    unread_ticks: dict[str, int] = field(default_factory=dict)
+    consecutive_unreadable: int = 0
+    degraded: bool = False
+    seeded: bool = False
+    pending: dict[str, Any] | None = None
+    obligations: list[dict[str, Any]] = field(default_factory=list)
+    send_refusals: int = 0
+
+    def detector(self) -> DetectorState:
+        return DetectorState(
+            baseline=self.baseline,
+            candidates=self.candidates,
+            unread_ticks=self.unread_ticks,
+            consecutive_unreadable=self.consecutive_unreadable,
+            degraded=self.degraded,
+            seeded=self.seeded,
+        )
+
+    def with_detector(self, detector: DetectorState) -> WatchState:
+        return replace(
+            self,
+            baseline=detector.baseline,
+            candidates=detector.candidates,
+            unread_ticks=detector.unread_ticks,
+            consecutive_unreadable=detector.consecutive_unreadable,
+            degraded=detector.degraded,
+            seeded=detector.seeded,
+        )
+
+    def to_json(self) -> dict[str, Any]:
+        return {"schema_version": SCHEMA_VERSION, **self.__dict__}
+
+
+@dataclass(frozen=True)
+class Loaded:
+    """The outcome of reading the state folder.
+
+    ``status`` is ``ok`` (``state`` is set), ``missing`` (no file; ``recovering`` is true when a
+    ``watch.json.invalid-*`` file sits next to the place it should be, and ``epoch`` is then the new
+    epoch number) or ``invalid`` (the file is there and unusable; it is left untouched).
+    """
+
+    status: str
+    state: WatchState | None = None
+    recovering: bool = False
+    epoch: int = 1
+
+
+_TYPES: dict[str, tuple[type, ...]] = {
+    "epoch": (int,),
+    "seq": (int,),
+    "run": (str,),
+    "root": (str,),
+    "window": (str,),
+    "baseline": (dict,),
+    "candidates": (dict,),
+    "unread_ticks": (dict,),
+    "consecutive_unreadable": (int,),
+    "degraded": (bool,),
+    "seeded": (bool,),
+    "obligations": (list,),
+    "send_refusals": (int,),
+}
+
+
+_SLOT_TYPES: dict[str, type] = {
+    "event_id": str,
+    "subject": str,
+    "body": str,
+    "payload": dict,
+    "snapshot": dict,
+    "changes": list,
+    "attempts": int,
+    "duplicate_possible": bool,
+}
+
+
+def _slot_ok(slot: object) -> bool:
+    """The pending slot has every key the resend reads, so a damaged one ends as ``invalid``."""
+    return isinstance(slot, dict) and all(
+        isinstance(slot.get(name), kind) for name, kind in _SLOT_TYPES.items()
+    )
+
+
+def _from_json(data: object) -> WatchState | None:
+    """The state in ``data``, or None when it is not an object of this version and shape."""
+    if not isinstance(data, dict) or data.get("schema_version") != SCHEMA_VERSION:
+        return None
+    for name, types in _TYPES.items():
+        value = data.get(name)
+        if not isinstance(value, types) or (
+            isinstance(value, bool) and bool not in types
+        ):
+            return None
+    pending = data.get("pending")
+    if pending is not None and not _slot_ok(pending):
+        return None
+    if not all(isinstance(v, dict) for v in data["baseline"].values()):
+        return None
+    if not all(isinstance(v, int) for v in data["unread_ticks"].values()):
+        return None
+    if not all(isinstance(o, dict) for o in data["obligations"]):
+        return None
+    return WatchState(**{k: data[k] for k in _TYPES}, pending=pending)
+
+
+def _siblings(state_dir: Path, prefix: str) -> list[str]:
+    try:
+        return sorted(n for n in os.listdir(state_dir) if n.startswith(prefix))
+    except OSError:
+        return []
+
+
+def load(state_dir: Path) -> Loaded:
+    """Read ``watch.json``; never writes, renames or removes anything."""
+    path = Path(state_dir) / STATE_NAME
+    try:
+        info = os.lstat(path)
+    except FileNotFoundError:
+        invalid = _siblings(Path(state_dir), INVALID_PREFIX)
+        recovered = _siblings(Path(state_dir), RECOVERED_PREFIX)
+        return Loaded(
+            "missing",
+            recovering=bool(invalid),
+            epoch=1 + len(invalid) + len(recovered) if invalid else 1,
+        )
+    except OSError:
+        return Loaded("invalid")
+    if not path.is_file() or path.is_symlink() or info.st_size > MAX_BYTES:
+        return Loaded("invalid")
+    try:
+        state = _from_json(json.loads(path.read_bytes()))
+    except (OSError, ValueError):
+        return Loaded("invalid")
+    return Loaded("ok", state) if state is not None else Loaded("invalid")
+
+
+def save(state_dir: Path, state: WatchState) -> None:
+    """Write ``watch.json`` atomically (the caller holds the tick lock). Raises ``OSError``."""
+    write_atomic(Path(state_dir) / STATE_NAME, state.to_json())
+
+
+def mark_recovered(state_dir: Path) -> list[str]:
+    """Rename every ``watch.json.invalid-<x>`` to ``watch.json.recovered-<x>``; bytes are kept.
+
+    A name that is already taken is never replaced: the rename then gets ``-2``, ``-3``, ... and
+    an error on one file never stops the others. Returns the new names.
+    """
+    folder = Path(state_dir)
+    done: list[str] = []
+    for name in _siblings(folder, INVALID_PREFIX):
+        target = RECOVERED_PREFIX + name.removeprefix(INVALID_PREFIX)
+        number, candidate = 1, target
+        while (folder / candidate).exists():
+            number += 1
+            candidate = f"{target}-{number}"
+        try:
+            os.rename(folder / name, folder / candidate)
+        except OSError:
+            continue
+        done.append(candidate)
+    return done
diff --git a/tests/coord_watch/test_pending.py b/tests/coord_watch/test_pending.py
new file mode 100644
index 000000000..e11c080fe
--- /dev/null
+++ b/tests/coord_watch/test_pending.py
@@ -0,0 +1,699 @@
+"""The pending wake and its delivery (issue 1347, Task 8; design-spec.md sections 8.1 to 8.4).
+
+Real files are driven through ``pending.tick`` with an injected sender (a recorder that answers from a
+script) and an injectable writer, so a test can stop the run at any write or any send. Time is a plain
+string and no clock is read.
+"""
+
+from __future__ import annotations
+
+import copy
+import json
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_watch import pending, state
+from superclaude.cli.coord_watch.changes import BOOTSTRAP_LINES, HEALTH_LIMIT
+from superclaude.cli.coord_watch.observation import Observation, Row, Unusable
+from superclaude.cli.coord_watch.pending import (
+    ACCEPTED,
+    OBLIGATION_BOUND,
+    REFUSED,
+    SEND_REFUSED,
+    SEND_UNCERTAIN,
+    STATE_INVALID,
+    UNCERTAIN,
+    tick,
+)
+
+T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
+RUN = "run_aaaaaaaaaaaa"
+
+
+def at(seconds: int) -> str:
+    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def row(row_id, *, cls="working", kind=None, rule="running"):
+    return Row(
+        row_id=row_id,
+        class_name=cls,
+        waiting_kind=kind,
+        rule=rule,
+        policy=None,
+        person_started=False,
+        result=None,
+        notes=(),
+        unread=False,
+    )
+
+
+def obs(seconds, *rows, complete=True):
+    return Observation(
+        observed_at=at(seconds),
+        run=RUN,
+        window="6h",
+        rows={r.row_id: r for r in rows},
+        complete=complete,
+    )
+
+
+class Crash(Exception):
+    """Stands for a process that dies at that point."""
+
+
+class Sender:
+    """Records every send and answers from a script (accepted once the script is used up)."""
+
+    def __init__(self, *results, crash_before=None, crash_after=None):
+        self.results = list(results)
+        self.calls: list[tuple[str, str, dict]] = []
+        self.crash_before = crash_before
+        self.crash_after = crash_after
+
+    def __call__(self, subject, body, payload):
+        n = len(self.calls) + 1
+        if self.crash_before == n:
+            raise Crash
+        self.calls.append((subject, body, copy.deepcopy(payload)))
+        if self.crash_after == n:
+            raise Crash
+        return self.results.pop(0) if self.results else ACCEPTED
+
+
+class Saver:
+    """The real writer, counted; it can die before or after the n-th write."""
+
+    def __init__(self, crash_before=None, crash_after=None, fail=None):
+        self.writes = 0
+        self.crash_before = crash_before
+        self.crash_after = crash_after
+        self.fail = fail
+
+    def __call__(self, state_dir, value):
+        self.writes += 1
+        if self.fail == self.writes:
+            raise OSError("disk full")
+        if self.crash_before == self.writes:
+            raise Crash
+        state.save(state_dir, value)
+        if self.crash_after == self.writes:
+            raise Crash
+
+
+@pytest.fixture
+def folder(tmp_path):
+    path = tmp_path / "state"
+    path.mkdir()
+    return path
+
+
+@pytest.fixture
+def root(tmp_path):
+    return tmp_path / "root"
+
+
+def stored(folder) -> state.WatchState:
+    loaded = state.load(folder)
+    assert loaded.status == "ok"
+    return loaded.state
+
+
+def seed(folder, root, *rows):
+    """Seed a quiet state (no decision among the rows, so nothing may be sent)."""
+    quiet = Sender()
+    result = tick(folder, root, obs(0, *rows), send=quiet, now=at(0))
+    assert quiet.calls == [] and result.outcome is None
+    return stored(folder)
+
+
+# --- the first tick and the quiet tick --------------------------------------------------------------
+
+
+def test_a_first_complete_tick_without_decisions_seeds_and_sends_nothing(folder, root):
+    s = seed(folder, root, row("orca:d1"))
+
+    assert s.seeded and "orca:d1" in s.baseline
+    assert s.pending is None and s.seq == 0
+
+
+def test_a_first_tick_with_an_outstanding_decision_sends_one_bootstrap_of_it_only(
+    folder, root
+):
+    send = Sender()
+
+    tick(
+        folder,
+        root,
+        obs(0, row("orca:d1"), row("orca:d2", kind="a", cls="waiting")),
+        send=send,
+        now=at(0),
+    )
+
+    assert len(send.calls) == 1
+    changes = send.calls[0][2]["changes"]
+    assert [c["kind"] for c in changes] == ["bootstrap"]
+    assert [r["row_id"] for r in changes[0]["rows"]] == ["orca:d2"]
+    s = stored(folder)
+    assert (
+        s.pending is None and s.seq == 1 and set(s.baseline) == {"orca:d1", "orca:d2"}
+    )
+
+
+def test_an_incomplete_first_tick_seeds_nothing_sends_nothing_and_writes_no_file(
+    folder, root
+):
+    send = Sender()
+
+    result = tick(
+        folder,
+        root,
+        obs(0, row("orca:d1", kind="a"), complete=False),
+        send=send,
+        now=at(0),
+    )
+
+    assert result.outcome is None and send.calls == []
+    assert not (folder / state.STATE_NAME).exists()
+
+
+def test_a_quiet_unchanged_tick_does_not_write(folder, root):
+    seed(folder, root, row("orca:d1"))
+    before = (folder / state.STATE_NAME).read_bytes()
+    save = Saver()
+
+    tick(folder, root, obs(300, row("orca:d1")), send=Sender(), now=at(300), save=save)
+
+    assert save.writes == 0
+    assert (folder / state.STATE_NAME).read_bytes() == before
+
+
+# --- an accepted send --------------------------------------------------------------------------------
+
+
+def test_an_accepted_send_moves_the_baseline_and_counts_up_the_sequence(folder, root):
+    seed(folder, root, row("orca:d1"))
+    send = Sender()
+
+    result = tick(
+        folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300)
+    )
+
+    (subject, body, payload) = send.calls[0]
+    assert result.outcome is None and result.event_id == payload["event_id"]
+    assert len(payload["event_id"]) == 16 and subject.endswith(payload["event_id"])
+    assert body.splitlines()[0] == f"[SWEEP-CHANGE] {payload['event_id']}"
+    assert payload["source"] == "coord-watch" and payload["run"] == RUN
+    assert payload["seq"] == 0 and payload["epoch"] == 1
+    assert payload["coverage"] == {"complete": True}
+    s = stored(folder)
+    assert "orca:d2" in s.baseline and s.seq == 1
+    assert s.pending is None and s.obligations == [] and s.send_refusals == 0
+
+
+def test_the_event_id_is_the_same_for_the_same_content(folder, root):
+    a = pending.event_id("r", RUN, 1, 0, [{"kind": "new_row", "row_id": "x"}])
+    b = pending.event_id("r", RUN, 1, 0, [{"kind": "new_row", "row_id": "x"}])
+    c = pending.event_id("r", RUN, 1, 1, [{"kind": "new_row", "row_id": "x"}])
+
+    assert a == b and a != c and len(a) == 16
+
+
+def test_a_long_event_is_capped_at_twenty_lines_and_then_says_how_many_more(
+    folder, root
+):
+    seed(folder, root, row("orca:base"))
+    rows = [row("orca:base"), *[row(f"orca:n{i:02d}") for i in range(30)]]
+    send = Sender()
+
+    tick(folder, root, obs(300, *rows), send=send, now=at(300))
+
+    lines = send.calls[0][1].splitlines()
+    assert len(lines) == 1 + BOOTSTRAP_LINES + 1
+    assert lines[-1] == "and 10 more"
+    assert len(send.calls[0][2]["changes"]) == 30  # the payload keeps every change
+
+
+# --- state (a) before the send --------------------------------------------------------------------------
+
+
+def test_a_failed_state_write_means_nothing_is_sent(folder, root):
+    seed(folder, root, row("orca:d1"))
+    send = Sender()
+
+    with pytest.raises(OSError):
+        tick(
+            folder,
+            root,
+            obs(300, row("orca:d1"), row("orca:d2")),
+            send=send,
+            now=at(300),
+            save=Saver(fail=1),
+        )
+
+    assert send.calls == []
+    assert stored(folder).pending is None
+
+
+def test_state_a_is_on_disk_when_the_send_is_made(folder, root):
+    seed(folder, root, row("orca:d1"))
+    seen = []
+
+    def send(subject, body, payload):
+        seen.append(stored(folder).pending)
+        return ACCEPTED
+
+    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
+
+    assert (
+        seen[0] is not None and seen[0]["payload"]["changes"][0]["row_id"] == "orca:d2"
+    )
+
+
+# --- refused and uncertain sends --------------------------------------------------------------------
+
+
+def test_a_refused_send_keeps_the_slot_and_two_in_a_row_give_send_refused(folder, root):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(REFUSED, REFUSED, ACCEPTED)
+    both = obs(300, row("orca:d1"), row("orca:d2"))
+
+    first = tick(folder, root, both, send=send, now=at(300))
+    after_first = stored(folder)
+    second = tick(folder, root, both, send=send, now=at(600))
+    third = tick(folder, root, both, send=send, now=at(900))
+
+    assert first.outcome is None
+    assert after_first.pending["attempts"] == 1 and after_first.send_refusals == 1
+    assert second.outcome == SEND_REFUSED and stored(folder).seq == 1
+    assert third.outcome is None
+    ids = {c[2]["event_id"] for c in send.calls}
+    assert len(ids) == 1 and len(send.calls) == 3  # the same event every time
+    s = stored(folder)
+    assert s.pending is None and s.send_refusals == 0 and "orca:d2" in s.baseline
+
+
+def test_an_uncertain_send_keeps_the_slot_and_the_resend_says_a_duplicate_is_possible(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(UNCERTAIN, ACCEPTED)
+    both = obs(300, row("orca:d1"), row("orca:d2"))
+
+    first = tick(folder, root, both, send=send, now=at(300))
+    kept = stored(folder).pending
+    second = tick(folder, root, both, send=send, now=at(600))
+
+    assert first.outcome == SEND_UNCERTAIN
+    assert kept["duplicate_possible"] is True
+    assert (
+        "duplicate_possible" not in kept["payload"]
+    )  # the stored payload is immutable
+    assert "duplicate_possible" not in send.calls[0][2]
+    assert send.calls[1][2]["duplicate_possible"] is True
+    assert send.calls[1][2]["event_id"] == send.calls[0][2]["event_id"]
+    assert second.outcome is None and stored(folder).pending is None
+
+
+def test_an_answer_that_is_neither_accepted_nor_refused_counts_as_uncertain(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+
+    result = tick(
+        folder,
+        root,
+        obs(300, row("orca:d1"), row("orca:d2")),
+        send=Sender("garbage"),
+        now=at(300),
+    )
+
+    assert result.outcome == SEND_UNCERTAIN
+    assert stored(folder).pending["duplicate_possible"] is True
+
+
+def test_an_accepted_resend_delivers_the_old_event_and_the_new_fact_waits_for_the_next_tick(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(REFUSED, ACCEPTED, ACCEPTED)
+
+    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
+    tick(
+        folder,
+        root,
+        obs(600, row("orca:d1"), row("orca:d2"), row("orca:d3")),
+        send=send,
+        now=at(600),
+    )
+
+    # the second tick resent the old event first; it was accepted, so d3 was not in it
+    assert [c["row_id"] for c in send.calls[1][2]["changes"]] == ["orca:d2"]
+    assert set(stored(folder).baseline) == {"orca:d1", "orca:d2"}
+
+    tick(
+        folder,
+        root,
+        obs(900, row("orca:d1"), row("orca:d2"), row("orca:d3")),
+        send=send,
+        now=at(900),
+    )
+
+    assert [c["row_id"] for c in send.calls[2][2]["changes"]] == ["orca:d3"]
+    assert "orca:d3" in stored(folder).baseline
+
+
+# --- replacement and obligations ---------------------------------------------------------------------
+
+
+def test_new_changes_before_a_successful_send_replace_the_slot_and_name_the_old_id(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(UNCERTAIN, REFUSED, ACCEPTED)
+    base = [row("orca:d1"), row("orca:d2")]
+
+    tick(folder, root, obs(300, *base), send=send, now=at(300))
+    old = send.calls[0][2]["event_id"]
+    tick(folder, root, obs(600, *base, row("orca:d3")), send=send, now=at(600))
+    replaced = stored(folder).pending
+    tick(folder, root, obs(900, *base, row("orca:d3")), send=send, now=at(900))
+
+    assert replaced["supersedes"] == old and replaced["event_id"] != old
+    final = send.calls[-1][2]
+    assert final["supersedes"] == old
+    assert final["duplicate_possible"] is True  # the old event may already be stored
+    assert [c["row_id"] for c in final["changes"]] == ["orca:d2", "orca:d3"]
+    s = stored(folder)
+    assert s.pending is None and {"orca:d2", "orca:d3"} <= set(s.baseline)
+    assert s.obligations == []
+
+
+def test_a_positive_fact_the_new_list_no_longer_holds_stays_until_a_send_carries_it(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(REFUSED, REFUSED, ACCEPTED)
+
+    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
+    old = send.calls[0][2]["event_id"]
+    # d2 is gone again before any send was accepted, and d4 is new: the slot is replaced,
+    # but d2's arrival is still owed
+    gone = obs(600, row("orca:d1"), row("orca:d4"))
+    tick(folder, root, gone, send=send, now=at(600))
+    kept = stored(folder)
+    assert [c["row_id"] for c in kept.obligations] == ["orca:d2"]
+    assert kept.pending["supersedes"] == old
+
+    tick(folder, root, gone, send=send, now=at(900))
+
+    carried = send.calls[-1][2]
+    assert sorted((c["kind"], c["row_id"]) for c in carried["changes"]) == [
+        ("new_row", "orca:d2"),
+        ("new_row", "orca:d4"),
+    ]
+    assert stored(folder).obligations == []
+
+
+def test_when_the_new_list_is_the_old_list_the_slot_stays_exactly_as_written(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(REFUSED, REFUSED)
+
+    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
+    first = stored(folder).pending
+    tick(folder, root, obs(600, row("orca:d1")), send=send, now=at(600))
+    second = stored(folder).pending
+
+    # d2 vanished, but the slot already carries its arrival: same event, same payload
+    assert (
+        second["event_id"] == first["event_id"]
+        and second["payload"] == first["payload"]
+    )
+    assert second["attempts"] == 2 and second["supersedes"] is None
+
+
+def test_a_class_change_is_not_kept_as_an_obligation():
+    old = {
+        "changes": [
+            {"kind": "class_changed", "row_id": "a", "from": "working", "to": "idle"},
+            {"kind": "new_row", "row_id": "b", "from": None, "to": "working"},
+        ]
+    }
+
+    kept = pending._obligations(old, [], [])
+
+    assert [(c["kind"], c["row_id"]) for c in kept] == [("new_row", "b")]
+
+
+def test_at_the_obligation_bound_the_watcher_degrades_and_drops_nothing(folder, root):
+    seed(folder, root, row("orca:base"))
+    many = [row(f"orca:n{i:03d}") for i in range(OBLIGATION_BOUND)]
+    send = Sender(REFUSED, REFUSED)
+
+    tick(folder, root, obs(300, row("orca:base"), *many), send=send, now=at(300))
+    tick(folder, root, obs(600, row("orca:base")), send=send, now=at(600))
+
+    s = stored(folder)
+    kinds = [c["kind"] for c in s.pending["changes"]]
+    assert s.degraded is True
+    assert kinds.count("new_row") == OBLIGATION_BOUND and "watch_degraded" in kinds
+    assert len(s.obligations) == OBLIGATION_BOUND
+
+
+# --- crash injection ---------------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    ("save_args", "send_args"),
+    [
+        ({"crash_before": 1}, {}),  # before state (a)
+        ({"crash_after": 1}, {}),  # state (a) written, nothing sent
+        ({}, {"crash_before": 1}),  # the send never left
+        ({}, {"crash_after": 1}),  # the send left, the answer was lost
+        ({"crash_before": 2}, {}),  # accepted, state (b) not written
+        ({"crash_after": 2}, {}),  # state (b) written, then the process died
+    ],
+)
+def test_a_crash_at_any_write_or_send_loses_nothing_and_resends_the_same_event(
+    folder, root, save_args, send_args
+):
+    seed(folder, root, row("orca:d1"))
+    both = obs(300, row("orca:d1"), row("orca:d2"))
+    first = Sender(**send_args)
+
+    with pytest.raises(Crash):
+        tick(folder, root, both, send=first, now=at(300), save=Saver(**save_args))
+
+    second = Sender()
+    tick(folder, root, both, send=second, now=at(600))
+    third = Sender()
+    tick(folder, root, both, send=third, now=at(900))
+
+    s = stored(folder)
+    assert s.pending is None and "orca:d2" in s.baseline and s.seq == 1
+    ids = {c[2]["event_id"] for c in [*first.calls, *second.calls, *third.calls]}
+    assert len(ids) <= 1  # every send that went out was the same event
+    assert third.calls == []  # and once delivered nothing more is sent
+    delivered = first.calls + second.calls
+    assert delivered and delivered[-1][2]["changes"][0]["row_id"] == "orca:d2"
+
+
+# --- an invalid or recovering state file -------------------------------------------------------------
+
+
+def test_an_invalid_state_file_is_left_byte_identical_and_nothing_is_sent(folder, root):
+    path = folder / state.STATE_NAME
+    path.write_bytes(b'{"schema_version": 99}')
+    send = Sender()
+    save = Saver()
+
+    result = tick(
+        folder, root, obs(0, row("orca:d1", kind="a")), send=send, now=at(0), save=save
+    )
+
+    assert result.outcome == STATE_INVALID and result.state is None
+    assert send.calls == [] and save.writes == 0
+    assert path.read_bytes() == b'{"schema_version": 99}'
+    assert sorted(p.name for p in folder.iterdir()) == [state.STATE_NAME]
+
+
+def test_an_unusable_observation_with_a_valid_state_sends_nothing_and_counts(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender()
+
+    tick(folder, root, Unusable("input_unusable", "bad"), send=send, now=at(300))
+
+    assert send.calls == []
+    assert stored(folder).consecutive_unreadable == 1
+
+
+def test_a_new_epoch_after_a_quarantined_file_sends_one_full_state_bootstrap(
+    folder, root
+):
+    (folder / "watch.json.invalid-20261214T100000Z").write_text("broken")
+    send = Sender()
+
+    tick(
+        folder,
+        root,
+        obs(0, row("orca:d1"), row("orca:d2")),
+        send=send,
+        now=at(0),
+    )
+
+    assert len(send.calls) == 1
+    payload = send.calls[0][2]
+    assert payload["epoch"] == 2
+    (change,) = payload["changes"]
+    assert change["kind"] == "bootstrap" and change["full_state"] is True
+    assert [r["row_id"] for r in change["rows"]] == ["orca:d1", "orca:d2"]
+    names = sorted(p.name for p in folder.iterdir())
+    assert names == ["watch.json", "watch.json.recovered-20261214T100000Z"]
+    assert stored(folder).epoch == 2
+
+
+def test_the_quarantined_file_is_renamed_only_after_the_bootstrap_is_accepted(
+    folder, root
+):
+    sibling = folder / "watch.json.invalid-20261214T100000Z"
+    sibling.write_text("broken")
+    send = Sender(REFUSED, ACCEPTED)
+    both = obs(0, row("orca:d1"))
+
+    tick(folder, root, both, send=send, now=at(0))
+
+    assert sibling.exists()  # not accepted yet: still quarantined
+    assert stored(folder).pending["recovery"] is True
+
+    tick(folder, root, both, send=send, now=at(300))
+
+    assert not sibling.exists()
+    assert (folder / "watch.json.recovered-20261214T100000Z").read_text() == "broken"
+    assert len(send.calls) == 2
+    assert send.calls[0][2]["event_id"] == send.calls[1][2]["event_id"]
+
+
+def test_a_recovery_with_an_incomplete_first_tick_sends_nothing_and_renames_nothing(
+    folder, root
+):
+    sibling = folder / "watch.json.invalid-20261214T100000Z"
+    sibling.write_text("broken")
+    send = Sender()
+
+    tick(folder, root, obs(0, row("orca:d1"), complete=False), send=send, now=at(0))
+
+    assert send.calls == [] and sibling.exists()
+    assert not (folder / state.STATE_NAME).exists()
+
+
+def test_the_state_file_is_plain_json_with_the_pending_slot_inside(folder, root):
+    seed(folder, root, row("orca:d1"))
+    tick(
+        folder,
+        root,
+        obs(300, row("orca:d1"), row("orca:d2")),
+        send=Sender(REFUSED),
+        now=at(300),
+    )
+
+    data = json.loads((Path(folder) / state.STATE_NAME).read_text())
+
+    assert data["schema_version"] == 1
+    assert data["pending"]["payload"]["changes"][0]["row_id"] == "orca:d2"
+    assert data["send_refusals"] == 1
+
+
+# --- review findings of Task 8 (first review) --------------------------------------------------------
+
+
+def test_a_replacement_that_is_itself_sent_uncertain_is_resent_with_the_flag_true(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    send = Sender(REFUSED, REFUSED, UNCERTAIN, ACCEPTED)
+    base = [row("orca:d1"), row("orca:d2")]
+
+    tick(folder, root, obs(300, *base), send=send, now=at(300))
+    tick(folder, root, obs(600, *base, row("orca:d3")), send=send, now=at(600))
+    third = tick(folder, root, obs(900, *base, row("orca:d3")), send=send, now=at(900))
+    tick(folder, root, obs(1200, *base, row("orca:d3")), send=send, now=at(1200))
+
+    assert third.outcome == SEND_UNCERTAIN
+    assert (
+        send.calls[2][2]["duplicate_possible"] is False
+    )  # first try of the replacement
+    assert send.calls[3][2]["duplicate_possible"] is True  # it may be stored now
+    assert send.calls[3][2]["event_id"] == send.calls[2][2]["event_id"]
+
+
+def test_a_health_change_on_a_tick_that_resends_an_accepted_event_is_not_lost(
+    folder, root
+):
+    seed(folder, root, row("orca:d1"))
+    unusable = Unusable("input_unusable", "bad")
+    waiting = [
+        REFUSED
+    ] * HEALTH_LIMIT  # the new row, then the unreadable ticks up to the limit
+    send = Sender(*waiting, ACCEPTED, ACCEPTED)
+
+    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
+    for n in range(HEALTH_LIMIT - 1):
+        tick(folder, root, unusable, send=send, now=at(600 + n))
+    # this tick reaches the limit, but its only send is the accepted resend of the old event
+    tick(folder, root, unusable, send=send, now=at(900))
+    assert [c[2]["changes"][0]["kind"] for c in send.calls[-1:]] == ["new_row"]
+
+    tick(folder, root, unusable, send=send, now=at(1200))
+
+    final = send.calls[-1][2]
+    assert [c["kind"] for c in final["changes"]] == ["watch_degraded"]
+
+
+def test_a_candidate_for_a_row_the_new_baseline_lacks_is_dropped_on_accept():
+    slot = {"snapshot": {"orca:d1": {}}}
+    s = state.WatchState(
+        candidates={"gone:orca:d2": {"n": 1}, "diff:orca:d1": {"n": 1}},
+        baseline={"orca:d1": {}, "orca:d2": {}},
+    )
+
+    done = pending._accept(s, slot)
+
+    assert set(done.candidates) == {"diff:orca:d1"}
+
+
+def test_a_bootstrap_body_counts_the_rows_it_could_not_list(folder, root):
+    rows = [row(f"orca:d{i:02d}", kind="a", cls="waiting") for i in range(25)]
+    send = Sender()
+
+    tick(folder, root, obs(0, *rows), send=send, now=at(0))
+
+    lines = send.calls[0][1].splitlines()
+    assert len(lines) == 1 + BOOTSTRAP_LINES + 1 and lines[-1] == "and 5 more"
+
+
+def test_a_damaged_pending_slot_ends_as_state_invalid_and_is_not_touched(folder, root):
+    seed(folder, root, row("orca:d1"))
+    tick(
+        folder,
+        root,
+        obs(300, row("orca:d1"), row("orca:d2")),
+        send=Sender(REFUSED),
+        now=at(300),
+    )
+    path = folder / state.STATE_NAME
+    data = json.loads(path.read_text())
+    del data["pending"]["payload"]
+    path.write_text(json.dumps(data))
+    before = path.read_bytes()
+    send = Sender()
+
+    result = tick(folder, root, obs(600, row("orca:d1")), send=send, now=at(600))
+
+    assert result.outcome == STATE_INVALID and send.calls == []
+    assert path.read_bytes() == before
diff --git a/tests/coord_watch/test_state.py b/tests/coord_watch/test_state.py
new file mode 100644
index 000000000..7646c561e
--- /dev/null
+++ b/tests/coord_watch/test_state.py
@@ -0,0 +1,197 @@
+"""The watcher's state file (issue 1347, Task 8): load, validate, save and the sibling renames."""
+
+from __future__ import annotations
+
+import json
+import os
+
+import pytest
+
+from superclaude.cli.coord_watch import state as watch_state
+from superclaude.cli.coord_watch.changes import DetectorState
+from superclaude.cli.coord_watch.state import (
+    INVALID_PREFIX,
+    RECOVERED_PREFIX,
+    STATE_NAME,
+    WatchState,
+    load,
+    mark_recovered,
+    save,
+)
+
+SLOT = {
+    "event_id": "abc",
+    "subject": "Sweep change abc",
+    "body": "[SWEEP-CHANGE] abc",
+    "payload": {"event_id": "abc"},
+    "snapshot": {},
+    "changes": [],
+    "attempts": 0,
+    "duplicate_possible": False,
+}
+
+
+def full_state() -> WatchState:
+    return WatchState(
+        epoch=2,
+        seq=7,
+        run="run_aaaaaaaaaaaa",
+        root="/checkout",
+        window="6h",
+        baseline={"orca:d1": {"class": "working", "first_seen_at": "t"}},
+        candidates={"diff:orca:d1": {"kind": "class_changed", "agree_count": 1}},
+        unread_ticks={"orca:d1": 2},
+        consecutive_unreadable=1,
+        degraded=True,
+        seeded=True,
+        pending=SLOT,
+        obligations=[{"kind": "new_row", "row_id": "orca:d9"}],
+        send_refusals=1,
+    )
+
+
+def test_a_missing_folder_or_file_is_missing_and_not_recovering(tmp_path):
+    for folder in (tmp_path, tmp_path / "nowhere"):
+        assert load(folder) == watch_state.Loaded("missing", None, False, 1)
+
+
+def test_a_saved_state_loads_back_the_same(tmp_path):
+    original = full_state()
+
+    save(tmp_path, original)
+    loaded = load(tmp_path)
+
+    assert loaded.status == "ok" and loaded.state == original
+    assert json.loads((tmp_path / STATE_NAME).read_text())["schema_version"] == 1
+
+
+def test_the_detector_part_round_trips_through_the_state():
+    state = full_state()
+    detector = DetectorState(baseline={"a": {"x": 1}}, seeded=False, degraded=False)
+
+    changed = state.with_detector(detector)
+
+    assert changed.detector() == detector
+    assert (changed.epoch, changed.seq, changed.pending) == (2, 7, state.pending)
+
+
+BAD = {
+    "garbage": b"{not json",
+    "empty": b"",
+    "not an object": b'["x"]',
+    "unknown version": json.dumps(
+        {**full_state().to_json(), "schema_version": 2}
+    ).encode(),
+    "missing version": json.dumps(
+        {k: v for k, v in full_state().to_json().items() if k != "schema_version"}
+    ).encode(),
+    "wrong type": json.dumps({**full_state().to_json(), "epoch": "two"}).encode(),
+    "bool for an int": json.dumps({**full_state().to_json(), "seq": True}).encode(),
+    "baseline row not an object": json.dumps(
+        {**full_state().to_json(), "baseline": {"a": 1}}
+    ).encode(),
+    "pending not an object": json.dumps(
+        {**full_state().to_json(), "pending": 5}
+    ).encode(),
+    "pending slot without its payload": json.dumps(
+        {
+            **full_state().to_json(),
+            "pending": {k: v for k, v in SLOT.items() if k != "payload"},
+        }
+    ).encode(),
+    "pending slot with a wrong type": json.dumps(
+        {**full_state().to_json(), "pending": {**SLOT, "attempts": "one"}}
+    ).encode(),
+    "missing field": json.dumps(
+        {k: v for k, v in full_state().to_json().items() if k != "obligations"}
+    ).encode(),
+}
+
+
+@pytest.mark.parametrize("name", list(BAD))
+def test_an_unusable_file_is_invalid_and_load_leaves_it_untouched(tmp_path, name):
+    path = tmp_path / STATE_NAME
+    path.write_bytes(BAD[name])
+    before = (path.read_bytes(), os.stat(path).st_mtime_ns)
+
+    assert load(tmp_path).status == "invalid"
+
+    assert (path.read_bytes(), os.stat(path).st_mtime_ns) == before
+    assert sorted(p.name for p in tmp_path.iterdir()) == [STATE_NAME]
+
+
+def test_a_file_over_the_size_bound_is_invalid_without_being_read(tmp_path):
+    path = tmp_path / STATE_NAME
+    with open(path, "wb") as handle:
+        handle.truncate(watch_state.MAX_BYTES + 1)
+
+    assert load(tmp_path).status == "invalid"
+
+
+def test_a_folder_or_a_symlink_named_watch_json_is_invalid(tmp_path):
+    (tmp_path / STATE_NAME).mkdir()
+    assert load(tmp_path).status == "invalid"
+
+    other = tmp_path / "other"
+    other.mkdir()
+    real = other / "real.json"
+    save(other, full_state())
+    (other / STATE_NAME).rename(real)
+    (other / STATE_NAME).symlink_to(real)
+    assert load(other).status == "invalid"
+
+
+def test_a_missing_file_next_to_an_invalid_sibling_is_recovering_with_a_new_epoch(
+    tmp_path,
+):
+    (tmp_path / f"{INVALID_PREFIX}20261214T100000Z").write_text("old bytes")
+
+    loaded = load(tmp_path)
+
+    assert (loaded.status, loaded.recovering, loaded.epoch) == ("missing", True, 2)
+
+
+def test_each_earlier_recovery_adds_one_to_the_new_epoch(tmp_path):
+    (tmp_path / f"{RECOVERED_PREFIX}20261201T100000Z").write_text("older")
+    (tmp_path / f"{INVALID_PREFIX}20261214T100000Z").write_text("old")
+
+    assert load(tmp_path).epoch == 3
+
+
+def test_a_recovered_sibling_alone_is_not_a_recovery(tmp_path):
+    (tmp_path / f"{RECOVERED_PREFIX}20261201T100000Z").write_text("older")
+
+    assert load(tmp_path) == watch_state.Loaded("missing", None, False, 1)
+
+
+def test_mark_recovered_renames_each_sibling_to_its_own_suffix_and_keeps_the_bytes(
+    tmp_path,
+):
+    (tmp_path / f"{INVALID_PREFIX}A").write_bytes(b"first")
+    (tmp_path / f"{INVALID_PREFIX}B").write_bytes(b"second")
+
+    done = mark_recovered(tmp_path)
+
+    assert done == [f"{RECOVERED_PREFIX}A", f"{RECOVERED_PREFIX}B"]
+    assert (tmp_path / f"{RECOVERED_PREFIX}A").read_bytes() == b"first"
+    assert (tmp_path / f"{RECOVERED_PREFIX}B").read_bytes() == b"second"
+    assert not list(tmp_path.glob(f"{INVALID_PREFIX}*"))
+
+
+def test_mark_recovered_never_replaces_a_name_that_is_taken(tmp_path):
+    (tmp_path / f"{RECOVERED_PREFIX}A").write_bytes(b"already there")
+    (tmp_path / f"{INVALID_PREFIX}A").write_bytes(b"new")
+
+    done = mark_recovered(tmp_path)
+
+    assert done == [f"{RECOVERED_PREFIX}A-2"]
+    assert (tmp_path / f"{RECOVERED_PREFIX}A").read_bytes() == b"already there"
+    assert (tmp_path / f"{RECOVERED_PREFIX}A-2").read_bytes() == b"new"
+
+
+def test_save_replaces_the_file_whole_and_leaves_no_temp_file(tmp_path):
+    save(tmp_path, full_state())
+    save(tmp_path, WatchState(run="run_bbbbbbbbbbbb"))
+
+    assert sorted(p.name for p in tmp_path.iterdir()) == [STATE_NAME]
+    assert load(tmp_path).state.run == "run_bbbbbbbbbbbb"


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
New modules state.py and pending.py import changes.py (Task 7, unchanged), observation.py (Task 6, unchanged) and the engine's write_atomic (src/superclaude/cli/engine/state.py, unchanged). Nothing else imports state.py or pending.py yet (Task 9 and Task 10 will); no dependent outside the diff.
The module state-invalid outcome is returned as the reason token `state_invalid` in TickResult.outcome; mapping it to a degraded module output is Task 10, not this task. The send callable returns the strings accepted|refused|uncertain; the real sender is Task 9.
Test log: .dev/tasks/to-do/TASK-WF-sweepEngineStage-20261214-131253/artifacts/t8-test.log (129 passed in tests/coord_watch, 50 of them for this task).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 (blocking, family dup-flag): build_event wrote payload["duplicate_possible"]=False into every replacement, and _wire only overrode it when the key was absent, so a replacement sent uncertain was resent with false. Fix applied: pending.py _wire now overrides unless the payload value is already True. Family probe: every reader of duplicate_possible (build_event param, _after_failure, _wire, deliver replacement call) was read; no other site tests key presence.
F1.2 (blocking, family change-loss): on an accepted resend the tick's own detector changes were dropped and the detector state (degraded, consecutive_unreadable) was adopted, so watch_degraded / watch_recovered, emitted only on the flag moving, were never announced. Fix applied: pending.py deliver keeps the pre-tick degraded and consecutive_unreadable on that path. Family probe: the only other place d.changes is not carried into an event is the "nothing left to say" branch, which is reached only when the merged list is empty.
Medium findings also fixed (not required): F1.3 bootstrap "and N more" count, F1.4 stale candidates dropped in _accept, F1.5 damaged pending slot is invalid in state.py _from_json. New tests for each are at the end of tests/coord_watch/test_pending.py and in BAD of tests/coord_watch/test_state.py.

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
