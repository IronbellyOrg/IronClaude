dcd29c10bf37ffba8c0e6fb463ad0b1adf601154
Review one task for spec compliance.

Task brief: ## Task 5: Prefer the live record over a marked snapshot record in _accept in src/superclaude/cli/coord_watch/pending.py

Depends on: Task 4

Write the tests first in tests/coord_watch/test_changes.py next to the test near line 1163 and run them on the unfixed code, saving the failing output to ./artifacts/t5-red.log. A helper holds orca:h unknown at t=0 after seeding orca:a at t=-10, then refuses a wake for a finished row orca:n at t=100 with Send(pending.REFUSED), promotes orca:h to working with the resend accepted at t=700, and makes orca:h unknown again at t=800. One test asserts the stored record of orca:h has no held_at and the class working; the other asserts only two sends and no new_row for orca:h. Add a guard test that a row announced in the meantime keeps the snapshot's record.

Then in src/superclaude/cli/coord_watch/pending.py add a helper _marked(record) above _accept (line 249) that is true when any key of CARRY_KEYS is present. In the carry branch of _accept, for every key present in both the slot snapshot and the live baseline whose snapshot record is marked, take the live record; keep the existing clause for keys missing from the snapshot and extend the docstring.

Acceptance criteria:
- _marked and the new clause exist in src/superclaude/cli/coord_watch/pending.py and only the carry branch of _accept changes; the plain call at line 532 behaves as before.
- The two experiment tests failed on the unfixed code (./artifacts/t5-red.log) and pass after the change (./artifacts/t5-green.log) (R2:F6); the guard test passes; test_the_carry_over_takes_only_hold_and_join_records (near line 1228 of tests/coord_watch/test_changes.py) and the pending test near line 1143 of tests/coord_watch/test_pending.py stay green.
- The whole acceptance set passes and its output is saved to ./artifacts/t5-final.log: uv run pytest tests/cli/reflect tests/skills/test_issue_protocol.py tests/sweep tests/coord_watch -q, then uv run pytest tests/core/test_default_branch_agreement.py tests/engine/test_callsite_inventory.py tests/engine/test_callsite_static.py tests/core/test_approved_plan_rule_copies.py -q, then make lint and make verify-sync. The Makefile names no type checker, so make lint is the static check and no type error may be added (R2:F4).

AC ids: the bullets under "Acceptance criteria:" in order are T5.AC1, T5.AC2, T5.AC3.
Global constraints: - Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.
Start sha: dcd29c10bf37ffba8c0e6fb463ad0b1adf601154
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/pending.py b/src/superclaude/cli/coord_watch/pending.py
index ce6413f63..f974ed8d9 100644
--- a/src/superclaude/cli/coord_watch/pending.py
+++ b/src/superclaude/cli/coord_watch/pending.py
@@ -246,6 +246,11 @@ def build_event(
     }
 
 
+def _marked(record: dict[str, Any]) -> bool:
+    """True when a baseline record carries a grace hold or a late join (a ``CARRY_KEYS`` key)."""
+    return any(key in record for key in CARRY_KEYS)
+
+
 def _accept(s: WatchState, slot: dict[str, Any], *, carry: bool = False) -> WatchState:
     """State (b): the baseline of the event's snapshot, ``seq`` plus one, the obligations cleared.
 
@@ -255,18 +260,24 @@ def _accept(s: WatchState, slot: dict[str, Any], *, carry: bool = False) -> Watc
     tick wrote (issue 1347, stage 2, F2). Only a record of the live baseline (``s.baseline``) that carries
     ``held_at`` or ``joined_at`` and is missing from the slot's snapshot is kept: never every missing
     key, and never a row that a gone kind of the slot removed (it must not come back).
+
+    A row the snapshot holds with a hold or join marker, and the live baseline also holds, takes the
+    live record: a later tick may have cleared the marker (a held row that promoted silently), and the
+    older snapshot must not bring the hold back (issue 1618, G1). A snapshot record without a marker
+    is never replaced.
     """
     baseline = slot["snapshot"]
     if carry:
         removed = {c["row_id"] for c in slot["changes"] if c["kind"] in GONE_KINDS}
         baseline = {
-            **baseline,
+            **{
+                k: s.baseline[k] if k in s.baseline and _marked(v) else v
+                for k, v in baseline.items()
+            },
             **{
                 k: v
                 for k, v in s.baseline.items()
-                if k not in baseline
-                and k not in removed
-                and any(key in v for key in CARRY_KEYS)
+                if k not in baseline and k not in removed and _marked(v)
             },
         }
     return replace(
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
index f2268589e..4687fd624 100644
--- a/tests/coord_watch/test_changes.py
+++ b/tests/coord_watch/test_changes.py
@@ -1225,6 +1225,58 @@ def test_accepted_resend_does_not_resurrect_a_delivered_row_gone(folder, root):
     assert "orca:a" in after.baseline
 
 
+def _resend_after_the_hold_was_cleared(folder, root, last_scan=None):
+    """G1 (issue 1618): a row is held, a wake is refused, the row works again (the tick clears its
+    hold) and the older wake is resent and accepted; ``last_scan`` adds a later tick at that second
+    where the row is unknown again."""
+    seed_files(folder, root, row("orca:a"))
+    send = Send(pending.REFUSED)
+    a, n = row("orca:a"), row("orca:n", cls="finished")
+    tick_at(folder, root, obs(0, a, unknown("orca:h")), send)  # held at second 0
+    assert send.calls == []
+    tick_at(
+        folder, root, obs(100, a, unknown("orca:h"), n), send
+    )  # refused: the slot waits
+    assert stored(folder).pending is not None
+    tick_at(
+        folder, root, obs(700, a, row("orca:h"), n), send
+    )  # works again; resend accepted
+    assert stored(folder).pending is None
+    if last_scan is not None:
+        tick_at(folder, root, obs(last_scan, a, unknown("orca:h"), n), send)
+    return send
+
+
+def test_an_accepted_resend_does_not_bring_back_a_hold_the_tick_cleared(folder, root):
+    _resend_after_the_hold_was_cleared(folder, root)
+
+    record = stored(folder).baseline["orca:h"]
+
+    assert "held_at" not in record
+    assert record["class"] == "working"
+
+
+def test_no_unneeded_new_row_wake_after_the_hold_was_cleared(folder, root):
+    send = _resend_after_the_hold_was_cleared(folder, root, last_scan=800)
+
+    kinds = [(c["kind"], c["row_id"]) for call in send.calls for c in call["changes"]]
+
+    assert len(send.calls) == 2  # the refused wake and its resend: nothing more
+    assert ("new_row", "orca:h") not in kinds
+
+
+def test_the_carry_over_keeps_the_snapshot_record_when_it_carries_no_marker():
+    slot = {
+        "snapshot": {"orca:h": {"class": "working", "note": "announced"}},
+        "changes": [],
+    }
+    live = {"orca:h": {"class": UNKNOWN, "held_at": at(5)}}
+    s = watch_state.WatchState(baseline=live)
+
+    # the snapshot's record is not a hold or a join, so the live record never replaces it
+    assert pending._accept(s, slot, carry=True).baseline == slot["snapshot"]
+
+
 def test_the_carry_over_takes_only_hold_and_join_records():
     slot = {"snapshot": {"orca:a": {"class": "working"}}, "changes": []}
     live = {

=== Codegraph context ===
index_state=fresh checked_at=2026-12-22T18:29:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1618
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: _accept is called by deliver (src/superclaude/cli/coord_watch/pending.py:459 with carry=True) and at pending.py:532 as _accept(s, new) with carry False, whose branch is unchanged; _marked is new. Tests that call _accept: tests/coord_watch/test_pending.py:1143 and tests/coord_watch/test_changes.py (test_the_carry_over_takes_only_hold_and_join_records). Logs of this task: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-182642/artifacts/t5-red.log, t5-green.log and t5-final.log (the whole acceptance set: 2805 + 50 passed, make lint and make verify-sync pass).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
