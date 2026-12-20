---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1549ScPrSub-20261219-215229
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# /sc:pr-submit: a pull request must never stay a draft forever (issue 1549)

Source: ./source.md
Goal: At `--monitor 3` the final ready decision marks a pull request ready whenever CI is green on the newest commit, there is no conflict and every bot finding has a reply, also at the round cap, when a reviewer never answered and when Codex posts no security review of the newest commit after the existing review deadline. The run says which review is missing, a verified finding about lines the pull request did not change no longer holds the draft, and a verified Medium-or-higher finding on the pull request's own changed lines that was neither fixed nor answered still does.

## Constraints

- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

## Phase 1: The decision stops holding on review answers

## Task 1: Make `final_release_decision` release when a review is missing and name it

In `src/superclaude/pr_submit/merge_guard.py`, change `final_release_decision` (lines 596 to 671). Delete the three holds that read review answers: `reviews_unanswered > 0` (reason `review_pending`), `security_review` of `pending` or `unobservable` (reason `review_pending` with a note) and `rereview_pending`. Keep every `<field>_unknown` hold, including the check that `security_review` is one of its four values, and keep every other hold unchanged (unconfirmed pushes, `redraft_without_progress`, `threads_blocking`, `threads_unanswered`, `head_mismatch`, `auto_merge_armed`, ownership, read and timeline rows).

Build the notes of what is missing and put them on the `RELEASE` answer (`reason "final"`, cause `PURPOSE_FINAL`, `notes` of `GuardDecision`): `review_unanswered` when `reviews_unanswered > 0`, `rereview_pending` when it is true, and `security_review_<value>` when the value is `pending` or `unobservable`, in that order. Update the docstring (it says a run that halts at the cap never reaches the decision) and the comments of the three `FinalEvidence` fields so they say these facts never hold and only name what is missing.

Acceptance criteria:
- With evidence that is clean except `reviews_unanswered=1`, `rereview_pending=True` and `security_review="unobservable"`, the answer is `RELEASE` with reason `final`, cause `final` and `notes` equal to `("review_unanswered", "rereview_pending", "security_review_unobservable")`.
- A `None` required fact and a `security_review` outside its four values still hold with `<field>_unknown`, in the same order as before.
- `threads_blocking`, `threads_unanswered`, `pushes_unconfirmed`, `head_mismatch` and the guard rows give the same answers as before; `scripts/set-draft-state.sh` and `FinalEvidence` are not changed.
- The callers that run this decision, `final` in `tests/pr_submit/test_merge_guard.py` and `final_release` and `_ready_call` in `tests/pr_submit/test_merge_guard_scenarios.py`, are updated by Tasks 3 and 4.

## Task 2: Add `last_codex_reviewed_head` beside `codex_security_review`

In `src/superclaude/pr_submit/reviewers.py`, move the marker loop of `codex_security_review` (lines 217 to 257) into one private helper that returns the full head SHA of every completed `codex-security-review:v1` marker of a Codex-authored comment, in comment order. `codex_security_review` answers `answered` when the head it checks is in that list and `unobservable` otherwise, with the same results as today for every input (a payload that is not a dict, no Codex identity, an unusable head, a malformed or duplicate marker, another author). Add `last_codex_reviewed_head(payload, contract)` that returns the last entry of the list or `None`. Add a one-line `shortcut:` comment that comment order stands for time order and a marker timestamp is the upgrade. Export the new function in `src/superclaude/pr_submit/__init__.py` (the import list and `__all__`, next to `codex_security_review`).

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_codex_security_review.py` passes unchanged, so `codex_security_review` and its caller `fresh_poll_evidence` (reviewers.py line 288) behave as before.
- `from superclaude.pr_submit import last_codex_reviewed_head` works, and the function returns `None` when no completed marker exists.

## Phase 2: Tests follow the decision

## Task 3: Update `tests/pr_submit/test_merge_guard.py` and add the four decision tests

Depends on: Task 1

In `tests/pr_submit/test_merge_guard.py`: delete the cases that pin the removed holds, which are `row_11_review_pending` and `row_12_rereview_pending` of `FINAL_ROW_CASES` (about lines 1271 to 1280), the rows for `reviews_unanswered`, `security_review` `pending` and `unobservable`, and `rereview_pending` in `test_final_release_each_failing_value_holds` (line 1343), and `test_final_release_security_streams_note_their_value` (line 1360), which the second new test replaces. Delete `test_final_release_has_no_round_input_so_a_clean_last_round_releases` (line 1451), which the first new test replaces. Add exactly four small tests, using the existing `final`, `run_guard`, `clean_evidence` and `check` helpers, one per behaviour of the issue: a run at the round cap (`run_guard(round_counter=6, max_rounds=6)`) with `reviews_unanswered=1`, `rereview_pending=True` and `threads_blocking=0` (only Low, unverified or out-of-lines findings are left) [F6] releases and names both reviews in `notes`; a `security_review` of `pending` or `unobservable` releases and names `security_review_<value>`; evidence for a finding outside the pull request's changed lines that has its reply and resolve (`threads_blocking=0`, `threads_unanswered=0`, the shape the run log gives after the reply and resolve of the out-of-lines rule) releases; a verified Medium-or-higher finding on the pull request's own lines that was neither fixed nor answered (`threads_blocking=1`) holds with `threads_blocking`.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard.py` passes, and each of the four new tests fails if the behaviour it names is reverted (the first two against the old holds, the last against a release at `threads_blocking=1`).
- No other new test is added to this file, and none pins prose.

## Task 4: Update the scenario tests that expected a held draft for an unanswered review

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py`, change the assertions that expect `(A.HOLD, "review_pending")` so they expect the new answer: `RELEASE` with the matching note. The places are about lines 1398, 2046 to 2047, 2111 to 2112, 2120, 2441, 2644, 2717 and 2746. Where a test name or comment says the draft is held because a review is unanswered (`test_no_reviewer_responding_ends_augment_no_response_with_the_draft_held`, `test_no_run_ends_clean_with_a_failed_ready_or_an_unanswered_review`, `test_missing_incomplete_or_other_commit_security_evidence_holds`, `test_security_review_is_absent_without_codex_and_unobservable_with_it`), fix the name and the comment so they say what the test now proves. Keep the checks that a failed ready call and the other holds (`threads_blocking`, `redraft_without_progress`) still hold. Delete a scenario only if its sole point was the removed hold. Add no new scenario.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py` passes, with no assertion left that expects a hold for `review_pending` or `rereview_pending` and none that mentions the removed `security_review_<value>` hold.
- `test_a_security_thread_posted_after_the_code_review_holds_an_answered_release` (line 2134) and the other tests of `threads_unanswered` still pass unchanged.

## Task 5: Add one test of `last_codex_reviewed_head`

Depends on: Task 2

In `tests/pr_submit/test_codex_security_review.py`, add one small test using the file's `comment`, `completed` and `payload` helpers: a payload with a completed marker of an older head and then a completed marker of a later head returns the later head, a payload whose only marker is `in_progress` or whose author is not Codex returns `None`.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_codex_security_review.py` passes with the one added test, and the test fails if the function returns the first marker instead of the last.

## Phase 3: Skill text says the new steps

## Task 6: Rewrite the Final release steps in `refs/merge-guard.md`

Depends on: Task 1, Task 2

In `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, change only these places, in plain English and without restating the code verb by verb. Lines 179 to 185 (the entry of the Final release): it is entered whenever the run has reached the CI wait with CI clean on the newest commit and the Wave 8a `mergeable` re-read not conflicting, whatever the review end was (clean, report-only, the round cap, no review response); the ends that never reach a clean CI (a human halt, a timeout, a halt before the push, a proposed-only run, a conflict, failing CI) still leave the draft held. Step 1 (disposition replies, lines 187 to 193): a verified Medium-or-higher finding that was not fixed and is about lines the pull request did not change (the session decides this at this step by comparing the thread's path, its line and the code its body points at with the added or changed lines of the PR diff; unchanged context lines inside a hunk are not changed lines; `in_diff` is not used, because nothing sets it for a thread) [F2] gets a reply naming its path and line and an issue that tracks it (an existing one found with `gh issue list --repo "$REPO" --search`, else one filed with `/sc:issue --create`), and is then resolved like any other answered thread, so it does not hold (a finding the router lowered for being out of lines counts at the lowered tier, one down, or Low for architecture, layering and coupling findings, and a Low finding is report-only) [F2]; one on the pull request's own changed lines stays open and holds, also at the round cap, so a cap or a missing review releases only when every finding left is Low, unverified or out of lines [F6], and the run prints one line: `Held: a verified <severity> finding on this PR's own lines was neither fixed nor answered: <thread link>`. Evidence table: the `security_review` row (line 204) says to repeat the fresh poll every `--poll-interval` until the value is `answered` or `--timeout` seconds have passed since the evidence step began (the review deadline of the attended poll loop; no new timer or option), and that a value other than `answered` at the deadline does not hold; delete the sentences "so a missing, incomplete or other-commit marker, or a security review still running at that moment, holds the release" and "There is no bounded wait"; add to the `reviews_unanswered` and `rereview_pending` rows that they never hold and are named in the note. Decide table: take `review_pending` and `rereview_pending` out of the `HOLD` reason list (line 216); in the `RELEASE` row say that the answer's `notes` name each missing review, and that the session then prints them as `reviews_missing`, adds the last commit Codex did review (`last_codex_reviewed_head(payload, contract)` of the fresh poll, or `none`) when the security review is missing, and posts one pull request comment with `gh pr comment <N> --repo "$REPO" --body "<the same in plain words>"`; with no notes nothing is printed or posted. Exit report table (lines 315 to 327): add one row, a confirmed ready at the round cap or after no review response keeps that run's status (`terminal_max_rounds` or `terminal_augment_no_response`) and leaves the PR Ready; the post-ready window then keeps that status instead of sending `clean` [F1]. Post-ready window (lines 237 to 260): a stream the final decision named as missing is dropped from the in-scope list of step 2, so it cannot end the window `pending` and re-draft; a window finding outside the changed lines (decided as in Step 1) gets the Step 1 reply and does not count for step 5, so it cannot give `findings_capped`; a re-draft at the cap is final, since a second release needs a non-sync push and the next decision holds `redraft_without_progress` [F1]. Probe bullet (line 415 to 417): a change of the vendor's marker format now makes the final decision name the security review as missing, not hold.

Acceptance criteria:
- The file no longer says that the round cap, no review response or a missing security review holds the draft, and no longer says "There is no bounded wait".
- `reviews_missing`, `last_codex_reviewed_head`, `--poll-interval` and `--timeout` are named in the Final release steps, and no new timer, flag or script is introduced.
- `grep -n 'src/superclaude' src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` shows no new hit, and the text has no em or en dash.

## Task 7: Update the held ends in `SKILL.md`

Depends on: Task 6

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: add one row `reviews_missing` to the result field table next to `final_head_reviewed` (line 285): the reviews the final decision released without (`review_unanswered`, `rereview_pending`, `security_review_pending`, `security_review_unobservable`) and, for a missing security review, the last commit Codex reviewed, or `none`. In the Wave 8b bullet (line 344): it is entered when CI is clean on the newest commit and the `mergeable` re-read is not conflicting, after any review end that arms the CI wait (clean, report-only, round cap, no review response); delete "every other exit leaves the PR held as a draft" and say that an end that never reaches a clean CI leaves it held. In the Wave 8 bullet (line 341), where it says that after `HALT_MAX_ROUNDS` or `TERMINAL_AUGMENT_NO_RESPONSE` the terminal status is left unchanged and CI clean is reported, add that at L3 with the guard on Wave 8b still runs and may mark the PR ready, and the status stays.

Acceptance criteria:
- Wave 8, Wave 8b and the result table agree with `refs/merge-guard.md` on which ends reach the final release and on the name `reviews_missing`.
- The L0 to L2 behaviour, `--frozen-head` (never toggles the draft, line 377) and the Wave 8a rules are not changed.
- The text has no em or en dash and adds no `src/superclaude/...` read path.

## Phase 4: Pinned tests, docs and the finish

## Task 8: Remove the prose pins this change breaks in `test_merge_guard_protocol.py`

Depends on: Task 6, Task 7

In `tests/pr_submit/test_merge_guard_protocol.py`, delete only what the new text makes false and add nothing: the phrase `"There is no bounded wait"` in `test_the_security_review_row_names_its_four_values_and_holds_any_other` (line 245); the `"review_pending"` and `"rereview_pending"` entries of the reason list in `test_every_reason_the_ref_names_is_returned_by_the_module` (lines 349 to 350), which the module no longer returns; and the assertion `"every other exit leaves the PR held as a draft" in final` (line 824), together with any other assertion on text Tasks 6 and 7 removed (find them by running the file).

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_protocol.py` passes, and no new prose assertion was added.

## Task 9: Fix the two docs, add the changelog entry and run the gates

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

In `docs/developer-guide/pr-submit-merge-guard.md`: line 55 (a run that halts at the cap never reaches the decision; it is entered only on the path that would send `clean`), the order list at lines 63 and 64 (remove "unanswered reviews", the `security_review` hold and "a pending re-review" from the holds, say they become notes on `RELEASE`) and the `FinalEvidence.security_review` paragraph (`pending` and `unobservable` no longer hold). In `docs/user-guide/flags.md` line 235, change "every other exit leaves it a draft" to say that it is left a draft only when the run never reaches a clean CI, or a verified finding on the pull request's own lines is neither fixed nor answered. In `CHANGELOG.md` under `[Unreleased]` add one heading `### Fixed: /sc:pr-submit no longer leaves a pull request as a draft forever (issue 1549)` with two or three plain bullets: the ends that now mark it ready and name the missing review, the security review wait that uses the existing deadline, and the out-of-lines finding that gets a reply and an issue. Then run `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check src/ tests/` and `uv run pytest tests/pr_submit -q`, and count the lines added and removed, code and tests apart (`git diff --stat origin/integration`), for the pull request body.

Acceptance criteria:
- `make verify-sync`, `make lint`, the format check and `uv run pytest tests/pr_submit -q` pass, and no `.claude/` path other than `.claude/settings.json` is staged.
- The three doc and changelog texts say the same as `refs/merge-guard.md`, the new `CHANGELOG.md` heading starts with `Fixed:`, and none of the three has an em or en dash.
- The line counts (code and tests apart) are recorded in `./artifacts/size.md` of this package for the pull request body.
