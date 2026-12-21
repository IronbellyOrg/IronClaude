---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261221-003117
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Stop /sc:pr-submit repair pushes to merged, closed or branch-less pull requests (issue 1153)

Source: ./source.md
Goal: Before every remediation push of /sc:pr-submit (the Wave 6 fix push, the Branch B crash re-drive, the Wave 8 CI repair push and the Tier 1 sync and Tier 2 merge push), whatever --merge-guard says, a pure check requires the pull request state to be OPEN and the head branch to exist on origin, and otherwise the run halts with the existing code pr_not_open, pushes nothing and writes no push record (REQ-1153001); a test with a merged pull request and a deleted branch proves the halt in draft and off guard modes (REQ-1153002) (R2:M3).

## Constraints

- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.

## Phase 1: Pure decision core

## Task 1: Add the pure helper pr_open_ok with its pure tests

Edit src/superclaude/pr_submit/fsm.py: add the function pr_open_ok(state, head_branch, remote_refs) after pr_head_ok (which ends at line 689), reusing the existing _SHA40 and _BAD_BRANCH_NAMES (lines 634-635). It returns True only when state is a str whose stripped value equals OPEN, head_branch is a str that is not empty, null or HEAD, remote_refs is a str, and some line of remote_refs splits on the tab into exactly two parts, the first a full 40-hex commit id and the second exactly equal to refs/heads/ plus head_branch. It compares by equality, never by pattern, and fails closed on every other input. Its text, docstring and comments contain no gh or git word. Add the matching pure tests to tests/pr_submit/test_pre_pr_checks.py (add pr_open_ok to its import of superclaude.pr_submit.fsm at lines 19-27), including fixtures built from the captured live values in .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/live-merged-pr-observation.txt and repro/ls-remote-measure.txt.

Acceptance criteria:
- pr_open_ok returns True for state OPEN (also OPEN followed by a newline) with a real branch and the line of a 40-hex commit id, a tab and refs/heads/ plus the branch, and returns True when that exact line appears among decoy lines
- pr_open_ok returns False for the states MERGED, CLOSED, open, an empty string, None, null, True and 1, and for unusable output: an empty string, None, a lone newline, a line for the branch with a suffix, the decoy refs/heads/refs/heads/branch, a refs/tags line, a bare branch name, a 7-character commit id, a space in place of the tab, and a fatal message
- Branch names containing + ( ) . $ { } and | are compared by equality, a line for a different branch never matches, and the names empty, null and HEAD and the Python value None never give True even when a matching line exists, while the string "None" is a legal branch name and is accepted (R2:M7)
- The live fixtures hold: for pull request 1556 (branch clayphi/issue-1472, commit id 8337fa9dfd3185eac3330c16965f4744154787b5, empty branch read) pr_head_ok is True and pr_open_ok with state MERGED is False; for pull request 1559 the captured line 2e6168b6e4f57fd6d38984107818c1daf8d3d500 tab refs/heads/ironbelly/ember-seat-5c with state MERGED is False; the measured decoy line 5ad93b4daf6b25ba82a3123f351acf2f8901d3f0 tab refs/heads/refs/heads/fix/x with state OPEN and branch fix/x is False; each fixture comment names its capture file and run time
- tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens still passes, so fsm.py holds no gh or git word, and tests/pr_submit/test_pre_pr_checks.py passes

## Task 2: Add pr_not_open to HALT_REASONS

Depends on: Task 1

Edit src/superclaude/pr_submit/conflicts.py: add the string pr_not_open to the frozenset HALT_REASONS (lines 151-178), whose comment says it lists every reason written to terminal_halted by a conflict path; the sync push now writes it at step 10(d). Add one test to tests/pr_submit/test_pre_pr_checks.py (add HALT_REASONS and REPORT_REASONS to its import from superclaude.pr_submit.conflicts), asserting that pr_not_open is in HALT_REASONS and not in REPORT_REASONS; the overlap test at lines 1304-1314 of tests/pr_submit/test_conflicts_core.py stays untouched.

Acceptance criteria:
- HALT_REASONS in src/superclaude/pr_submit/conflicts.py contains pr_not_open and REPORT_REASONS does not
- The existing test test_report_and_halt_reasons_overlap_in_exactly_eight in tests/pr_submit/test_conflicts_core.py is not edited and still passes, so the overlap stays at eight reasons
- The new membership test in tests/pr_submit/test_pre_pr_checks.py passes and tests/pr_submit/test_pre_pr_checks.py passes

## Phase 2: Open check on the Wave 6, CI and re-drive pushes

## Task 3: Add the Wave 6 open check bullet to SKILL.md

Depends on: Task 1

Edit src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line directly after the line that starts with the Wave 6 L3 only heading (line 338) and before the Wave 6 merge guard bullet or the Wave 6b bullet that follows, titled for example Wave 6 open check (L3 only; runs with the draft guard on or off), whose title and body contain none of merge-guard, merge_guard or merge guard. The bullet states that it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with git ls-remote origin "refs/heads/$HEAD_BRANCH" (git -C "$WT" ls-remote origin "refs/heads/$HEAD_BRANCH" under --worktree) (R2:M4), using neither the heads option nor the exit-code option; it requires superclaude.pr_submit.fsm.pr_open_ok(state, HEAD_BRANCH, output) and counts a failed or empty read as False; on False it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record and tells the operator that the pull request is not open or its branch is gone, that nothing was pushed and that the cycle fixes are in the named local commit; a zero-edit cycle skips it like the parent check. Add one row for pr_not_open to the Error Handling table (it starts at line 384) without the text gh pr or git push. Add two tests: a whole-line classification key for the new bullet and for every other new line that matches the write-verb pattern (R2:M5) in WRITE_VERB_CLASSIFICATION of tests/skills/test_worker_contract.py (verb gh pr, category never-worker, with the standard pr-submit reason used by its neighbours), and static pins for the bullet in tests/pr_submit/test_static_grep.py.

Acceptance criteria:
- The new bullet is the only line starting with its title, sits after the Wave 6 L3 only line and before the Wave 6b line, contains pr_open_ok(, --json state -q .state, ls-remote origin "refs/heads/$HEAD_BRANCH", pr_not_open, before push_decision, Wave 8, Branch B, zero-edit, git -C "$WT", the local commit marker and --repo "$REPO", and contains none of --heads, --exit-code, merge-guard, merge_guard, merge guard, src/superclaude, git push, git add, git commit, git merge, gh api or the phrase the fixes are still in your working tree
- The Wave 6 line itself is byte-identical: tests/pr_submit/test_merge_guard_protocol.py (including the tests at lines 849-857 and 652-666) and tests/pr_submit/test_static_grep.py pass, and the new key makes tests/skills/test_worker_contract.py pass with no unclassified or stale key
- The Error Handling table of SKILL.md has a pr_not_open row naming the three causes (not OPEN, unreadable state, head branch not on origin) and the stop with nothing pushed (REQ-1153001, R2:M3)
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338

## Phase 3: Open check on the sync push, text and mirror

## Task 4: Add step 10(d) to the conflict publication reference

Depends on: Task 1, Task 2

Edit src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add the step 10(d) Open check after step 10(c) (which ends at line 177) and before the paragraph that starts Every step 10 failure (line 179), with the same two reads in a fenced block (gh pr view <N> --repo "$REPO" --json state -q .state and git ls-remote origin "refs/heads/<HEAD_BRANCH>"; the fence holds exactly these two plain command lines, no comment and no mention of push) (R2:M4), the helper pr_open_ok, the failure code pr_not_open preceded by the sync_concluded halted record that line 284 requires, and the local merge commit named, and a statement that a Branch B re-drive of kind merge, sync or ci runs this open check before its push (R2:M6); add a pr_not_open row to the halt reason table next to sync_base_moved (line 304); change the wording three deltas head, parent, base ancestry at line 156 to name four deltas: head, parent, base ancestry and, as the fourth, the open check (R2:M7). Leave step 10(a) and its sync_head_mismatch code unchanged. Add a whole-line classification key for the new state read line and for every other new line that matches the write-verb pattern (R2:M5) to WRITE_VERB_CLASSIFICATION in tests/skills/test_worker_contract.py (verb gh pr, category never-worker), and create tests/pr_submit/test_pr_open_check.py holding the static pins for step 10(d).

Acceptance criteria:
- Step 10(d) lies between the --is-ancestor read of step 10(c) and the sentence The deterministic core DECIDES, so the order pinned at tests/pr_submit/test_conflict_sync_protocol.py lines 165-170 still holds, and its fenced block holds exactly the two reads, gh pr view and git ls-remote, as plain command lines (R2:M4) while the file contains none of git config, git worktree, git rebase or git stash (lines 629-645 of that test file) (REQ-1153001, R2:M3)
- The reason table has a pr_not_open row that says it is raised at step 10(d) with the same code as the Wave 6 check and is not renamed with a sync prefix, and the wording at line 156 names four deltas
- The existing key for the step 10(a) read at tests/skills/test_worker_contract.py lines 3536-3543 stays valid, the new key is present, and tests/skills/test_worker_contract.py, tests/pr_submit/test_conflict_sync_protocol.py, tests/pr_submit/test_conflict_e2e.py and tests/pr_submit/test_pr_open_check.py (R1:R1) pass
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156

## Task 5: Align the guard reference, the state machine text and the developer page

Depends on: Task 3, Task 4

Edit three texts: src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md section 3 gets one sentence saying that the same open check runs without the guard through the Wave 6 open check of SKILL.md, keeping the tokens OPEN, pr_not_open, before push_decision and disabled that tests/pr_submit/test_merge_guard_protocol.py lines 172-177 pin; src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md gets one sentence after the pre-push exception paragraph (it ends at line 220) saying that the open check appends terminal_halted with reason pr_not_open and writes no push_decision record, using no gh or git word; docs/developer-guide/pr-submit-merge-guard.md gets one sentence under the heading When the guard acts saying that mode_off does not disable the universal open check. Then run make sync-dev so the project mirror copies the edited skill files and make verify-sync so it reports agreement.

Acceptance criteria:
- The three sentences are present and name the Wave 6 open check and step 10(d) of the conflict publication reference where relevant
- tests/pr_submit/test_merge_guard_protocol.py and tests/pr_submit/test_static_grep.py pass, so refs/state-machine.md still holds no gh or git word and the pinned tokens of refs/merge-guard.md are intact
- make verify-sync reports that src and the project mirror agree, and no file of the mirror folder is staged
- tests/skills/test_worker_contract.py passes, with a key for every new line of refs/merge-guard.md that matches the write-verb pattern (R2:M5)

## Phase 4: Behaviour tests at the boundary

## Task 6: Add the open check step to the scenario driver and its scenario tests

Depends on: Task 1

Edit tests/pr_submit/test_merge_guard_scenarios.py: give Guarded.__init__ (lines 58-70) a branch_present keyword (default True) and add a method open_check that does not read self.active, reads the state through the fake gh (pr view with the json state field, state None on a nonzero exit), builds the printed branch line from HEAD and BRANCH when branch_present is true, and on pr_open_ok False appends terminal_halted with reason pr_not_open plus pr_state and remote_branch and returns False. Leave pre_push unchanged. Add the scenario tests: a merged pull request with a deleted branch in the DRAFT and OFF guard modes at ordinal 3; the matrix of OPEN with the branch present (passes) and OPEN with the branch absent, CLOSED with the branch present, MERGED with the branch present and CLOSED with the branch absent (all halt) in both modes; a failed state read through the fake gh fail_view flag; and a crash re-drive whose pull request turns MERGED after push_start.

Acceptance criteria:
- With a MERGED pull request and a deleted branch, in both the DRAFT and OFF modes, pr_head_ok is True, open_check returns False, the only terminal_halted event has reason pr_not_open with pr_state MERGED and remote_branch False, and the run log holds no push_decision, push_initiated or push_completed event; in OFF mode run.script_calls is empty (REQ-1153002, R2:M3)
- The matrix and failed-read scenarios behave as listed (only OPEN with the branch present passes; a failed state read halts with pr_state None), and the re-drive scenario halts with no push_completed event
- The existing off-mode tests at lines 884, 892 and 2468-2478 and the whole of tests/pr_submit/test_merge_guard_scenarios.py pass unchanged, and the new tests do not assert an empty fake gh call list

## Task 7: Replay the open check against a real local origin and pin every consumer

Depends on: Task 1, Task 3, Task 4

Append to tests/pr_submit/test_pr_open_check.py (created by Task 4) tests using make_repos from tests/pr_submit/test_conflict_scripts.py (defined at line 161) and its env, with git called through subprocess against a local bare origin and a stub for the state read. Tests: the exact branch present gives its line and pr_open_ok True, and after the branch is deleted on origin the printed output is empty and pr_open_ok is False; a decoy refs/heads/refs/heads/branch pushed after the deletion prints the decoy line and pr_open_ok stays False while the exit status of the exit-code form is 0 (the negative witness for an exit-status design); an unreachable origin (the origin directory removed) gives a nonzero return, empty output and False; a replay of the written protocol for a MERGED pull request whose branch was deleted, in which the old guard alone (pr_head_ok) lets the push proceed and the push into the local bare origin recreates the deleted branch, while the new check stops before the push and the branch stays absent on origin (the fix-reverted and fix-applied pair); and a parametrized static test over the four consumers (Wave 6 fix push, CI repair push, Branch B re-drive, Tier 1 sync and Tier 2 merge push) asserting that the new SKILL.md bullet names the first three and step 10(d) of the conflict publication reference covers the fourth and states that a re-drive of kind merge, sync or ci runs the open check before its push (R2:M6), each ending in the stop terminal_halted with reason pr_not_open.

Acceptance criteria:
- All the real-origin tests pass using only a temporary local bare repository, with no network access, no push to any real remote and no read of a real pull request
- The replay shows the fix-reverted result (the old guard alone passes and the deleted branch is recreated on the local origin) and the fix-applied result (the push is not made and the branch stays absent), which are the negative and positive witnesses the Pipeline Hardening block asks for (REQ-1153002, R2:M3)
- The consumer test fails if the new bullet stops naming the Wave 6 push, the CI repair push or the Branch B re-drive, or if step 10(d) is removed or stops naming the re-drive of kind merge, sync or ci (R2:M6)
- tests/pr_submit passes as a whole, and tests/skills/test_post_release_resolve.py still passes
- make lint exits 0, so no new lint or type error is introduced (R2:M2)

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure - spec 5.4 L411.)

- Blocker HC1 is delivered by Task 7 (the replay against a real local origin with the fix-reverted and fix-applied pair and the decoy witness)
- Blocker HC3 is delivered by Tasks 1, 6 and 7 (positive, sibling-negative and mixed fixtures and the per-consumer stop assertions)
- Blocker HC5 needs a review of the finished change by a reviewer that did not write it; this plan does not clear it by itself
