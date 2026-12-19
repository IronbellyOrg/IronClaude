0ea8fd303428dbacc826fca7811b9ceff48a560d
Review one task for spec compliance.

Task brief: ## Task 23: Mute decision kinds in the change watcher wake output

Depends on: Task 19

Read `src/superclaude/cli/coord_watch/changes.py` (kinds at line 45, `new_decision` at lines 258 to 259 and 298 to 299, the first-seed bootstrap at lines 186 to 191, `BOOTSTRAP_LINES` at line 41), `src/superclaude/cli/coord_watch/pending.py` (kinds at line 50, retained-change logic at lines 248 to 268) and `observation.py` (`Row.decision` at line 81). Make the watcher stop emitting decision-kind changes (including `new_decision` and the decision bootstrap) so `superclaude asks outstanding --if-changed` is the only change-only decision display, while every non-decision kind (`new_row`, `result_changed`, `class_changed` and the rest) is unchanged (requirements section 8.7, FR-027). The exact list of decision kinds beyond `new_decision` is UNVERIFIED: derive it from the code. Extend `tests/coord_watch/test_changes.py` and check `tests/coord_watch/test_pending.py`.

Covers: REQ-989005

Acceptance criteria:
- `uv run pytest tests/coord_watch -q` passes; a seeded watcher fixture with a new decision row emits no decision-kind change in its wake output (check P) and the first-seed bootstrap no longer lists decisions.
- Non-decision changes (a new non-decision row, a changed result, a changed class) are still emitted exactly as before.
- No second change-only mechanism is introduced: the ledger view command is the only one (no new wake, timer or engine module).

AC ids (source order): T23.AC1; T23.AC2; T23.AC3
T23.AC1 = `uv run pytest tests/coord_watch -q` passes; a seeded watcher fixture with a new decision row emits no decision-kind change in its wake output (check P) and the first-seed bootstrap no longer lists decisions.
T23.AC2 = Non-decision changes (a new non-decision row, a changed result, a changed class) are still emitted exactly as before.
T23.AC3 = No second change-only mechanism is introduced: the ledger view command is the only one (no new wake, timer or engine module).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 0ea8fd303428dbacc826fca7811b9ceff48a560d
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/changes.py b/src/superclaude/cli/coord_watch/changes.py
index a839e73fc..cdf8f7584 100644
--- a/src/superclaude/cli/coord_watch/changes.py
+++ b/src/superclaude/cli/coord_watch/changes.py
@@ -11,10 +11,16 @@ bookkeeping only (the seed, a row first seen in a terminal ask, a row that vanis
 announced). ``Detection.snapshot`` is what the baseline becomes once the changes of this detection
 are delivered; the pending-slot code adopts it on an accepted send.
 
-Rules (section 7.2): ``new_row`` and ``new_decision`` at once; a difference in a watched field, a
-disappearance of a row (only with the positive proof that the scan was complete) and a revert need two
-distinct observations at least ``HYSTERESIS_S`` apart; an unread row neither advances nor resets its
-candidate; a first seed keeps every row silently and reports only the outstanding decisions.
+Rules (section 7.2): ``new_row`` at once; a difference in a watched field, a disappearance of a row
+(only with the positive proof that the scan was complete) and a revert need two distinct observations
+at least ``HYSTERESIS_S`` apart; an unread row neither advances nor resets its candidate; a first seed
+keeps every row silently and reports nothing (a recovery seed reports the full state).
+
+Decision kinds are muted (issue 989, requirements section 8.7, FR-027): the watcher emits no
+``new_decision`` and no decision bootstrap (a ``bootstrap`` with ``full_state`` false), so
+``superclaude asks outstanding --if-changed`` is the only change-only decision display. The baseline
+still follows a row that enters the decision set, silently, so later changes of that row are compared
+with its current fields. ``is_decision_change`` names the muted kinds for the pending-slot code.
 """
 
 from __future__ import annotations
@@ -42,7 +48,7 @@ BOOTSTRAP_LINES = 20  # a bootstrap lists at most this many rows, then "and N mo
 KIND_ORDER = (
     "bootstrap",
     "new_row",
-    "new_decision",
+    "new_decision",  # muted, never emitted now; kept so a state file of an earlier run still sorts
     "class_changed",
     "result_changed",
     "row_gone",
@@ -107,6 +113,18 @@ def _change(kind: str, row_id: str, frm: Any, to: Any, **extra: Any) -> dict[str
     return {"kind": kind, "row_id": row_id, "from": frm, "to": to, **extra}
 
 
+def is_decision_change(change: dict[str, Any]) -> bool:
+    """A change of a muted decision kind: ``new_decision`` or the first-seed decision bootstrap.
+
+    A recovery bootstrap (``full_state`` true) lists every row and is not a decision kind. State
+    files of earlier runs may still hold the muted kinds in a pending slot or an obligation list.
+    """
+    kind = change.get("kind")
+    return kind == "new_decision" or (
+        kind == "bootstrap" and change.get("full_state") is False
+    )
+
+
 def _sorted(changes: list[dict[str, Any]]) -> tuple[dict[str, Any], ...]:
     return tuple(
         sorted(changes, key=lambda c: (KIND_ORDER.index(c["kind"]), c["row_id"]))
@@ -158,7 +176,7 @@ def _seed(
     """The first seed (or a recovery): every row goes into the baseline now, silently.
 
     Only a complete observation seeds; an incomplete one leaves the state missing. The seed reports
-    the outstanding decisions once as a capped ``bootstrap`` (nothing when there are none); a recovery
+    nothing (the outstanding decisions are shown by ``asks outstanding``, not by a wake); a recovery
     reports the full state.
     """
     if not obs.complete:
@@ -183,12 +201,9 @@ def _seed(
         }
         for r in rows
     }
-    decisions = [r for r in rows if r.decision]
     changes: list[dict[str, Any]] = []
     if recovery:
         changes.append(_bootstrap(rows, True))
-    elif decisions:
-        changes.append(_bootstrap(decisions, False))
     return Detection(
         changes=_sorted(changes),
         baseline=baseline,
@@ -255,8 +270,6 @@ def detect(
 
     def announce(row: Row) -> None:
         changes.append(_change("new_row", row.row_id, None, row.fields()))
-        if row.decision:
-            changes.append(_change("new_decision", row.row_id, None, row.fields()))
 
     for row_id in sorted(obs.rows):
         row = obs.rows[row_id]
@@ -296,8 +309,9 @@ def detect(
             candidates.pop(diff_key, None)
             continue
         if row.decision and not _was_decision(prev):
-            changes.append(_change("new_decision", row_id, None, row.fields()))
-            snapshot[row_id] = fold(prev, row, now)
+            # a row entering the decision set: nothing is sent (the kind is muted), but the baseline
+            # follows it now, so a later change of the row is compared with its current fields
+            baseline[row_id] = snapshot[row_id] = fold(prev, row, now)
             candidates.pop(diff_key, None)
             continue
         if row.unread:  # neither advances nor resets a candidate
diff --git a/src/superclaude/cli/coord_watch/pending.py b/src/superclaude/cli/coord_watch/pending.py
index 40f4dd34b..f21d71dfe 100644
--- a/src/superclaude/cli/coord_watch/pending.py
+++ b/src/superclaude/cli/coord_watch/pending.py
@@ -29,7 +29,7 @@ from pathlib import Path
 from typing import Any
 
 from . import state as watch_state
-from .changes import BOOTSTRAP_LINES, Detection, detect
+from .changes import BOOTSTRAP_LINES, Detection, detect, is_decision_change
 from .observation import Observation, Unusable
 from .state import WatchState
 
@@ -43,11 +43,11 @@ SEND_REFUSED = "send_refused"
 SEND_UNCERTAIN = "send_uncertain"
 OBLIGATION_BOUND = 50
 # class_changed is not kept as an obligation: a class change that is still true is found again after
-# the hysteresis floor, and one that reverted is dropped (section 8.3).
+# the hysteresis floor, and one that reverted is dropped (section 8.3). The decision kinds are muted
+# (issue 989), so ``new_decision`` is no obligation any more.
 OBLIGATION_KINDS = (
     "bootstrap",
     "new_row",
-    "new_decision",
     "result_changed",
     "row_gone",
     "watch_degraded",
@@ -245,10 +245,10 @@ def _combined_snapshot(
     change would be announced again after the next confirmation. A row that comes back later is
     announced as a new row.
 
-    One rule covers every kind: a row with a fresh change (new_row, new_decision, result_changed or
-    class_changed) was folded by the detector in this very scan, so its record in ``new`` holds the
-    current fields and nothing older from a kept change may overwrite them; only the announcement
-    bookkeeping of a kept new_row or new_decision is carried over.
+    One rule covers every kind: a row with a fresh change (new_row, result_changed or class_changed)
+    was folded by the detector in this very scan, so its record in ``new`` holds the current fields
+    and nothing older from a kept change may overwrite them; only the announcement bookkeeping of a
+    kept new_row is carried over.
     """
     snapshot = {**{k: v for k, v in old.items() if k not in new}, **new}
     fresh_keys = {(c["kind"], c["row_id"]) for c in fresh}
@@ -257,15 +257,15 @@ def _combined_snapshot(
     fresh_rows = {
         c["row_id"]
         for c in fresh
-        if c["kind"] in ("new_row", "new_decision", "result_changed", "class_changed")
+        if c["kind"] in ("new_row", "result_changed", "class_changed")
     }
     for change in merged:
-        # A kept new_row or new_decision: the event's own record of the row holds what announcing it
-        # set (for example that a row seen in a terminal ask is announced, or that it became a
-        # decision); the detector's record is the undelivered baseline, which does not.
+        # A kept new_row: the event's own record of the row holds what announcing it set (for example
+        # that a row seen in a terminal ask is announced); the detector's record is the undelivered
+        # baseline, which does not.
         row_id = change["row_id"]
         if (
-            change["kind"] in ("new_row", "new_decision")
+            change["kind"] == "new_row"
             and (change["kind"], row_id) not in fresh_keys
             and row_id in old
         ):
@@ -292,6 +292,40 @@ def _combined_snapshot(
     return snapshot
 
 
+def _without_muted(s: WatchState) -> WatchState:
+    """Drop the decision kinds that a state file of an earlier run still holds (issue 989, FR-027).
+
+    The watcher no longer emits ``new_decision`` or a decision bootstrap. A slot or an obligation
+    list written before that may still carry them; they are dropped silently so an upgrade never
+    re-sends one. A slot that held only muted changes is dropped; a mixed slot is replaced by an event
+    of the rest that names the old one in ``supersedes`` (the old event may have reached the Run, so
+    ``duplicate_possible`` is kept). The snapshot of the slot is kept as it is.
+    """
+    slot = s.pending
+    if slot is not None and any(is_decision_change(c) for c in slot["changes"]):
+        kept = [c for c in slot["changes"] if not is_decision_change(c)]
+        if kept:
+            payload = slot["payload"]
+            slot = {
+                **build_event(
+                    s,
+                    kept,
+                    slot["snapshot"],
+                    observed_at=payload["snapshot_observed_at"],
+                    complete=payload["coverage"]["complete"],
+                    now=slot["first_tried_at"],
+                    supersedes=slot["event_id"],
+                    duplicate_possible=slot["duplicate_possible"],
+                    recovery=slot.get("recovery", False),
+                ),
+                "attempts": slot["attempts"],
+            }
+        else:
+            slot = None
+    obligations = [c for c in s.obligations if not is_decision_change(c)]
+    return replace(s, pending=slot, obligations=obligations)
+
+
 def deliver(
     s: WatchState,
     d: Detection,
@@ -309,7 +343,7 @@ def deliver(
     ``exists`` is False when ``s`` is not on disk yet, so even a quiet seed is written.
     """
     before = s
-    s = s.with_detector(d.state())
+    s = _without_muted(s.with_detector(d.state()))
     slot = s.pending
     if slot is not None:
         result = send(*_wire(slot))  # the same payload first
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
index 752ecf032..8326ec3d5 100644
--- a/tests/coord_watch/test_changes.py
+++ b/tests/coord_watch/test_changes.py
@@ -17,6 +17,7 @@ from superclaude.cli.coord_watch.changes import (
     STUCK_TICKS,
     DetectorState,
     detect,
+    is_decision_change,
 )
 from superclaude.cli.coord_watch.observation import (
     INPUT_UNUSABLE,
@@ -92,22 +93,68 @@ def test_a_new_row_is_announced_at_once_and_only_the_snapshot_holds_it():
     )  # the baseline moves only on an accepted send
 
 
-def test_a_new_row_that_is_a_decision_is_also_a_new_decision():
-    result = detect(
-        obs(300, row("orca:d2", kind="a", cls="waiting")), seeded(), at(300)
+def no_decision_change(result) -> bool:
+    return not any(
+        is_decision_change(c) or c["kind"] == "new_decision" for c in result.changes
     )
 
-    assert kinds(result) == [("new_row", "orca:d2"), ("new_decision", "orca:d2")]
 
+def test_a_new_row_that_is_a_decision_is_only_a_new_row_check_p():
+    """Check P (FR-027): a seeded watcher emits no decision-kind change for a new decision row."""
+    result = detect(
+        obs(300, row("orca:d2", kind="a", cls="waiting")), seeded(), at(300)
+    )
 
-def test_a_row_that_enters_the_decision_set_is_announced_at_once():
+    assert kinds(result) == [("new_row", "orca:d2")]
+    assert no_decision_change(result)
+    # the non-decision change is byte for byte what it was before the muting
+    assert result.changes[0] == {
+        "kind": "new_row",
+        "row_id": "orca:d2",
+        "from": None,
+        "to": {
+            "class": "waiting",
+            "waiting_kind": "a",
+            "rule": "running",
+            "policy": None,
+            "person_started": False,
+            "result": None,
+        },
+    }
+    assert result.snapshot["orca:d2"]["waiting_kind"] == "a"
+
+
+def test_a_row_that_enters_the_decision_set_emits_nothing_and_the_baseline_follows_it():
     state = seeded(row("orca:d1"))
 
     result = detect(obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300))
 
-    assert kinds(result) == [("new_decision", "orca:d1")]
-    assert result.candidates == {}  # the class move rides on the same report
+    assert result.quiet and no_decision_change(result)
+    assert result.candidates == {}  # the class move is swallowed, as it was before
     assert result.snapshot["orca:d1"]["waiting_kind"] == "a"
+    # silent bookkeeping: the stored baseline follows the row, so nothing is compared with stale fields
+    assert result.baseline["orca:d1"]["waiting_kind"] == "a"
+    assert result.baseline["orca:d1"]["class"] == "waiting"
+
+
+def test_a_row_that_entered_the_decision_set_still_reports_its_later_changes():
+    """The muted kind must not hide the non-decision kinds of the same row afterwards."""
+    state = seeded(row("orca:d1"))
+    entered = detect(
+        obs(300, row("orca:d1", kind="a", cls="waiting")), state, at(300)
+    ).state()
+
+    later = run(
+        entered,
+        obs(600, row("orca:d1", kind="a", cls="waiting", result="failed")),
+        obs(
+            600 + HYSTERESIS_S, row("orca:d1", kind="a", cls="waiting", result="failed")
+        ),
+    )
+
+    assert kinds(later) == [("result_changed", "orca:d1")]
+    assert later.changes[0]["from"] == {"result": None}
+    assert later.changes[0]["to"] == {"result": "failed"}
 
 
 def test_a_difference_in_a_read_row_creates_a_candidate_and_sends_nothing():
@@ -312,7 +359,6 @@ def test_changes_are_sorted_by_kind_order_then_row_id():
     assert kinds(result) == [
         ("new_row", "orca:new1"),
         ("new_row", "orca:new2"),
-        ("new_decision", "orca:new1"),
     ]
 
 
@@ -370,14 +416,27 @@ def test_a_row_seeded_while_in_an_ask_leaves_it_without_a_class_change():
     ]  # a real change still goes through
 
 
-def test_a_row_seeded_in_an_ask_that_leaves_into_a_decision_is_a_new_decision():
+def test_a_row_seeded_in_an_ask_that_leaves_into_a_decision_emits_no_decision_kind():
     first = detect(obs(300, asking()), DetectorState(), at(300))
 
     left = detect(
         obs(600, row("transcript:s1", kind="a", cls="waiting")), first.state(), at(600)
     )
 
-    assert kinds(left) == [("new_decision", "transcript:s1")]
+    assert left.quiet and no_decision_change(left)
+    assert left.baseline["transcript:s1"]["waiting_kind"] == "a"
+    assert not left.baseline["transcript:s1"].get("seeded_in_ask")
+
+
+def test_a_row_first_seen_in_an_ask_that_leaves_into_a_decision_is_only_a_new_row():
+    during = run(seeded(), obs(300, asking()))
+
+    left = detect(
+        obs(600, row("transcript:s1", kind="a", cls="waiting")), during.state(), at(600)
+    )
+
+    assert kinds(left) == [("new_row", "transcript:s1")]
+    assert no_decision_change(left)
 
 
 def test_a_row_first_seen_in_an_ask_that_vanishes_is_never_gone():
@@ -404,7 +463,7 @@ def decision(i):
     return row(f"orca:d{i:03d}", kind="a", cls="waiting")
 
 
-def test_the_first_complete_observation_seeds_every_row_and_reports_only_the_decisions():
+def test_the_first_complete_observation_seeds_every_row_and_lists_no_decision():
     rows = [row("orca:run1"), decision(1), asking("transcript:s9")]
 
     result = detect(obs(300, *rows), DetectorState(), at(300))
@@ -412,9 +471,7 @@ def test_the_first_complete_observation_seeds_every_row_and_reports_only_the_dec
     assert result.seeded is True
     assert set(result.baseline) == {"orca:run1", "orca:d001", "transcript:s9"}
     assert result.baseline == result.snapshot
-    [boot] = result.changes
-    assert boot["kind"] == "bootstrap" and boot["full_state"] is False
-    assert [r["row_id"] for r in boot["rows"]] == ["orca:d001"] and boot["more"] == 0
+    assert result.changes == () and result.quiet  # the decision bootstrap is muted
 
 
 def test_a_seed_with_no_outstanding_decision_sends_nothing_but_seeds():
@@ -429,12 +486,21 @@ def test_an_incomplete_first_observation_seeds_nothing_and_sends_nothing():
     assert not result.seeded and result.quiet and result.baseline == {}
 
 
-def test_a_bootstrap_lists_at_most_20_rows_and_counts_the_rest():
+def test_a_first_seed_of_many_decisions_lists_none_of_them():
+    rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]
+
+    result = detect(obs(300, *rows), DetectorState(), at(300))
+
+    assert result.changes == () and len(result.baseline) == BOOTSTRAP_LINES + 5
+
+
+def test_a_recovery_bootstrap_lists_at_most_20_rows_and_counts_the_rest():
     rows = [decision(i) for i in range(BOOTSTRAP_LINES + 5)]
 
-    [boot] = detect(obs(300, *rows), DetectorState(), at(300)).changes
+    [boot] = detect(obs(300, *rows), DetectorState(), at(300), recovery=True).changes
 
     assert len(boot["rows"]) == BOOTSTRAP_LINES and boot["more"] == 5
+    assert boot["full_state"] is True
 
 
 def test_a_recovery_bootstrap_holds_the_full_state_even_when_nothing_is_waiting():
@@ -454,16 +520,74 @@ def test_a_seeded_state_never_bootstraps_again():
     )
 
 
-def test_a_bootstrap_is_emitted_from_a_complete_observation_and_not_from_an_incomplete_one():
+def test_a_recovery_bootstrap_is_not_a_decision_kind_and_is_still_emitted():
     rows = [decision(1)]
 
-    complete = detect(obs(300, *rows), DetectorState(), at(300))
-    incomplete = detect(obs(300, *rows, complete=False), DetectorState(), at(300))
+    complete = detect(obs(300, *rows), DetectorState(), at(300), recovery=True)
+    incomplete = detect(
+        obs(300, *rows, complete=False), DetectorState(), at(300), recovery=True
+    )
 
     assert [c["kind"] for c in complete.changes] == ["bootstrap"]
+    assert not is_decision_change(complete.changes[0])
     assert incomplete.changes == ()
 
 
+def test_is_decision_change_names_exactly_the_muted_kinds():
+    assert is_decision_change({"kind": "new_decision", "row_id": "orca:d1"})
+    assert is_decision_change({"kind": "bootstrap", "full_state": False, "rows": []})
+    for kind in (
+        "new_row",
+        "result_changed",
+        "class_changed",
+        "row_gone",
+        "watch_degraded",
+        "watch_recovered",
+    ):
+        assert not is_decision_change({"kind": kind, "row_id": "orca:d1"})
+    assert not is_decision_change({"kind": "bootstrap", "full_state": True})
+
+
+def test_non_decision_changes_are_emitted_as_before_beside_a_decision_row():
+    """A decision row in the scan changes nothing about the other kinds (exact expected changes)."""
+    state = seeded(
+        row("orca:a"), row("orca:b"), decision(1), row("orca:n"), decision(2)
+    )
+    changed = [
+        row("orca:a", cls="idle"),
+        row("orca:b", result="failed"),
+        decision(1),
+        row("orca:n"),
+        decision(2),
+    ]
+
+    result = run(state, obs(300, *changed), obs(300 + HYSTERESIS_S, *changed))
+
+    assert kinds(result) == [
+        ("class_changed", "orca:a"),
+        ("result_changed", "orca:b"),
+    ]
+    assert result.changes[0] == {
+        "kind": "class_changed",
+        "row_id": "orca:a",
+        "from": {"class": "working"},
+        "to": {"class": "idle"},
+    }
+    assert result.changes[1] == {
+        "kind": "result_changed",
+        "row_id": "orca:b",
+        "from": {"result": None},
+        "to": {"result": "failed"},
+    }
+    first = detect(
+        obs(300, row("orca:a"), row("orca:b"), decision(1), row("orca:n"), decision(2)),
+        seeded(row("orca:a"), row("orca:b"), decision(1)),
+        at(300),
+    )
+    assert kinds(first) == [("new_row", "orca:d002"), ("new_row", "orca:n")]
+    assert no_decision_change(first)
+
+
 # --- health ---------------------------------------------------------------------------------------------
 
 
diff --git a/tests/coord_watch/test_pending.py b/tests/coord_watch/test_pending.py
index 22b206c08..c7a736d27 100644
--- a/tests/coord_watch/test_pending.py
+++ b/tests/coord_watch/test_pending.py
@@ -140,12 +140,13 @@ def test_a_first_complete_tick_without_decisions_seeds_and_sends_nothing(folder,
     assert s.pending is None and s.seq == 0
 
 
-def test_a_first_tick_with_an_outstanding_decision_sends_one_bootstrap_of_it_only(
+def test_a_first_tick_with_an_outstanding_decision_seeds_and_sends_nothing(
     folder, root
 ):
+    """Issue 989 (FR-027): the first-seed decision bootstrap is muted; `asks outstanding` shows it."""
     send = Sender()
 
-    tick(
+    result = tick(
         folder,
         root,
         obs(0, row("orca:d1"), row("orca:d2", kind="a", cls="waiting")),
@@ -153,13 +154,10 @@ def test_a_first_tick_with_an_outstanding_decision_sends_one_bootstrap_of_it_onl
         now=at(0),
     )
 
-    assert len(send.calls) == 1
-    changes = send.calls[0][2]["changes"]
-    assert [c["kind"] for c in changes] == ["bootstrap"]
-    assert [r["row_id"] for r in changes[0]["rows"]] == ["orca:d2"]
+    assert send.calls == [] and result.outcome is None
     s = stored(folder)
     assert (
-        s.pending is None and s.seq == 1 and set(s.baseline) == {"orca:d1", "orca:d2"}
+        s.pending is None and s.seq == 0 and set(s.baseline) == {"orca:d1", "orca:d2"}
     )
 
 
@@ -588,33 +586,30 @@ def test_a_result_change_kept_in_a_combined_event_keeps_its_new_result_in_the_ba
     assert quiet.calls == []
 
 
-def test_a_kept_new_decision_does_not_overwrite_the_fields_a_fresh_class_change_confirmed(
+def test_a_row_entering_the_decision_set_sends_nothing_and_its_class_change_is_still_sent_once(
     folder, root
 ):
-    """Review of PR 1358 (Codex, round 5b): the announcement is kept, the newer fields are too."""
+    """Issue 989 (FR-027): the new_decision of the old PR 1358 test is muted; the class change is not."""
     seed(folder, root, row("orca:base"), row("orca:r"))
-    send = Sender(REFUSED, REFUSED, REFUSED, ACCEPTED)
+    send = Sender(REFUSED, ACCEPTED)
     base = row("orca:base")
     waiting = row("orca:r", cls="waiting", kind="a")
     idle = row("orca:r", cls="idle")
 
-    tick(
-        folder, root, obs(300, base, waiting), send=send, now=at(300)
-    )  # new_decision, refused
-    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["new_decision"]
+    entered = tick(folder, root, obs(300, base, waiting), send=send, now=at(300))
+    assert send.calls == [] and entered.outcome is None  # no new_decision wake
+    assert stored(folder).baseline["orca:r"]["waiting_kind"] == "a"
     tick(
         folder, root, obs(600, base, idle), send=send, now=at(600)
     )  # a class candidate
     tick(
         folder, root, obs(840, base, idle), send=send, now=at(840)
-    )  # confirmed: event replaced
-    combined = stored(folder).pending
-    assert sorted(c["kind"] for c in combined["changes"]) == [
-        "class_changed",
-        "new_decision",
-    ]
-    record = combined["snapshot"]["orca:r"]
-    assert (record["class"], record["waiting_kind"]) == ("idle", None)
+    )  # confirmed, refused
+    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["class_changed"]
+    assert send.calls[0][2]["changes"][0]["from"] == {
+        "class": "waiting",
+        "waiting_kind": "a",
+    }
 
     tick(folder, root, obs(1140, base, idle), send=send, now=at(1140))  # accepted
 
@@ -626,10 +621,10 @@ def test_a_kept_new_decision_does_not_overwrite_the_fields_a_fresh_class_change_
     assert quiet.calls == []  # the class change is not announced a second time
 
 
-def test_a_fresh_new_decision_with_a_newer_result_wins_over_the_kept_result_change(
+def test_a_row_entering_the_decision_set_after_a_kept_result_change_is_never_announced(
     folder, root
 ):
-    """Review of PR 1358 (Codex, round 6): the rule is the same for every kind of fresh change."""
+    """Issue 989 (FR-027): the new_decision of the old PR 1358 test is muted; the kept result change is not."""
     seed(folder, root, row("orca:base"), row("orca:r"))
     send = Sender(REFUSED, REFUSED, ACCEPTED)
     base = row("orca:base")
@@ -642,18 +637,19 @@ def test_a_fresh_new_decision_with_a_newer_result_wins_over_the_kept_result_chan
     )  # result done, refused
     tick(
         folder, root, obs(600, base, waiting_failed), send=send, now=at(600)
-    )  # new_decision
-    combined = stored(folder).pending
-    assert sorted(c["kind"] for c in combined["changes"]) == [
-        "new_decision",
-        "result_changed",
-    ]
-    record = combined["snapshot"]["orca:r"]
-    assert (record["result"], record["class"]) == ("failed", "waiting")
+    )  # enters the decision set: muted, the kept event is resent and refused
+    kept = stored(folder).pending
+    assert [c["kind"] for c in kept["changes"]] == ["result_changed"]
+    assert all(
+        c["kind"] != "new_decision" for call in send.calls for c in call[2]["changes"]
+    )
 
     tick(
         folder, root, obs(900, base, waiting_failed), send=send, now=at(900)
     )  # accepted
+    tick(
+        folder, root, obs(1200, base, waiting_failed), send=send, now=at(1200)
+    )  # the row is adopted silently
 
     after = stored(folder).baseline["orca:r"]
     assert (after["result"], after["class"], after["waiting_kind"]) == (
@@ -1145,6 +1141,7 @@ def test_a_candidate_for_a_row_the_new_baseline_lacks_is_dropped_on_accept():
 
 
 def test_a_bootstrap_body_counts_the_rows_it_could_not_list(folder, root):
+    (folder / "watch.json.invalid-20261214T100000Z").write_text("broken")
     rows = [row(f"orca:d{i:02d}", kind="a", cls="waiting") for i in range(25)]
     send = Sender()
 
@@ -1154,6 +1151,72 @@ def test_a_bootstrap_body_counts_the_rows_it_could_not_list(folder, root):
     assert len(lines) == 1 + BOOTSTRAP_LINES + 1 and lines[-1] == "and 5 more"
 
 
+def test_a_first_tick_of_25_decisions_sends_no_bootstrap(folder, root):
+    rows = [row(f"orca:d{i:02d}", kind="a", cls="waiting") for i in range(25)]
+    send = Sender()
+
+    tick(folder, root, obs(0, *rows), send=send, now=at(0))
+
+    assert send.calls == [] and len(stored(folder).baseline) == 25
+
+
+# --- state files of an earlier run that still hold the muted decision kinds (issue 989, FR-027) -----------
+
+
+def _muted_changes():
+    fields = row("orca:d1", kind="a", cls="waiting").fields()
+    return (
+        {"kind": "new_decision", "row_id": "orca:d1", "from": None, "to": fields},
+        {
+            "kind": "bootstrap",
+            "row_id": "",
+            "from": None,
+            "to": None,
+            "full_state": False,
+            "rows": [{"row_id": "orca:d1", "class": "waiting", "waiting_kind": "a"}],
+            "more": 0,
+        },
+    )
+
+
+def _plant(folder, s, changes, obligations):
+    """Write a state file the way an earlier run left it: a pending slot and obligations."""
+    slot = pending.build_event(
+        s, list(changes), s.baseline, observed_at=at(0), complete=True, now=at(0)
+    )
+    state.save(folder, replace(s, pending=slot, obligations=list(obligations)))
+    return slot
+
+
+def test_a_retained_decision_change_of_an_earlier_run_is_dropped_silently(folder, root):
+    s = seed(folder, root, row("orca:d1"))
+    _plant(folder, s, _muted_changes(), _muted_changes())
+    send = Sender()
+
+    result = tick(folder, root, obs(300, row("orca:d1")), send=send, now=at(300))
+
+    assert send.calls == [] and result.outcome is None  # not re-sent, no crash
+    after = stored(folder)
+    assert after.pending is None and after.obligations == []
+
+
+def test_a_slot_that_mixes_a_decision_kind_with_others_is_resent_without_it(
+    folder, root
+):
+    s = seed(folder, root, row("orca:d1"))
+    new_row = {"kind": "new_row", "row_id": "orca:d1", "from": None, "to": {}}
+    old = _plant(folder, s, [new_row, *_muted_changes()], _muted_changes())
+    send = Sender()
+
+    tick(folder, root, obs(300, row("orca:d1")), send=send, now=at(300))
+
+    [(_, _, payload)] = send.calls
+    assert [c["kind"] for c in payload["changes"]] == ["new_row"]
+    assert payload["supersedes"] == old["event_id"]
+    after = stored(folder)
+    assert after.pending is None and after.obligations == [] and after.seq == 1
+
+
 def test_a_damaged_pending_slot_ends_as_state_invalid_and_is_not_touched(folder, root):
     seed(folder, root, row("orca:d1"))
     tick(
diff --git a/tests/engine/test_quiet_tick.py b/tests/engine/test_quiet_tick.py
index a34f03f88..322d19fc7 100644
--- a/tests/engine/test_quiet_tick.py
+++ b/tests/engine/test_quiet_tick.py
@@ -289,30 +289,31 @@ def test_a_class_change_is_confirmed_across_quiet_ticks_and_sends_one_wake_after
     ).exists()  # the stand-in published no pair, and none was needed
 
 
-def test_a_first_scan_with_an_outstanding_decision_sends_one_capped_bootstrap_of_it(
+def test_a_first_scan_with_an_outstanding_decision_sends_no_bootstrap(lab):
+    """Issue 989 (FR-027): the decision bootstrap is muted; `asks outstanding` shows the decision."""
+    lab.tick(ASKING, t=0, mode="refuse")
+    lab.tick(ASKING, t=300)
+
+    assert lab.sent() == [] and lab.calls() == []
+
+
+def test_a_seeded_decision_stays_silent_and_a_later_non_decision_row_is_still_announced(
     lab,
 ):
+    later = [*ASKING, ["orca:d3", "working", None]]
     lab.tick(ASKING, t=0)
     lab.tick(ASKING, t=300)
+    assert lab.sent() == []  # the seed rows were in the baseline from the start
+
+    lab.tick(later, t=600)
 
     [event] = lab.sent()
-    [change] = event["payload"]["changes"]
-    assert change["kind"] == "bootstrap" and change["full_state"] is False
-    assert [r["row_id"] for r in change["rows"]] == ["orca:d2"]  # the decision only
+    assert [(c["kind"], c["row_id"]) for c in event["payload"]["changes"]] == [
+        ("new_row", "orca:d3")
+    ]
     assert event["body"].splitlines()[0] == f"{HEADER}{event['payload']['event_id']}"
 
 
-def test_a_refused_first_bootstrap_is_resent_as_the_same_bootstrap_not_as_new_rows(lab):
-    lab.tick(ASKING, t=0, mode="refuse")
-    lab.tick(ASKING, t=300, mode="accept")
-    lab.tick(ASKING, t=600, mode="accept")
-
-    first, second = lab.sent()
-    assert first["payload"]["event_id"] == second["payload"]["event_id"]
-    assert [c["kind"] for c in second["payload"]["changes"]] == ["bootstrap"]
-    assert len(lab.sent()) == 2  # the seed rows were in the baseline from the start
-
-
 def test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy(
     lab,
 ):


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/coord_watch/changes.py: announce (new_decision no longer emitted, ~258-259 and ~298-299 of the start version), the first-seed bootstrap (~186-191: the decision bootstrap with full_state false is gone, the recovery bootstrap with full_state true is kept), KIND_ORDER (still lists new_decision, never emitted now, left with a comment). src/superclaude/cli/coord_watch/pending.py: new _without_muted (~295, called ~346) drops decision-kind changes from a stored pending slot and from obligations (a slot holding only decision changes is dropped; a mixed slot is re-sent without them and names the old event in supersedes). Row.decision in observation.py is unchanged and is read only by changes.py. Nothing outside coord_watch/ reads the decision kinds (the engine registry MODULES is unchanged).
- Tests changed: tests/coord_watch/test_changes.py, tests/coord_watch/test_pending.py, and tests/engine/test_quiet_tick.py (not on the task's list: two engine tests pinned the first-seed decision bootstrap through the real engine tick and were rewritten; judge whether the rewrite is within the task: the acceptance says the first-seed bootstrap no longer lists decisions).
- Requirements contract: merged-requirements.md section 8.7 and FR-027; the plan text of Task 23 is the acceptance contract. The plan says the exact list of decision kinds is UNVERIFIED and must be derived from the code: the implementer derived three sites: new_decision in announce (new row or a row leaving a terminal ask), new_decision when a row enters the decision set, and the first-seed bootstrap with full_state false. Check that no other decision-subject kind or bootstrap line remains (Grep decision in changes.py, pending.py, observation.py and the module that formats wake output).
- THE POINT TO JUDGE HARDEST (acceptance 2: "Non-decision changes ... are still emitted exactly as before"): the implementer reports one behaviour change: when a row enters the decision set, the stored baseline now adopts it silently (changes.py ~314), because without that the old `continue` branch would have hidden every later class_changed and result_changed of that row. Compare with the start version (`git diff` of the patch below): did the old code, for a row entering the decision set, emit new_decision AND skip class/result for that row on that tick only, or hide them for later ticks too? Decide whether the new behaviour keeps every non-decision kind exactly as it was on every tick, or changes what is emitted for a non-decision kind. Tests: tests/coord_watch/test_changes.py around :140 and :551, tests/coord_watch/test_pending.py :589 and :624, tests/engine/test_quiet_tick.py :300.
- Not changed by the implementer on purpose (belongs to Task 25, the held patch): src/superclaude/core/WORKER-CONTRACT.md and tests/skills/test_worker_contract.py:2222 still say the watcher wakes when "a decision first became outstanding". Do not report that as a defect of this task.
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t23-test.log (tests/coord_watch 231 passed; changes plus pending tests 94 passed; tests/asks plus tests/engine 1405 passed; ruff check and format pass). The implementer's mutation check restored the old changes.py with only the new helper added: 13 new or changed tests failed, including check P. Do not run make targets.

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
