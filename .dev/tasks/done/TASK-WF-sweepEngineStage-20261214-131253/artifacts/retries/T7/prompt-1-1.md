76bbdd13639928c42e80412bf461a3c99a10647f
Review one task for spec compliance.

Task brief: ## Task 7: Build the change detector

Depends on: Task 6

Create src/superclaude/cli/coord_watch/changes.py and tests/coord_watch/test_changes.py, implementing sections 7.1 to 7.3 of the design-spec.md named in Task 6: `new_row` and `new_decision` at once; `class_changed` and `result_changed` only after a second distinct observation at least 240 seconds after the first (the observation identity is `observed_at`); `row_gone` only with positive proof that the scan was complete and after the same 240 second rule; six unread ticks mark a row `stuck_partial`; a revert clears the candidate; `watch_degraded` and `watch_recovered` health events; the `bootstrap` change kind (F2); the first seed keeps every row in the baseline silently and sends one capped `bootstrap` change of the outstanding decisions only, or nothing when there are none (DA-9, N3). Time comes in as an argument; the module reads no clock.

Acceptance criteria:
- T7.AC1: A table-driven test covers every row of the design's section 7.2 table, and one test per rule: hysteresis floor of 240 seconds, two ticks over one `observed_at` counting once, absence without positive proof removing nothing, revert before confirmation sending nothing.
- T7.AC2: A test shows an empty change list and no pending slot is a quiet tick that leaves the baseline untouched.
- T7.AC3: A test shows the detector emits a `bootstrap` change from a complete observation and none from an incomplete one (N4).
- T7.AC4: `uv run pytest tests/coord_watch/test_changes.py -q` passes.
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
Start sha: 76bbdd13639928c42e80412bf461a3c99a10647f
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/changes.py b/src/superclaude/cli/coord_watch/changes.py
new file mode 100644
index 000000000..d5e2ee782
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/changes.py
@@ -0,0 +1,355 @@
+"""The change detector of the watcher (issue 1347, Task 7; design-spec.md sections 7.1 to 7.3).
+
+``detect`` compares one observation with the baseline the watcher last delivered and returns the
+changes worth a wake. It is a pure function: time comes in only as the ``observed_at`` of the
+observation (the observation identity) and the ``now`` stamp that is recorded in new baseline records;
+the module reads no clock, starts no process and writes no file. ``DetectorState`` holds only JSON
+types, so the state file of Task 8 can store it as it is.
+
+Two baselines come out. ``Detection.baseline`` is what to store now: the input baseline plus silent
+bookkeeping only (the seed, a row first seen in a terminal ask, a row that vanished before it was
+announced). ``Detection.snapshot`` is what the baseline becomes once the changes of this detection
+are delivered; the pending-slot code adopts it on an accepted send.
+
+Rules (section 7.2): ``new_row`` and ``new_decision`` at once; a difference in a watched field, a
+disappearance of a row (only with the positive proof that the scan was complete) and a revert need two
+distinct observations at least ``HYSTERESIS_S`` apart; an unread row neither advances nor resets its
+candidate; a first seed keeps every row silently and reports only the outstanding decisions.
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass, field
+from datetime import datetime, timezone
+from typing import Any
+
+from .observation import (
+    INPUT_UNUSABLE,
+    TERMINAL_ASK,
+    Observation,
+    Row,
+    Unusable,
+    diff_fields,
+    fold,
+)
+
+HYSTERESIS_S = (
+    240  # the floor between two distinct observations that confirm a candidate
+)
+STUCK_TICKS = 6  # unread observations in a row after which a row is ``stuck_partial``
+HEALTH_LIMIT = 3  # unusable observations in a row after which the watcher is degraded
+BOOTSTRAP_LINES = 20  # a bootstrap lists at most this many rows, then "and N more"
+KIND_ORDER = (
+    "bootstrap",
+    "new_row",
+    "new_decision",
+    "class_changed",
+    "result_changed",
+    "row_gone",
+    "watch_degraded",
+    "watch_recovered",
+)
+_STAMP = "%Y-%m-%dT%H:%M:%SZ"
+
+
+@dataclass(frozen=True)
+class DetectorState:
+    """What the detector carries between ticks (JSON types only)."""
+
+    baseline: dict[str, dict[str, Any]] = field(default_factory=dict)
+    candidates: dict[str, dict[str, Any]] = field(default_factory=dict)
+    unread_ticks: dict[str, int] = field(default_factory=dict)
+    consecutive_unreadable: int = 0
+    degraded: bool = False
+    seeded: bool = False
+
+
+@dataclass(frozen=True)
+class Detection:
+    """The result of one ``detect``: the changes and the state to carry on with."""
+
+    changes: tuple[dict[str, Any], ...]
+    baseline: dict[str, dict[str, Any]]
+    snapshot: dict[str, dict[str, Any]]
+    candidates: dict[str, dict[str, Any]]
+    unread_ticks: dict[str, int]
+    stuck_partial: tuple[str, ...]
+    consecutive_unreadable: int
+    degraded: bool
+    seeded: bool
+    complete: bool
+
+    @property
+    def quiet(self) -> bool:
+        return not self.changes
+
+    def state(self) -> DetectorState:
+        """The state to store now (``baseline`` holds only silent bookkeeping)."""
+        return DetectorState(
+            self.baseline,
+            self.candidates,
+            self.unread_ticks,
+            self.consecutive_unreadable,
+            self.degraded,
+            self.seeded,
+        )
+
+
+def epoch(text: str) -> float | None:
+    """Seconds since the epoch of an ``observed_at`` stamp, or None when it does not parse."""
+    try:
+        return datetime.strptime(text, _STAMP).replace(tzinfo=timezone.utc).timestamp()
+    except (TypeError, ValueError):
+        return None
+
+
+def _change(kind: str, row_id: str, frm: Any, to: Any, **extra: Any) -> dict[str, Any]:
+    return {"kind": kind, "row_id": row_id, "from": frm, "to": to, **extra}
+
+
+def _sorted(changes: list[dict[str, Any]]) -> tuple[dict[str, Any], ...]:
+    return tuple(
+        sorted(changes, key=lambda c: (KIND_ORDER.index(c["kind"]), c["row_id"]))
+    )
+
+
+def _bootstrap(rows: list[Row], full_state: bool) -> dict[str, Any]:
+    listed = [
+        {"row_id": r.row_id, "class": r.class_name, "waiting_kind": r.waiting_kind}
+        for r in rows[:BOOTSTRAP_LINES]
+    ]
+    return _change(
+        "bootstrap",
+        "",
+        None,
+        None,
+        full_state=full_state,
+        rows=listed,
+        more=max(0, len(rows) - BOOTSTRAP_LINES),
+    )
+
+
+def _health_only(obs: Unusable | Observation, state: DetectorState) -> Detection:
+    """A tick that read nothing usable: count it and, at the health limit, report it once."""
+    count = state.consecutive_unreadable + 1
+    changes: list[dict[str, Any]] = []
+    degraded = state.degraded
+    if count >= HEALTH_LIMIT and not degraded:
+        reason = obs.detail if isinstance(obs, Unusable) else INPUT_UNUSABLE
+        changes.append(_change("watch_degraded", "", None, reason))
+        degraded = True
+    return Detection(
+        changes=_sorted(changes),
+        baseline=state.baseline,
+        snapshot=state.baseline,
+        candidates=state.candidates,
+        unread_ticks=state.unread_ticks,
+        stuck_partial=(),
+        consecutive_unreadable=count,
+        degraded=degraded,
+        seeded=state.seeded,
+        complete=False,
+    )
+
+
+def _seed(
+    obs: Observation, state: DetectorState, now: str, recovery: bool
+) -> Detection:
+    """The first seed (or a recovery): every row goes into the baseline now, silently.
+
+    Only a complete observation seeds; an incomplete one leaves the state missing. The seed reports
+    the outstanding decisions once as a capped ``bootstrap`` (nothing when there are none); a recovery
+    reports the full state.
+    """
+    if not obs.complete:
+        return Detection(
+            changes=(),
+            baseline=state.baseline,
+            snapshot=state.baseline,
+            candidates=state.candidates,
+            unread_ticks=state.unread_ticks,
+            stuck_partial=(),
+            consecutive_unreadable=0,
+            degraded=state.degraded,
+            seeded=False,
+            complete=False,
+        )
+    rows = [obs.rows[i] for i in sorted(obs.rows)]
+    baseline = {r.row_id: {**fold(None, r, now), "entered_in_ask": False} for r in rows}
+    decisions = [r for r in rows if r.decision]
+    changes: list[dict[str, Any]] = []
+    if recovery:
+        changes.append(_bootstrap(rows, True))
+    elif decisions:
+        changes.append(_bootstrap(decisions, False))
+    return Detection(
+        changes=_sorted(changes),
+        baseline=baseline,
+        snapshot=baseline,
+        candidates={},
+        unread_ticks={},
+        stuck_partial=(),
+        consecutive_unreadable=0,
+        degraded=False,
+        seeded=True,
+        complete=True,
+    )
+
+
+def _was_decision(record: dict[str, Any]) -> bool:
+    return record.get("waiting_kind") is not None and record.get("rule") != TERMINAL_ASK
+
+
+def detect(
+    obs: Observation | Unusable,
+    state: DetectorState,
+    now: str,
+    *,
+    recovery: bool = False,
+) -> Detection:
+    """Compare ``obs`` with the baseline of ``state``; never changes its arguments.
+
+    ``now`` is stored as ``first_seen_at`` of new baseline records. ``recovery`` makes a seeding
+    detection send a full-state bootstrap (a new epoch after a quarantined state file).
+    """
+    at = epoch(obs.observed_at) if isinstance(obs, Observation) else None
+    if isinstance(obs, Observation) and at is None:
+        obs = Unusable(INPUT_UNUSABLE, "observed_at")
+    if isinstance(obs, Unusable):
+        return _health_only(obs, state)
+    if not state.seeded:
+        return _seed(obs, state, now, recovery)
+    assert at is not None
+
+    baseline = {k: dict(v) for k, v in state.baseline.items()}
+    snapshot = {k: dict(v) for k, v in state.baseline.items()}
+    candidates = {k: dict(v) for k, v in state.candidates.items()}
+    unread_ticks = dict(state.unread_ticks)
+    changes: list[dict[str, Any]] = []
+    stuck: list[str] = []
+
+    def confirmed(cand: dict[str, Any]) -> bool:
+        first = epoch(cand["first_obs_at"])
+        return (
+            first is not None
+            and obs.observed_at != cand["last_obs_id"]
+            and at - first >= HYSTERESIS_S
+        )
+
+    def candidate(kind: str, frm: Any, to: Any) -> dict[str, Any]:
+        return {
+            "kind": kind,
+            "from": frm,
+            "to": to,
+            "first_obs_at": obs.observed_at,
+            "agree_count": 1,
+            "last_obs_id": obs.observed_at,
+        }
+
+    def announce(row: Row) -> None:
+        changes.append(_change("new_row", row.row_id, None, row.fields()))
+        if row.decision:
+            changes.append(_change("new_decision", row.row_id, None, row.fields()))
+
+    for row_id in sorted(obs.rows):
+        row = obs.rows[row_id]
+        prev = state.baseline.get(row_id)
+        diff_key, gone_key = f"diff:{row_id}", f"gone:{row_id}"
+        candidates.pop(gone_key, None)  # a row that reappears clears its disappearance
+        if row.unread:
+            unread_ticks[row_id] = unread_ticks.get(row_id, 0) + 1
+            if unread_ticks[row_id] >= STUCK_TICKS:
+                stuck.append(row_id)
+        else:
+            unread_ticks.pop(row_id, None)
+
+        if prev is None:
+            if (
+                row.terminal_ask
+            ):  # stored frozen; its new_row waits until it leaves the ask
+                record = fold(None, row, now)
+                baseline[row_id] = snapshot[row_id] = record
+            else:
+                announce(row)
+                snapshot[row_id] = fold(None, row, now)
+            continue
+        if prev.get("entered_in_ask"):
+            if not row.terminal_ask:  # it left the ask: announce it now
+                announce(row)
+                snapshot[row_id] = fold(None, row, prev.get("first_seen_at", now))
+            continue
+        if row.terminal_ask:  # frozen: the ask itself moves nothing
+            continue
+        if row.decision and not _was_decision(prev):
+            changes.append(_change("new_decision", row_id, None, row.fields()))
+            snapshot[row_id] = fold(prev, row, now)
+            candidates.pop(diff_key, None)
+            continue
+        if row.unread:  # neither advances nor resets a candidate
+            continue
+        diff = diff_fields(prev, row)
+        if not diff:
+            candidates.pop(diff_key, None)  # a revert before confirmation sends nothing
+            continue
+        kind = "result_changed" if diff == ["result"] else "class_changed"
+        frm = {f: prev.get(f) for f in diff}
+        to = {f: row.fields()[f] for f in diff}
+        cand = candidates.get(diff_key)
+        if cand is None or cand["kind"] != kind or cand["to"] != to:
+            candidates[diff_key] = candidate(kind, frm, to)
+        elif confirmed(cand):
+            changes.append(_change(kind, row_id, frm, to))
+            candidates.pop(diff_key)
+            snapshot[row_id] = fold(prev, row, now)
+
+    for row_id in sorted(set(state.baseline) - set(obs.rows)):
+        prev = state.baseline[row_id]
+        candidates.pop(f"diff:{row_id}", None)
+        if prev.get("entered_in_ask"):  # it was never announced, so it is not "gone"
+            baseline.pop(row_id, None)
+            snapshot.pop(row_id, None)
+            continue
+        if not obs.complete:  # a partial scan removes nothing
+            continue
+        gone_key = f"gone:{row_id}"
+        cand = candidates.get(gone_key)
+        if cand is None:
+            candidates[gone_key] = candidate("row_gone", fields_of(prev), None)
+        elif confirmed(cand):
+            changes.append(_change("row_gone", row_id, fields_of(prev), None))
+            candidates.pop(gone_key)
+            snapshot.pop(row_id, None)
+    for row_id in [i for i in unread_ticks if i not in obs.rows]:
+        del unread_ticks[row_id]
+
+    degraded = state.degraded
+    if degraded and obs.complete:
+        changes.append(_change("watch_recovered", "", None, None))
+        degraded = False
+    return Detection(
+        changes=_sorted(changes),
+        baseline=baseline,
+        snapshot=snapshot,
+        candidates=candidates,
+        unread_ticks=unread_ticks,
+        stuck_partial=tuple(stuck),
+        consecutive_unreadable=0,
+        degraded=degraded,
+        seeded=True,
+        complete=obs.complete,
+    )
+
+
+def fields_of(record: dict[str, Any]) -> dict[str, Any]:
+    """The watched fields of a baseline record, for a ``row_gone`` change."""
+    return {
+        name: record.get(name)
+        for name in (
+            "class",
+            "waiting_kind",
+            "rule",
+            "policy",
+            "person_started",
+            "result",
+        )
+    }
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
new file mode 100644
index 000000000..b887f48af
--- /dev/null
+++ b/tests/coord_watch/test_changes.py
@@ -0,0 +1,496 @@
+"""The change detector (issue 1347, Task 7; design-spec.md section 7).
+
+The observations are built directly from ``Row`` objects, and time is the ``observed_at`` string of
+each observation, so no clock is read or patched. ``at(n)`` is the stamp ``n`` seconds after ``T0``.
+"""
+
+from __future__ import annotations
+
+import copy
+from datetime import datetime, timedelta, timezone
+
+from superclaude.cli.coord_watch import changes
+from superclaude.cli.coord_watch.changes import (
+    BOOTSTRAP_LINES,
+    HEALTH_LIMIT,
+    HYSTERESIS_S,
+    STUCK_TICKS,
+    DetectorState,
+    detect,
+)
+from superclaude.cli.coord_watch.observation import (
+    INPUT_UNUSABLE,
+    Observation,
+    Row,
+    Unusable,
+    fold,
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
+def row(row_id, *, cls="working", kind=None, rule="running", unread=False, result=None):
+    return Row(
+        row_id=row_id,
+        class_name=cls,
+        waiting_kind=kind,
+        rule=rule,
+        policy=None,
+        person_started=False,
+        result=result,
+        notes=(),
+        unread=unread,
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
+def seeded(*rows, **state) -> DetectorState:
+    """A seeded state whose baseline holds ``rows`` as already delivered."""
+    base = {r.row_id: {**fold(None, r, at(0)), "entered_in_ask": False} for r in rows}
+    return DetectorState(baseline=base, seeded=True, **state)
+
+
+def run(state: DetectorState, *observations: Observation):
+    """Feed observations in order, carrying the stored state; return the last detection."""
+    result = None
+    for o in observations:
+        result = detect(o, state, at(0))
+        state = result.state()
+    return result
+
+
+def kinds(result):
+    return [(c["kind"], c["row_id"]) for c in result.changes]
+
+
+# --- the rows of the section 7.2 table ----------------------------------------------------------
+
+
+def test_a_new_row_is_announced_at_once_and_only_the_snapshot_holds_it():
+    state = seeded(row("orca:d1"))
+
+    result = detect(obs(300, row("orca:d1"), row("orca:d2")), state, at(300))
+
+    assert kinds(result) == [("new_row", "orca:d2")]
+    assert "orca:d2" in result.snapshot
+    assert (
+        "orca:d2" not in result.baseline
+    )  # the baseline moves only on an accepted send
+
+
+def test_a_new_row_that_is_a_decision_is_also_a_new_decision():
+    result = detect(
+        obs(300, row("orca:d2", kind="a", cls="waiting")), seeded(), at(300)
+    )
+
+    assert kinds(result) == [("new_row", "orca:d2"), ("new_decision", "orca:d2")]
+
+
+def test_a_row_that_enters_the_decision_set_is_announced_at_once():
+    state = seeded(row("orca:d1"))
+
+    result = detect(obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300))
+
+    assert kinds(result) == [("new_decision", "orca:d1")]
+    assert result.candidates == {}  # the class move rides on the same report
+    assert result.snapshot["orca:d1"]["waiting_kind"] == "a"
+
+
+def test_a_difference_in_a_read_row_creates_a_candidate_and_sends_nothing():
+    state = seeded(row("orca:d1"))
+
+    result = detect(obs(300, row("orca:d1", cls="idle")), state, at(300))
+
+    assert result.quiet
+    cand = result.candidates["diff:orca:d1"]
+    assert cand["kind"] == "class_changed"
+    assert (cand["agree_count"], cand["first_obs_at"], cand["last_obs_id"]) == (
+        1,
+        at(300),
+        at(300),
+    )
+    assert cand["from"] == {"class": "working"} and cand["to"] == {"class": "idle"}
+
+
+def test_the_same_difference_a_distinct_observation_240_seconds_later_is_reported():
+    state = seeded(row("orca:d1"))
+
+    result = run(
+        state,
+        obs(300, row("orca:d1", cls="idle")),
+        obs(300 + HYSTERESIS_S, row("orca:d1", cls="idle")),
+    )
+
+    assert kinds(result) == [("class_changed", "orca:d1")]
+    assert result.changes[0]["from"] == {"class": "working"}
+    assert result.candidates == {}
+    assert result.snapshot["orca:d1"]["class"] == "idle"
+
+
+def test_a_result_only_difference_is_a_result_changed():
+    state = seeded(row("orca:d1"))
+
+    result = run(
+        state,
+        obs(300, row("orca:d1", result="succeeded")),
+        obs(600, row("orca:d1", result="succeeded")),
+    )
+
+    assert kinds(result) == [("result_changed", "orca:d1")]
+
+
+def test_hysteresis_floor_one_second_short_reports_nothing_and_the_floor_itself_reports():
+    state = seeded(row("orca:d1"))
+    first = obs(300, row("orca:d1", cls="idle"))
+
+    short = run(state, first, obs(300 + HYSTERESIS_S - 1, row("orca:d1", cls="idle")))
+    exact = run(state, first, obs(300 + HYSTERESIS_S, row("orca:d1", cls="idle")))
+
+    assert short.quiet and short.candidates["diff:orca:d1"]["agree_count"] == 1
+    assert kinds(exact) == [("class_changed", "orca:d1")]
+
+
+def test_two_ticks_over_one_observed_at_count_once_however_late_they_run():
+    state = seeded(row("orca:d1"))
+    same = obs(300, row("orca:d1", cls="idle"))
+
+    result = None
+    for _ in range(3):
+        result = detect(same, state if result is None else result.state(), at(900))
+
+    assert result.quiet
+    assert result.candidates["diff:orca:d1"]["agree_count"] == 1
+
+
+def test_a_revert_before_confirmation_clears_the_candidate_and_reports_nothing():
+    state = seeded(row("orca:d1"))
+
+    result = run(
+        state,
+        obs(300, row("orca:d1", cls="idle")),
+        obs(600, row("orca:d1")),
+        obs(900, row("orca:d1")),
+    )
+
+    assert result.quiet and result.candidates == {}
+
+
+def test_a_different_new_value_replaces_the_candidate_with_a_count_of_one():
+    state = seeded(row("orca:d1"))
+
+    result = run(
+        state,
+        obs(300, row("orca:d1", cls="idle")),
+        obs(400, row("orca:d1", cls="stalled")),
+    )
+
+    cand = result.candidates["diff:orca:d1"]
+    assert result.quiet
+    assert (cand["to"], cand["first_obs_at"], cand["agree_count"]) == (
+        {"class": "stalled"},
+        at(400),
+        1,
+    )
+
+
+def test_an_unread_row_neither_advances_nor_resets_its_candidate_and_counts_ticks():
+    state = seeded(row("orca:d1"))
+    first = obs(300, row("orca:d1", cls="idle"))
+
+    result = run(
+        state,
+        first,
+        obs(700, row("orca:d1", cls="idle", unread=True)),
+        obs(
+            800, row("orca:d1", unread=True)
+        ),  # even a revert on an unread row is ignored
+    )
+
+    cand = result.candidates["diff:orca:d1"]
+    assert result.quiet and cand["first_obs_at"] == at(300) and cand["agree_count"] == 1
+    assert result.unread_ticks == {"orca:d1": 2}
+
+
+def test_six_unread_observations_mark_the_row_stuck_partial_and_a_read_resets_the_count():
+    state = seeded(row("orca:d1"))
+    unread = [
+        obs(100 * n, row("orca:d1", unread=True)) for n in range(1, STUCK_TICKS + 1)
+    ]
+
+    result = run(state, *unread)
+    assert result.stuck_partial == ("orca:d1",)
+    assert result.unread_ticks == {"orca:d1": STUCK_TICKS}
+
+    reset = detect(obs(900, row("orca:d1")), result.state(), at(900))
+    assert reset.unread_ticks == {} and reset.stuck_partial == ()
+
+
+def test_an_absent_row_with_proof_of_completeness_becomes_a_gone_candidate_then_is_reported():
+    state = seeded(row("orca:d1"), row("orca:d2"))
+
+    first = run(state, obs(300, row("orca:d2")))
+    assert first.quiet and first.candidates["gone:orca:d1"]["agree_count"] == 1
+
+    late = detect(obs(300 + HYSTERESIS_S, row("orca:d2")), first.state(), at(0))
+    assert kinds(late) == [("row_gone", "orca:d1")]
+    assert "orca:d1" not in late.snapshot and late.candidates == {}
+
+
+def test_a_row_that_reappears_clears_its_gone_candidate():
+    state = seeded(row("orca:d1"))
+
+    result = run(state, obs(300), obs(400, row("orca:d1")), obs(700))
+
+    assert result.quiet
+    assert result.candidates["gone:orca:d1"]["first_obs_at"] == at(700)
+
+
+def test_an_absent_row_without_proof_of_completeness_changes_nothing():
+    state = seeded(row("orca:d1"))
+
+    result = run(state, obs(300, complete=False), obs(700, complete=False))
+
+    assert result.quiet and result.candidates == {}
+    assert result.snapshot == state.baseline
+
+
+# --- quiet ticks -----------------------------------------------------------------------------------
+
+
+def test_an_empty_change_list_is_a_quiet_tick_that_leaves_the_baseline_untouched():
+    state = seeded(row("orca:d1"), row("orca:d2", kind="a", cls="waiting"))
+    before = copy.deepcopy(state)
+
+    result = detect(
+        obs(300, row("orca:d1"), row("orca:d2", kind="a", cls="waiting")),
+        state,
+        at(300),
+    )
+
+    assert result.quiet and result.changes == ()
+    assert result.baseline == before.baseline and result.snapshot == before.baseline
+    assert state == before  # the input is never changed
+
+
+def test_changes_are_sorted_by_kind_order_then_row_id():
+    state = seeded(row("orca:b"), row("orca:z"))
+
+    result = detect(
+        obs(
+            300,
+            row("orca:b"),
+            row("orca:new2"),
+            row("orca:new1", kind="a", cls="waiting"),
+        ),
+        state,
+        at(300),
+    )
+    result = run(
+        state,
+        obs(
+            300,
+            row("orca:b"),
+            row("orca:new2"),
+            row("orca:new1", kind="a", cls="waiting"),
+        ),
+    )
+
+    assert kinds(result) == [
+        ("new_row", "orca:new1"),
+        ("new_row", "orca:new2"),
+        ("new_decision", "orca:new1"),
+    ]
+
+
+# --- terminal asks (section 6.4) ------------------------------------------------------------------------
+
+
+def asking(row_id="transcript:s1"):
+    return row(row_id, cls="waiting", kind="a", rule="terminal_ask")
+
+
+def test_running_ask_running_reports_nothing():
+    state = seeded(row("transcript:s1"))
+
+    result = run(
+        state,
+        obs(300, asking()),
+        obs(900, asking()),
+        obs(1200, row("transcript:s1")),
+        obs(1800, row("transcript:s1")),
+    )
+
+    assert result.quiet and result.candidates == {}
+
+
+def test_a_row_first_seen_in_an_ask_is_announced_once_when_it_leaves():
+    state = seeded()
+
+    during = run(state, obs(300, asking()))
+    assert during.quiet and during.baseline["transcript:s1"]["entered_in_ask"] is True
+
+    left = detect(obs(600, row("transcript:s1")), during.state(), at(600))
+    assert kinds(left) == [("new_row", "transcript:s1")]
+    assert left.snapshot["transcript:s1"]["entered_in_ask"] is False
+
+
+def test_a_row_first_seen_in_an_ask_that_vanishes_is_never_gone():
+    state = seeded()
+
+    result = run(state, obs(300, asking()), obs(600), obs(1200))
+
+    assert result.quiet and result.candidates == {}
+    assert "transcript:s1" not in result.baseline
+
+
+def test_an_ask_row_is_not_a_decision_so_it_does_not_enter_the_decision_set():
+    state = seeded(row("transcript:s1"))
+
+    result = detect(obs(300, asking()), state, at(300))
+
+    assert result.quiet
+
+
+# --- the first seed and the recovery bootstrap (DA-9, N3, N4) -----------------------------------------------
+
+
+def decision(i):
+    return row(f"orca:d{i:03d}", kind="a", cls="waiting")
+
+
+def test_the_first_complete_observation_seeds_every_row_and_reports_only_the_decisions():
+    rows = [row("orca:run1"), decision(1), asking("transcript:s9")]
+
+    result = detect(obs(300, *rows), DetectorState(), at(300))
+
+    assert result.seeded is True
+    assert set(result.baseline) == {"orca:run1", "orca:d001", "transcript:s9"}
+    assert result.baseline == result.snapshot
+    [boot] = result.changes
+    assert boot["kind"] == "bootstrap" and boot["full_state"] is False
+    assert [r["row_id"] for r in boot["rows"]] == ["orca:d001"] and boot["more"] == 0
+
+
+def test_a_seed_with_no_outstanding_decision_sends_nothing_but_seeds():
+    result = detect(obs(300, row("orca:run1")), DetectorState(), at(300))
+
+    assert result.seeded and result.quiet and "orca:run1" in result.baseline
+
+
+def test_an_incomplete_first_observation_seeds_nothing_and_sends_nothing():
+    result = detect(obs(300, decision(1), complete=False), DetectorState(), at(300))
+
+    assert not result.seeded and result.quiet and result.baseline == {}
+
+
+def test_a_bootstrap_lists_at_most_20_rows_and_counts_the_rest():
+    rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]
+
+    [boot] = detect(obs(300, *rows), DetectorState(), at(300)).changes
+
+    assert len(boot["rows"]) == BOOTSTRAP_LINES and boot["more"] == 5
+
+
+def test_a_recovery_bootstrap_holds_the_full_state_even_when_nothing_is_waiting():
+    rows = [row("orca:run1"), row("orca:run2")]
+
+    [boot] = detect(obs(300, *rows), DetectorState(), at(300), recovery=True).changes
+
+    assert boot["full_state"] is True and len(boot["rows"]) == 2
+
+
+def test_a_seeded_state_never_bootstraps_again():
+    state = seeded(row("orca:d1"))
+
+    assert (
+        detect(obs(300, row("orca:d1"), decision(1)), state, at(300)).changes[0]["kind"]
+        != "bootstrap"
+    )
+
+
+def test_a_bootstrap_is_emitted_from_a_complete_observation_and_not_from_an_incomplete_one():
+    rows = [decision(1)]
+
+    complete = detect(obs(300, *rows), DetectorState(), at(300))
+    incomplete = detect(obs(300, *rows, complete=False), DetectorState(), at(300))
+
+    assert [c["kind"] for c in complete.changes] == ["bootstrap"]
+    assert incomplete.changes == ()
+
+
+# --- health ---------------------------------------------------------------------------------------------
+
+
+def unusable():
+    return Unusable(INPUT_UNUSABLE, "rows")
+
+
+def test_unusable_observations_report_watch_degraded_once_at_the_health_limit():
+    state = seeded(row("orca:d1"))
+    seen = []
+    for _ in range(HEALTH_LIMIT + 2):
+        result = detect(unusable(), state, at(0))
+        state = result.state()
+        seen.append(kinds(result))
+
+    assert seen[HEALTH_LIMIT - 1] == [("watch_degraded", "")]
+    assert [k for i, k in enumerate(seen) if i != HEALTH_LIMIT - 1] == [[]] * (
+        HEALTH_LIMIT + 1
+    )
+    assert state.degraded and state.consecutive_unreadable == HEALTH_LIMIT + 2
+
+
+def test_a_complete_observation_after_degradation_reports_watch_recovered_and_resets():
+    state = seeded(row("orca:d1"), degraded=True, consecutive_unreadable=5)
+
+    result = detect(obs(300, row("orca:d1")), state, at(300))
+
+    assert kinds(result) == [("watch_recovered", "")]
+    assert result.degraded is False and result.consecutive_unreadable == 0
+
+
+def test_an_incomplete_observation_does_not_recover_a_degraded_watcher():
+    state = seeded(row("orca:d1"), degraded=True)
+
+    result = detect(obs(300, row("orca:d1"), complete=False), state, at(300))
+
+    assert result.quiet and result.degraded is True
+
+
+def test_an_observed_at_that_does_not_parse_is_unusable():
+    bad = Observation(
+        observed_at="not a time", run=RUN, window="6h", rows={}, complete=True
+    )
+
+    result = detect(bad, seeded(), at(0))
+
+    assert result.consecutive_unreadable == 1 and result.quiet
+
+
+def test_the_detector_never_changes_the_state_it_is_given():
+    state = seeded(row("orca:d1"), row("orca:d2"))
+    before = copy.deepcopy(state)
+
+    detect(obs(300, row("orca:d1", cls="idle"), row("orca:new")), state, at(300))
+    detect(obs(300), state, at(300))
+
+    assert state == before
+
+
+def test_the_module_names_only_the_documented_constants():
+    assert (HYSTERESIS_S, STUCK_TICKS, HEALTH_LIMIT, BOOTSTRAP_LINES) == (240, 6, 3, 20)
+    assert changes.KIND_ORDER[0] == "bootstrap"


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
New module changes.py imports observation.py (Task 6, unchanged); nothing else imports it yet; no dependent outside the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
