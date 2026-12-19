b0e4b028064cb3aa3ff0fbb88163a9d94b4d142e
Review one task for spec compliance.

Task brief: 
## Task 6: Rewrite the Final release steps in `refs/merge-guard.md`

Depends on: Task 1, Task 2

In `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, change only these places, in plain English and without restating the code verb by verb. Lines 179 to 185 (the entry of the Final release): it is entered whenever the run has reached the CI wait with CI clean on the newest commit and the Wave 8a `mergeable` re-read not conflicting, whatever the review end was (clean, report-only, the round cap, no review response); the ends that never reach a clean CI (a human halt, a timeout, a halt before the push, a proposed-only run, a conflict, failing CI) still leave the draft held. Step 1 (disposition replies, lines 187 to 193): a verified Medium-or-higher finding that was not fixed and is about lines the pull request did not change (the session decides this at this step by comparing the thread's path, its line and the code its body points at with the added or changed lines of the PR diff; unchanged context lines inside a hunk are not changed lines, but lines the PR deleted are its own changed lines, so a finding on a deleted line or on the context line next to a deletion holds like one on an added line [N2]; `in_diff` is not used, because nothing sets it for a thread) [F2] gets a reply naming its path and line and an issue that tracks it (an existing one found with `gh issue list --repo "$REPO" --search`, else one filed with `/sc:issue --create`), and is then resolved like any other answered thread, so it does not hold (a finding the router lowered for being out of lines counts at the lowered tier, one down, or Low for architecture, layering and coupling findings, and a Low finding is report-only) [F2]; one on the pull request's own changed lines stays open and holds, also at the round cap, so a cap or a missing review releases only when every finding left is Low, unverified or out of lines [F6], and the run prints one line: `Held: a verified <severity> finding on this PR's own lines was neither fixed nor answered: <thread link>`. Evidence table: the `security_review` row (line 204) says to repeat the fresh poll every `--poll-interval` until the value is `answered` or `--timeout` seconds have passed since the evidence step began (the review deadline of the attended poll loop; no new timer or option), and that a value other than `answered` at the deadline does not hold; delete the sentences "so a missing, incomplete or other-commit marker, or a security review still running at that moment, holds the release" and "There is no bounded wait"; add to the `reviews_unanswered` and `rereview_pending` rows that they never hold and are named in the note. Decide table: take `review_pending` and `rereview_pending` out of the `HOLD` reason list (line 216); in the `RELEASE` row say that the answer's `notes` name each missing review, and that the session then prints them as `reviews_missing`, adds the last commit Codex did review (`last_codex_reviewed_head(payload, contract)` of the fresh poll, or `none`) when the security review is missing, and posts one pull request comment with `gh pr comment <N> --repo "$REPO" --body "<the same in plain words>"`; with no notes nothing is printed or posted. Exit report table (lines 315 to 327): add one row, a confirmed ready at the round cap or after no review response keeps that run's status (`terminal_max_rounds` or `terminal_augment_no_response`) and leaves the PR Ready; the post-ready window then keeps that status instead of sending `clean` [F1]. Post-ready window (lines 237 to 260): a stream the run log counted in `reviews_unanswered` (a started review with no attributed answer) is dropped from the in-scope list of step 2, so it cannot end the window `pending` and re-draft [N1]; a window finding outside the changed lines (decided as in Step 1) gets the Step 1 reply and does not count for step 5, so it cannot give `findings_capped`; a re-draft at the cap is final, since a second release needs a non-sync push and the next decision holds `redraft_without_progress` [F1]. Probe bullet (line 415 to 417): a change of the vendor's marker format now makes the final decision name the security review as missing, not hold.

Acceptance criteria:
- T6.AC1: The file no longer says that the round cap, no review response or a missing security review holds the draft, and no longer says "There is no bounded wait".
- T6.AC2: `reviews_missing`, `last_codex_reviewed_head`, `--poll-interval` and `--timeout` are named in the Final release steps, and no new timer, flag or script is introduced.
- T6.AC3: `grep -n 'src/superclaude' src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` shows no new hit, and the text has no em or en dash.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: b0e4b028064cb3aa3ff0fbb88163a9d94b4d142e
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index 6e36022cb..9f06f753d 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -146,8 +146,10 @@ reviewer stream whose probe row `draft_trigger` is not `no` (section 8) and that
 `scripts/retrigger-review.sh`, and right after each successful post append `rereview_requested` with
 `cycle_id` `run`. Posting is post, then append: a crash between the two can post one trigger twice;
 exactly-once is not promised. A recorded trigger of cycle `run` is not posted again on a second pass.
-A stream whose row is `no` gets no trigger; if its review never arrives the run holds, names that
-stream as the blocker and ends `terminal_augment_no_response` or `terminal_timeout`.
+A stream whose row is `no` gets no trigger; if its review never arrives the run ends
+`terminal_augment_no_response` or `terminal_timeout` and names that stream as missing.
+`terminal_augment_no_response` reaches the Final release, which releases and names it;
+`terminal_timeout` never reaches a clean CI, so the draft stays held.
 
 ## 3. Pre-push (Wave 6, at the pre-push head guard step, before `push_decision`)
 
@@ -178,30 +180,44 @@ comments go out while the PR is a draft.
 
 ### Final release (the only place a ready call is made)
 
-This section is the only place where the skill makes a ready call, and it is entered only on the path
-that would send `clean`: the reviewers are clean or report-only, CI is clean, and the Wave 8a
-`mergeable` re-read is done and not conflicting. Every other end (the round cap, no review response, a
-human halt, a timeout, a halt before the push, a proposed-only run) never reaches it, so the draft
-stays held.
+This section is the only place where the skill makes a ready call. It is entered whenever the run has
+reached the CI wait with CI clean on the newest commit and the Wave 8a `mergeable` re-read done and not
+conflicting, whatever the review end was: clean, report-only, the round cap or no review response. The
+ends that never reach a clean CI (a human halt, a timeout, a halt before the push, a proposed-only run, a
+conflict, failing CI) never reach it, so the draft stays held.
 
 1. **Disposition replies (Wave 8b).** Only when the phase is `held` and the run owns the draft. Every
    monitored bot finding thread of this run that has no reply gets one: a fixed verified finding cites
    the fix SHA; a Low or Nit finding gets "not changed: Low/Nit, report-only"; an unverified finding
    gets "not established: <what was checked>" and never "fixed". Then the thread is resolved, except a
    verified Medium-or-higher finding that was not fixed, which stays open and counts as a blocking
-   thread. Replies and resolves are idempotent through the replied and resolved ids of the run log.
-   Threads written by people are never findings and never gate; they are listed in the report.
+   thread. The one exception is a finding about lines the pull request did not change: compare the
+   thread's path, its line and the code its body points at with the added or changed lines of the PR
+   diff (`git diff` against the base; unchanged context lines inside a hunk are not changed lines, but
+   lines the PR deleted are its own: a finding on a deleted line, or on the context line next to a
+   deletion, holds like one on an added line; `in_diff` is not used because nothing sets it for a
+   thread). Such a
+   finding gets a reply naming its path and line and an issue that tracks it (an existing one found with
+   `gh issue list --repo "$REPO" --search`, else one filed with `/sc:issue --create`), and is resolved
+   like any other answered thread, so it does not hold; a finding the router lowered for being out of
+   lines counts at the lowered tier (one down, or Low for architecture, layering and coupling findings)
+   and a Low finding is report-only. A finding on the PR's own changed lines stays open and holds, also
+   at the round cap, so a cap or a missing review releases only when every finding left is Low,
+   unverified or out of lines; print one line: `Held: a verified <severity> finding on this PR's own
+   lines was neither fixed nor answered: <thread link>`. Replies and resolves are idempotent through the
+   replied and resolved ids of the run log. Threads written by people are never findings and never gate;
+   they are listed in the report.
 2. **Evidence.** Build `FinalEvidence` and take one live `--read`. Each fact comes from the run log or
    the live read at this moment; a fact that cannot be computed stays unknown and holds the release:
 
    | Fact | Source and rule |
    |---|---|
-   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. |
-   | `rereview_pending` | A re-trigger of a pushed cycle for a present reviewer with no later attributed review. |
+   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. It never holds; the note is `review_unanswered`, and the `reviews_missing` line names the streams counted here and the streams marked absent in the run log. |
+   | `rereview_pending` | A re-trigger of a pushed cycle for a present reviewer with no later attributed review. It never holds and is named in the note. |
    | `threads_blocking` | A verified finding routed to a fix whose thread is not resolved. |
    | `threads_unanswered` | A bot finding root with no reply (0 after the disposition replies unless a reply failed), or, if larger, the open count that `fresh_poll_evidence` returns for the fresh poll of the `security_review` row (its `open_bot_threads`): a bot thread counts unless it is resolved and this run recorded resolving it (the run log's `resolved_thread_ids`), because `isResolved` alone is not trusted: the PR opener can resolve a late thread, so such a thread is new, unreplied and unverified and holds the release. A bot thread resolved by someone else before the run holds too; the clear command releases it. `None` (an incomplete snapshot) is unknown and holds `threads_unanswered_unknown`. |
    | `pushes_unconfirmed` | A push that was initiated and neither completed nor recorded as aborted or not landed, using the crash-recovery pairing. |
-   | `security_review` | `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over one fresh comment poll taken right before the evidence is built (run `scripts/poll-augment-review.sh` once more in the foreground, always `--repo "$REPO"`, because the poll that ended the Codex wait can predate Codex's security answer by several minutes): `answered` when a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` names the live head, else `unobservable`, so a missing, incomplete or other-commit marker, or a security review still running at that moment, holds the release. There is no bounded wait, and the receipt comment is not read. `codex_security_review` reads comments and ignores threads, so take both values from one call, `fresh_poll_evidence(payload, contract, current_head_sha=<live head>, logged_unanswered=<the run-log count>, dispositioned_thread_ids=<the run log's resolved_thread_ids>)`, which returns `(security_review, threads_unanswered)` (the `threads_unanswered` row): a Medium-or-higher thread that Codex's security review posts after the code review holds the release, and never read one value without the other. The value is one of `answered`, `pending`, `unobservable` or `absent`; any other value is unknown and holds `security_review_unknown`. |
+   | `security_review` | `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over one fresh comment poll taken right before the evidence is built (run `scripts/poll-augment-review.sh` once more in the foreground, always `--repo "$REPO"`, because the poll that ended the Codex wait can predate Codex's security answer by several minutes): `answered` when a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` names the live head, else `unobservable`. Repeat that poll every `--poll-interval` until the value is `answered` or `--timeout` seconds have passed since the evidence step began: a fresh `--timeout` for this wait, as the post-ready window uses (no new timer or option). A value other than `answered` at the deadline does not hold; an incomplete poll is retried until then, and a thread that arrives during the wait gets the step 1 reply again. The receipt comment is not read. `codex_security_review` reads comments and ignores threads, so take both values from one call, `fresh_poll_evidence(payload, contract, current_head_sha=<live head>, logged_unanswered=<the run-log count>, dispositioned_thread_ids=<the run log's resolved_thread_ids>)`, which returns `(security_review, threads_unanswered)` (the `threads_unanswered` row): a Medium-or-higher thread that Codex's security review posts after the code review holds the release, and never read one value without the other. The value is one of `answered`, `pending`, `unobservable` or `absent`; any other value is unknown and holds `security_review_unknown`. |
    | `ci_green_sha` | The head of the CI wait payload, only when it is non-empty, equal to the wait SHA and to the live head, and the payload holds a non-empty check list. |
    | `ci_vacuous` | True only when the required list and the all-checks list both parsed as empty on the final head. |
    | `final_head_reviewed`, `unverified_medium_plus_count` | Disclosure only: the head of each reviewer's last attributed review against the live head, and the count of unverified findings of Medium or higher. They never gate. |
@@ -212,8 +228,8 @@ stays held.
 
    | Action | What to do |
    |---|---|
-   | `RELEASE` | Request `ready` (`purpose` `final`, `watermark`, `deadline`), run `--to ready --expect-head <expected_head>`, settle `confirmed` with cause `final`. `head_matches: false` in the answer means the outcome `head_moved`: go to the Post-ready window. |
-   | `HOLD` | The PR stays a draft and the run ends with the reason named as the blocker (`review_pending`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `push_unconfirmed`, `head_mismatch`, `auto_merge_armed`, `read_failed`, `timeline_unreadable`, `guard_unsettled`, `ownership_unproven`, `expected_head_unknown`, `ci_green_sha_unknown` or a `<field>_unknown` of a required fact). `redraft_without_progress` ends `terminal_halted` with the PR a draft. |
+   | `RELEASE` | Request `ready` (`purpose` `final`, `watermark`, `deadline`), run `--to ready --expect-head <expected_head>`, settle `confirmed` with cause `final`. `head_matches: false` in the answer means the outcome `head_moved`: go to the Post-ready window. The answer's `notes` (`review_unanswered`, `rereview_pending`, `security_review_pending`, `security_review_unobservable`) name each missing review: print them as `reviews_missing`, adding the last commit Codex did review (`last_codex_reviewed_head(payload, contract)` of the fresh poll, or `none`) when the security review is missing, and post one pull request comment with `gh pr comment <N> --repo "$REPO" --body "<the same in plain words>"` (skip it when this run already posted it). With no notes nothing is printed or posted. |
+   | `HOLD` | The PR stays a draft and the run ends with the reason named as the blocker (`threads_blocking`, `threads_unanswered`, `push_unconfirmed`, `head_mismatch`, `auto_merge_armed`, `read_failed`, `timeline_unreadable`, `guard_unsettled`, `ownership_unproven`, `expected_head_unknown`, `ci_green_sha_unknown` or a `<field>_unknown` of a required fact). `redraft_without_progress` ends `terminal_halted` with the PR a draft. |
    | `SKIP_USER_OVERRIDE` | Settle `skipped` with cause `user_override`; report `user_override`; the run ends with the PR as the person left it. |
    | `HALT_PR_NOT_OPEN` | Halt `terminal_halted` with reason `pr_not_open`; report the live state. |
    | `NOOP` | Nothing is held (`finalized`, `off`, `not_held`) or the guard is inert: continue. |
@@ -230,7 +246,8 @@ stays held.
    `unknown` stays unknown.
 5. **Bound.** The ready calls of a run never exceed 1 plus its push count: a second final release needs
    a non-sync `push_completed` after the last confirmed ready, otherwise the decision answers `HOLD`
-   with reason `redraft_without_progress`.
+   with reason `redraft_without_progress`. At the round cap no such push can follow, so a re-draft
+   there is final.
 
 ### Post-ready window (a sub-wait of the skill, not a state)
 
@@ -241,14 +258,18 @@ at `--poll-interval` until the persisted deadline:
 1. One `--read` per poll and `classify_toggles`.
 2. The reviewer poll. In scope: every configured stream whose `ready_starts_review` is `yes` or
    `unknown`, plus any stream marked absent while draft that shows activity newer than the watermark;
-   that activity counts as a started review and blocks clean until answered.
+   that activity counts as a started review and blocks clean until answered. A stream the run log
+   counted in `reviews_unanswered` (a started review with no attributed answer) is dropped from this
+   scope, so it cannot end the window `pending` and re-draft.
 3. CI: classify each poll of the final head with `classify_checks`. `polling` makes the window wait
    under the same deadline. `findings` (a failing check) counts as one finding for step 5; it is a
    check result and not a review thread, so the verified-Medium filter of step 4 does not apply to it.
    Only `clean` (or a repository proven to have no workflows) satisfies the CI condition of step 5.
 4. New findings from window reviews go through the normal classify and verify steps. Only verified
    Medium-or-higher review findings count as findings; Low, Nit and unverified window threads get
-   their disposition reply and never re-draft.
+   their disposition reply and never re-draft. A window finding outside the changed lines (decided as in
+   step 1 of the Final release) gets the step 1 reply and does not count for step 5, so it cannot give
+   `findings_capped`.
 5. Compute the outcome with
    `post_ready_outcome(auto_merge_armed=..., head_moved=..., findings=..., rounds_left=..., pending=...)`
    (any unknown input gives `pending`). Outcomes that need no waiting (`auto_merge_armed`, `head_moved`,
@@ -315,6 +336,7 @@ ready and not clean prints "ready, not clean: <reason>".
 | Outcome | `status` | Reason | PR left as |
 |---|---|---|---|
 | Clean after the window | `terminal_clean` | none | Ready |
+| Clean after the window, for a run that ended at the round cap or with no review response | that run's status (`terminal_max_rounds` or `terminal_augment_no_response`); the window sends no `clean` | none | Ready |
 | The final decision holds (any `HOLD`) | the status the run already had (`terminal_max_rounds`, `terminal_augment_no_response`, `terminal_timeout` or `terminal_halted`) | the `HOLD` reason is named as the blocker | Draft |
 | Ready call failed twice or unconfirmed | `terminal_halted` | `draft_guard_release_failed` | The live state is reported |
 | `redraft_without_progress` | `terminal_halted` | `redraft_without_progress` | Draft |
@@ -414,7 +436,7 @@ What the probe observed (the cells above restate it):
   newer than the trigger and naming the head tells a trigger's answer from an earlier one. The final
   decision uses neither the receipt nor the trigger time: it reads the `codex-security-review:v1` marker
   (`headSha`, `status`) of the head through `codex_security_review` on a fresh poll, and a change of the
-  vendor's marker format makes the guard hold until the code is updated.
+  vendor's marker format makes the final decision name the security review as missing, not hold.
 - CI: all workflows that match the changed paths ran on the draft head; the ready call, the return to
   draft and a second ready call started no run.
 - `isDraft` was correct in every read. `mergeStateStatus` said "blocked" both as a draft and as ready,
@@ -424,8 +446,8 @@ What the probe observed (the cells above restate it):
 - `ready_starts_review: unknown` is treated as `yes`: the post-ready window waits for that stream.
 - `draft_trigger: unknown` posts the initial trigger once. This departs from posting only where the row
   shows `yes`, because the literal reading would delay every first review by the silence timeout until
-  the probe fills the table, while the extra comment is harmless. `no` posts nothing and holds with the
-  stream named. The cells can be set to `no` before the probe to restore the literal reading.
+  the probe fills the table, while the extra comment is harmless. `no` posts nothing, and the stream
+  is named as missing if its review never arrives. The cells can be set to `no` before the probe to restore the literal reading.
 - Auto-merge after a conversion to draft is unverified. The rule needs no probe result: an armed
   auto-merge at the final decision holds, and a newly armed one in the window gives the outcome
   `auto_merge_armed` and an owned re-draft attempt.

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes skill prose only (no symbol). Dependents of the edited text: SKILL.md Wave 8 and Wave 8b bullets (Task 7), tests/pr_submit/test_merge_guard_protocol.py pins (Task 8), docs/developer-guide/pr-submit-merge-guard.md and docs/user-guide/flags.md (Task 9). The code the prose names (`final_release_decision` notes, `last_codex_reviewed_head`) exists from Tasks 1 and 2.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index b3700d0a1..9f06f753d 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -146,8 +146,10 @@ reviewer stream whose probe row `draft_trigger` is not `no` (section 8) and that
 `scripts/retrigger-review.sh`, and right after each successful post append `rereview_requested` with
 `cycle_id` `run`. Posting is post, then append: a crash between the two can post one trigger twice;
 exactly-once is not promised. A recorded trigger of cycle `run` is not posted again on a second pass.
-A stream whose row is `no` gets no trigger; if its review never arrives the run holds, names that
-stream as the blocker and ends `terminal_augment_no_response` or `terminal_timeout`.
+A stream whose row is `no` gets no trigger; if its review never arrives the run ends
+`terminal_augment_no_response` or `terminal_timeout` and names that stream as missing.
+`terminal_augment_no_response` reaches the Final release, which releases and names it;
+`terminal_timeout` never reaches a clean CI, so the draft stays held.
 
 ## 3. Pre-push (Wave 6, at the pre-push head guard step, before `push_decision`)
 
@@ -191,8 +193,10 @@ conflict, failing CI) never reach it, so the draft stays held.
    verified Medium-or-higher finding that was not fixed, which stays open and counts as a blocking
    thread. The one exception is a finding about lines the pull request did not change: compare the
    thread's path, its line and the code its body points at with the added or changed lines of the PR
-   diff (`git diff` against the base; unchanged context lines inside a hunk are not changed lines, lines
-   the PR deleted are its own, and `in_diff` is not used because nothing sets it for a thread). Such a
+   diff (`git diff` against the base; unchanged context lines inside a hunk are not changed lines, but
+   lines the PR deleted are its own: a finding on a deleted line, or on the context line next to a
+   deletion, holds like one on an added line; `in_diff` is not used because nothing sets it for a
+   thread). Such a
    finding gets a reply naming its path and line and an issue that tracks it (an existing one found with
    `gh issue list --repo "$REPO" --search`, else one filed with `/sc:issue --create`), and is resolved
    like any other answered thread, so it does not hold; a finding the router lowered for being out of
@@ -208,7 +212,7 @@ conflict, failing CI) never reach it, so the draft stays held.
 
    | Fact | Source and rule |
    |---|---|
-   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. It never holds; each stream counted, and each stream marked absent in the run log, is named in the note. |
+   | `reviews_unanswered` | Per configured stream, 1 when a review was started (an initial trigger, a re-trigger or an observed automatic review) and the latest poll shows no completion attributed after the latest start for the same head; a stream marked absent counts 0 until activity newer than its absent record appears. It never holds; the note is `review_unanswered`, and the `reviews_missing` line names the streams counted here and the streams marked absent in the run log. |
    | `rereview_pending` | A re-trigger of a pushed cycle for a present reviewer with no later attributed review. It never holds and is named in the note. |
    | `threads_blocking` | A verified finding routed to a fix whose thread is not resolved. |
    | `threads_unanswered` | A bot finding root with no reply (0 after the disposition replies unless a reply failed), or, if larger, the open count that `fresh_poll_evidence` returns for the fresh poll of the `security_review` row (its `open_bot_threads`): a bot thread counts unless it is resolved and this run recorded resolving it (the run log's `resolved_thread_ids`), because `isResolved` alone is not trusted: the PR opener can resolve a late thread, so such a thread is new, unreplied and unverified and holds the release. A bot thread resolved by someone else before the run holds too; the clear command releases it. `None` (an incomplete snapshot) is unknown and holds `threads_unanswered_unknown`. |
@@ -442,8 +446,8 @@ What the probe observed (the cells above restate it):
 - `ready_starts_review: unknown` is treated as `yes`: the post-ready window waits for that stream.
 - `draft_trigger: unknown` posts the initial trigger once. This departs from posting only where the row
   shows `yes`, because the literal reading would delay every first review by the silence timeout until
-  the probe fills the table, while the extra comment is harmless. `no` posts nothing and holds with the
-  stream named. The cells can be set to `no` before the probe to restore the literal reading.
+  the probe fills the table, while the extra comment is harmless. `no` posts nothing, and the stream
+  is named as missing if its review never arrives. The cells can be set to `no` before the probe to restore the literal reading.
 - Auto-merge after a conversion to draft is unverified. The rule needs no probe result: an armed
   auto-merge at the final decision holds, and a newly armed one in the window gives the outcome
   `auto_merge_armed` and an owned re-draft attempt.

Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:194-195 anchor="a finding on a deleted line or on the context line next to a deletion holds like one on an added line" chk=n,n,n,y family=N2-changed-lines fix=add the context-line-next-to-a-deletion case: the changed-lines text leaves out the context line next to a deletion
F1.2 ac=T6.AC1 at=src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:149-150 anchor="if its review never arrives the run holds, names that stream as the blocker" chk=n,y,n,n family=stale-hold-claim fix=reword the sentence so a no-response run releases and names the stream covers="The file no longer says that the round cap, no review response or a missing security review holds the draft": a sentence still says a run with no review response holds
F1.3 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:211 anchor=src/superclaude/pr_submit/merge_guard.py:668 chk=n,y,n,n family=notes-vs-code fix=say the reviews_missing line names the streams, the note is one token: the row says each stream is named in the note, but the note is the single token review_unanswered

Saved-probe re-check hit locations (may be empty): 
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:149:A stream whose row is `no` gets no trigge
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:196:   diff (`git diff` against the base; unc
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:197:   lines the PR deleted are its own: a fi
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:211:   the live read at this moment; a fact t
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:216:   | `rereview_pending` | A re-trigger of
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:218:   | `threads_unanswered` | A bot finding
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:220:   | `security_review` | `absent` when Co
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:450:  is named as missing if its review never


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
