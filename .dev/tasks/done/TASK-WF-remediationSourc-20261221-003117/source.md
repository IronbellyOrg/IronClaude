# Remediation: /sc:pr-submit pushes a remediation without checking that the pull request is still open (issue 1153)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md

## Summary

The only check that a pull request is still OPEN before a repair push lives in the draft-protection step of /sc:pr-submit, which runs only when --merge-guard draft is on. The general pre-push head guard reads the branch name and commit ids, which GitHub still returns for a merged pull request whose branch was deleted (observed on pull request 1556 of the fork), and nothing reads whether the head branch still exists on the remote. The conflict-sync push path repeats that guard and has no OPEN check even in draft mode. The fix is one small pure check beside pr_head_ok, fed by a fresh state read and the exact ls-remote line, run from one new always-loaded step before every push and from a matching step 10(d) in the sync path, reusing the existing stop code pr_not_open. Issue 1153 asks for two outcomes: before each remediation push the pull request state must be OPEN and the head branch must exist, otherwise stop with a clear code and push nothing; and a test with a merged pull request and a deleted branch halts before the push.

## Files

- src/superclaude/pr_submit/fsm.py: add the pure helper pr_open_ok(state, head_branch, remote_refs) after pr_head_ok; it returns True only when the stripped state equals OPEN, the head branch is a real name (not empty, null or HEAD), and some line of the printed ls-remote output splits on the tab into a full 40-hex commit id and a ref exactly equal to refs/heads/ plus the branch; it compares by equality, never by pattern; its text, docstring included, contains no gh or git word
- src/superclaude/pr_submit/conflicts.py: add pr_not_open to HALT_REASONS
- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md: add one new bullet on its own line right after the Wave 6 line, titled so that neither the title nor the body contains merge-guard, merge_guard or merge guard; it runs immediately before push_decision, after the head and parent checks, for the Wave 6 fix push, the Branch B crash re-drive and the Wave 8 CI repair push; it reads the PR state word with gh pr view <N> --repo "$REPO" --json state -q .state and the head branch with ls-remote origin "refs/heads/$HEAD_BRANCH" (with git -C "$WT" under --worktree), using neither the deprecated heads option nor the exit-code option; it requires pr_open_ok; on False or an unreadable read it appends terminal_halted with reason pr_not_open plus pr_state and remote_branch, pushes nothing, writes no push record and names the local commit; a zero-edit cycle skips it; also add one row to the Error Handling table
- src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md: add step 10(d) Open check after step 10(c) and before the paragraph that starts Every step 10 failure, with the same two reads in a fenced block, the same helper, failure pr_not_open preceded by the existing sync_concluded halted record, a pr_not_open row in the reason table next to sync_base_moved, and the three deltas wording at its start changed to four
- src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md: one sentence in section 3 saying the same check runs without the guard; keep the tokens OPEN, pr_not_open, before push_decision and disabled that tests pin
- src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md: one sentence after the pre-push exception paragraph saying the open check appends terminal_halted pr_not_open and writes no push_decision, using no gh or git word
- docs/developer-guide/pr-submit-merge-guard.md: one sentence under When the guard acts saying that mode_off does not disable the universal open check
- tests/skills/test_worker_contract.py: two new WRITE_VERB_CLASSIFICATION keys with verb gh pr and category never-worker, one for the whole new SKILL.md bullet and one for the state read line in conflict-mechanical.md
- tests/pr_submit/test_pre_pr_checks.py: pure tests for the helper, including fixtures with the captured live values of merged pull requests 1556 and 1559 and the measured decoy line
- tests/pr_submit/test_pr_open_check.py: new file using a real local bare origin (the make_repos helper of tests/pr_submit/test_conflict_scripts.py) and static pins on the new bullet and on step 10(d)
- tests/pr_submit/test_merge_guard_scenarios.py: add a branch_present keyword to the Guarded driver and a mode-independent open_check step; leave pre_push unchanged
- tests/pr_submit/test_static_grep.py: static pins for the new bullet and for step 10(d) where they fit that file

## Acceptance

- Before each remediation push (Wave 6 fix push, Branch B re-drive, Wave 8 CI repair push, Tier 1 sync and Tier 2 merge push), whatever --merge-guard says, the protocol requires the pull request state to be OPEN and the head branch to exist on origin; otherwise it stops with the existing code pr_not_open, pushes nothing and writes no push record (issue criterion REQ-1153001)
- A test with a merged pull request and a deleted branch halts before the push in both draft and off guard modes, with no push_decision, push_initiated or push_completed event, and in off mode with no set-draft-state.sh call (issue criterion REQ-1153002)
- The pure helper test shows that pr_head_ok is True for the merged pull request with a deleted branch while pr_open_ok is False, and that a decoy ref refs/heads/refs/heads/branch, a refs/tags line, a short commit id, a space instead of a tab, an empty read and a state of CLOSED, open, null or None are all False
- No sentence pinned by tests/pr_submit/test_merge_guard_protocol.py (lines 682-687 and 849-857) is edited, and the existing suites tests/pr_submit, tests/skills/test_worker_contract.py and tests/skills/test_post_release_resolve.py keep passing
- The helper and every new line of fsm.py and refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147), and every new gh command keeps --repo "$REPO"
- Run make sync-dev then make verify-sync; stage only src/ files, docs and tests, never anything under .claude/
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-quality-engineer-revised-hypothesis.md
- Candidate fixes and the measurement that chose the helper input: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/candidate-fixes.md
- Live observations: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/live-merged-pr-observation.txt and repro/live-state-word-observation.txt and repro/ls-remote-measure.txt in the same folder
- Impact report (index stale, counts are floors): /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/impact/impact.md
- Hardening closure and cards: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/hardening-closure.md
- Story: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/iterations/iteration-4/stories/1153.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure - spec 5.4 L411.)

The closure blockers are carried as work the plan must deliver, so that a later run can clear them:

- Blocker HC1 (runtime entrypoint): add a replay that reaches the real boundary, namely the written protocol run against a local bare origin and a stub gh, as the conflict end-to-end tests do, with a fix-reverted run showing that the merged-pull-request plus deleted-branch push is not stopped and a fix-applied run showing that it is, and the decoy-ref negative witness for the helper
- Blocker HC3 (unmask and sweep): add the positive, sibling-negative and mixed full-output fixtures for the helper with per-consumer stop assertions for the Wave 6 push, the CI push, the Branch B re-drive and the sync push
- Blocker HC5 (off-path review): obtain an independent review of the implemented change that did not write it, through the reflect pre and post gates of the plan route or a separate reviewer
- Out of scope, follow-up only: other readers of ls-remote output that take the first line without checking the ref name (release.sh lines 372, 460 and 492, promote.sh lines 411 to 415)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-234135 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-234135/)
- Review report: .dev/reflect/pre-remediationSourc-20261220234450/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261221-002610 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-002610/)
- Review report: .dev/reflect/pre-remediationSourc-20261220234450/re-review-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
