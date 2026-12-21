b8212941bb12d9ec779ff43a0a820a19093b29c4
Review one task for spec compliance.

Task brief: 
## Task 3: Update `tests/pr_submit/test_merge_guard.py` and add the four decision tests

Depends on: Task 1

In `tests/pr_submit/test_merge_guard.py`: delete the cases that pin the removed holds, which are `row_11_review_pending` and `row_12_rereview_pending` of `FINAL_ROW_CASES` (about lines 1271 to 1280), the rows for `reviews_unanswered`, `security_review` `pending` and `unobservable`, and `rereview_pending` in `test_final_release_each_failing_value_holds` (line 1343), and `test_final_release_security_streams_note_their_value` (line 1360), which the second new test replaces. Delete `test_final_release_has_no_round_input_so_a_clean_last_round_releases` (line 1451), which the first new test replaces. Add exactly four small tests, using the existing `final`, `run_guard`, `clean_evidence` and `check` helpers, one per behaviour of the issue: a run at the round cap (`run_guard(round_counter=6, max_rounds=6)`) with `reviews_unanswered=1`, `rereview_pending=True` and `threads_blocking=0` (only Low, unverified or out-of-lines findings are left) [F6] releases and names both reviews in `notes`; a `security_review` of `pending` or `unobservable` releases and names `security_review_<value>`; evidence for a finding outside the pull request's changed lines that has its reply and resolve (`threads_blocking=0`, `threads_unanswered=0`, the shape the run log gives after the reply and resolve of the out-of-lines rule) releases; a verified Medium-or-higher finding on the pull request's own lines that was neither fixed nor answered (`threads_blocking=1`) holds with `threads_blocking`.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/pr_submit/test_merge_guard.py` passes, and each of the four new tests fails if the behaviour it names is reverted (the first two against the old holds, the last against a release at `threads_blocking=1`).
- T3.AC2: No other new test is added to this file, and none pins prose.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: b8212941bb12d9ec779ff43a0a820a19093b29c4
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index 68649e412..60cb74c46 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -1268,18 +1268,6 @@ FINAL_ROW_CASES = {
         "redraft_without_progress",
         None,
     ),
-    "row_11_review_pending": (
-        {"evidence": clean_evidence(reviews_unanswered=1)},
-        A.HOLD,
-        "review_pending",
-        None,
-    ),
-    "row_12_rereview_pending": (
-        {"evidence": clean_evidence(rereview_pending=True)},
-        A.HOLD,
-        "rereview_pending",
-        None,
-    ),
     "row_13_threads_blocking": (
         {"evidence": clean_evidence(threads_blocking=2)},
         A.HOLD,
@@ -1343,10 +1331,6 @@ def test_final_release_row_9_reports_the_first_unknown_in_the_documented_order()
 @pytest.mark.parametrize(
     ("overrides", "reason"),
     [
-        ({"reviews_unanswered": 3}, "review_pending"),
-        ({"security_review": "pending"}, "review_pending"),
-        ({"security_review": "unobservable"}, "review_pending"),
-        ({"rereview_pending": True}, "rereview_pending"),
         ({"threads_blocking": 1}, "threads_blocking"),
         ({"threads_unanswered": 4}, "threads_unanswered"),
         ({"pushes_unconfirmed": 2}, "push_unconfirmed"),
@@ -1357,22 +1341,33 @@ def test_final_release_each_failing_value_holds(overrides, reason):
     assert (decision.action, decision.reason, decision.cause) == (A.HOLD, reason, None)
 
 
-def test_final_release_security_streams_note_their_value():
+def test_final_release_at_the_round_cap_with_a_reviewer_that_never_answered_releases():
+    capped = run_guard(round_counter=6, max_rounds=6)  # extra keys are never read
+    evidence = clean_evidence(reviews_unanswered=1, rereview_pending=True)
+    decision = final(guard=capped, evidence=evidence)
+    assert (decision.action, decision.reason) == (A.RELEASE, "final")
+    assert decision.notes == ("review_unanswered", "rereview_pending")
+
+
+def test_final_release_without_a_security_review_of_the_head_releases_and_names_it():
     for value in ("pending", "unobservable"):
         decision = final(evidence=clean_evidence(security_review=value))
+        assert (decision.action, decision.reason) == (A.RELEASE, "final")
         assert decision.notes == (f"security_review_{value}",)
-    # An unanswered review is named without the security note.
-    both = final(
-        evidence=clean_evidence(reviews_unanswered=1, security_review="pending")
-    )
-    assert both.notes == ()
-    for value in ("answered", "absent"):
-        check(
-            final(evidence=clean_evidence(security_review=value)),
-            A.RELEASE,
-            "final",
-            cause="final",
-        )
+    assert final(evidence=clean_evidence(security_review="answered")).notes == ()
+
+
+def test_final_release_a_finding_outside_the_changed_lines_with_its_reply_releases():
+    # Step 1 of the Final release replies to and resolves such a thread, so the run
+    # counts no blocking and no unanswered thread for it.
+    evidence = clean_evidence(threads_blocking=0, threads_unanswered=0)
+    check(final(evidence=evidence), A.RELEASE, "final", cause="final")
+
+
+def test_final_release_an_unfixed_finding_on_the_changed_lines_holds_also_at_the_cap():
+    capped = run_guard(round_counter=6, max_rounds=6)
+    evidence = clean_evidence(threads_blocking=1)
+    check(final(guard=capped, evidence=evidence), A.HOLD, "threads_blocking")
 
 
 @pytest.mark.parametrize(
@@ -1448,11 +1443,6 @@ def test_final_release_ignores_the_two_disclosure_fields():
         )
 
 
-def test_final_release_has_no_round_input_so_a_clean_last_round_releases():
-    state = run_guard(round_counter=6, max_rounds=6)  # extra keys are never read
-    check(final(guard=state), A.RELEASE, "final", cause="final")
-
-
 def test_final_release_second_release_needs_progress_since_the_last_ready():
     stuck = run_guard("held", ready_calls=1, progress_since_ready=False)
     check(final(guard=stuck), A.HOLD, "redraft_without_progress")

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes a test file only; the helpers `final`, `run_guard`, `clean_evidence` and `check` are reused unchanged. Evidence the orchestrator ran (not a claim to trust, re-check it): `uv run pytest tests/pr_submit/test_merge_guard.py` gives 277 passed with the Task 1 code; with the pre-change `final_release_decision` swapped in for a moment, the first two new tests fail and the last two pass, as the AC allows.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
