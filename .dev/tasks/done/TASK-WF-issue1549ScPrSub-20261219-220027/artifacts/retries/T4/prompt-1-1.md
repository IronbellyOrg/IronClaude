9ed5890e1fabeff9650a8abe2e514740c3f461c5
Review one task for spec compliance.

Task brief: 
## Task 4: Update the scenario tests that expected a held draft for an unanswered review

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py`, change the assertions that expect `(A.HOLD, "review_pending")` so they expect the new answer: `RELEASE` with the matching note. The places are about lines 1398, 2046 to 2047, 2111 to 2112, 2120, 2441, 2644, 2717 and 2746. Where a test name or comment says the draft is held because a review is unanswered (`test_no_reviewer_responding_ends_augment_no_response_with_the_draft_held`, `test_no_run_ends_clean_with_a_failed_ready_or_an_unanswered_review`, `test_missing_incomplete_or_other_commit_security_evidence_holds`, `test_security_review_is_absent_without_codex_and_unobservable_with_it`), fix the name and the comment so they say what the test now proves. Keep the checks that a failed ready call and the other holds (`threads_blocking`, `redraft_without_progress`) still hold. Delete a scenario only if its sole point was the removed hold. Add no new scenario.

Acceptance criteria:
- T4.AC1: `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py` passes, with no assertion left that expects a hold for `review_pending` or `rereview_pending` and none that mentions the removed `security_review_<value>` hold.
- T4.AC2: `test_a_security_thread_posted_after_the_code_review_holds_an_answered_release` (line 2134) and the other tests of `threads_unanswered` still pass unchanged.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: 9ed5890e1fabeff9650a8abe2e514740c3f461c5
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index 21e0ae032..e2c763788 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -1394,11 +1394,9 @@ def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
     e.resume_run(branch=None)  # row 4's answer is not asserted here
     assert e.ready_calls() == []
     e.rereview("fix-1")
-    d = e.final_release()
-    assert (d.action, d.reason) == (A.HOLD, "review_pending")
-    assert e.ready_calls() == [] and fake_gh.is_draft() is True
-    e.append("review_detected", reviewer="augment", head_sha=TARGET)
-    assert e.final_release().action == A.RELEASE
+    d = e.final_release()  # the pending re-review is named, and no longer holds
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+    assert d.notes == ("review_unanswered", "rereview_pending")
     types = e.types()
     assert types.index("rereview_requested") < max(
         i for i, t in enumerate(types) if t == "draft_guard_settled"
@@ -1938,8 +1936,8 @@ def test_a_second_failure_ends_halted_and_a_changed_decision_stops_the_retry(
 
     other = created(tmp_path, fake_gh, name="other")
     fake_gh.fail_ready("API rate limit exceeded", times=1)
-    # A re-trigger lands between the two attempts, so the fresh decision now holds.
-    other.final_release(between=lambda: other.rereview("fix-1"))
+    # A push is initiated between the two attempts, so the fresh decision now holds.
+    other.final_release(between=lambda: other.push_start("fix-1"))
     assert len(ready_requests(other)) == 1  # the retry was decided against
     assert other.of_type("terminal_halted") == []
 
@@ -2043,12 +2041,15 @@ def test_security_review_is_absent_without_codex_and_unobservable_with_it(
     )
     assert with_codex.evidence().security_review == "unobservable"
     d = with_codex.final_release()
-    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert (d.action, d.reason) == (A.RELEASE, "final")
     assert d.notes == ("security_review_unobservable",)
-    assert with_codex.ready_calls() == []
+    assert len(with_codex.ready_calls()) == 1
     # An explicit override still wins, so a scenario can model an answered security review.
-    d = with_codex.final_release(security_review="answered")
-    assert (d.action, d.reason) == (A.RELEASE, "final")
+    answered = created(
+        tmp_path, fake_gh, name="answered", reviewers=("augment", "codex")
+    )
+    d = answered.final_release(security_review="answered")
+    assert (d.action, d.reason, d.notes) == (A.RELEASE, "final", ())
 
 
 # --- the security evidence read from a poll payload (issue 1047) ----------------------
@@ -2101,23 +2102,21 @@ def test_a_completed_security_marker_of_the_live_head_releases(fake_gh, tmp_path
     ],
     ids=["no-marker", "other-commit", "incomplete", "receipt-only", "other-author"],
 )
-def test_missing_incomplete_or_other_commit_security_evidence_holds(
+def test_missing_incomplete_or_other_commit_security_evidence_releases_and_names_it(
     fake_gh, tmp_path, comments
 ):
     run = codex_run(tmp_path, fake_gh)
     security = security_of(run, *(codex_comment(b, login) for b, login in comments))
     assert security == "unobservable"
     d = run.final_release(security_review=security)
-    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert (d.action, d.reason) == (A.RELEASE, "final")
     assert d.notes == ("security_review_unobservable",)
-    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+    assert len(run.ready_calls()) == 1 and fake_gh.is_draft() is False
 
 
 def test_answered_security_evidence_leaves_every_other_hold_in_force(fake_gh, tmp_path):
     run = codex_run(tmp_path, fake_gh)
     answered = security_of(run, codex_comment(real_summary(HEAD)))
-    d = run.final_release(security_review=answered, reviews_unanswered=1)
-    assert (d.action, d.reason, d.notes) == (A.HOLD, "review_pending", ())
     d = run.final_release(security_review=answered, threads_blocking=1)
     assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
     assert run.ready_calls() == []
@@ -2431,18 +2430,19 @@ def test_a_window_finding_reenters_s2_classify_and_a_clean_window_sends_clean(
     assert fake_gh.is_draft() is False and len(clean.ready_calls()) == 1
 
 
-def test_no_reviewer_responding_ends_augment_no_response_with_the_draft_held(
+def test_no_reviewer_responding_ends_augment_no_response_with_the_draft_ready(
     fake_gh, tmp_path
 ):
     run = created(tmp_path, fake_gh, reviewers=("augment", "codex"))
     posted, blockers = run.initial_triggers({})
     assert (posted, blockers) == (["augment", "codex"], [])
-    d = run.final_release()  # neither stream answered
-    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    d = run.final_release()  # neither stream answered: named in the notes, no hold
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+    assert d.notes == ("review_unanswered", "security_review_unobservable")
     run.terminal("terminal_augment_no_response")
     assert run.last_terminal() == ("terminal_augment_no_response", None)
-    assert run.ready_calls() == [] and fake_gh.is_draft() is True
-    assert run.guard()["phase"] == "held" and run.status() == "held"
+    assert len(run.ready_calls()) == 1 and fake_gh.is_draft() is False
+    assert run.guard()["phase"] == "released" and run.status() == "released"
     assert "terminal_clean" not in run.types()
 
 
@@ -2641,7 +2641,8 @@ def test_no_run_ends_clean_with_a_failed_ready_or_an_unanswered_review(
 
     waiting = created(tmp_path, fake_gh, name="waiting")
     waiting.initial_triggers({})
-    assert waiting.final_release().reason == "review_pending"
+    released = waiting.final_release()  # ready, with the missing review named
+    assert (released.reason, released.notes) == ("final", ("review_unanswered",))
     assert waiting.finish_clean() is False
 
     unconfirmed = created(tmp_path, fake_gh, name="unconfirmed")
@@ -2711,10 +2712,9 @@ def test_a_failed_final_ready_then_a_crash_then_changed_evidence_holds(
     d = run.resume_run()
     assert (d.action, d.reason) == (A.RETRY_RELEASE, "release_pending")
     calls_before = len(run.ready_calls())
-    run.initial_triggers({})  # a review is requested meanwhile and stays unanswered
-    run.rereview("fix-1")
+    run.push_start("fix-1")  # a push is initiated meanwhile and never confirmed
     again = run.final_release()
-    assert (again.action, again.reason) == (A.HOLD, "review_pending")
+    assert (again.action, again.reason) == (A.HOLD, "push_unconfirmed")
     assert len(run.ready_calls()) == calls_before  # no further ready call
     assert fake_gh.is_draft() is True and run.status() == "held"
 
@@ -2740,11 +2740,12 @@ def test_initial_triggers_follow_the_probe_cells(fake_gh, tmp_path):
         again, _ = run.initial_triggers(cells)
         assert again == [] and len(run.comment_posts()) == len(want_posted)
         assert run.log.rebuild_state()["rereview_request_count"] == 0
-        # A stream with no draft trigger holds the run, and the stream is named.
+        # A stream with no draft trigger no longer holds the run; the notes name it.
         if want_blockers:
             d = run.final_release(reviews_unanswered=len(want_blockers))
-            assert (d.action, d.reason) == (A.HOLD, "review_pending")
-            assert run.ready_calls() == [] and fake_gh.is_draft() is True
+            assert (d.action, d.reason) == (A.RELEASE, "final")
+            assert "review_unanswered" in d.notes
+            assert len(run.ready_calls()) == 1
 
 
 def test_disposition_replies_are_idempotent_and_leave_a_blocking_thread_open(

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes a test file only. The scenario harness (`Guarded.final_release`, `Guarded._ready_call`, `Guarded.finish_clean`) is unchanged; `final_release` now performs the ready call on the answers that used to hold, so a test that called it a second time after a release sees `NOOP finalized` and was restructured. Evidence the orchestrator ran (re-check it): `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py` gives 96 passed.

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
