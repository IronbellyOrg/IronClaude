# Remediation: Troubleshoot Report for issue 1120 (closeout file-set retry and same-second reopen)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/REPORT.md

## Summary

Closeout compares the files a pull request held with the files its merge changed. When that comparison differs on a multi-commit pull request, branch-landed.sh retries by adding up the file lists of the newest K commits on the base branch, whatever the merge kind. A squash or two-parent merge that lost a file is then falsely called same (the added-up commits are unrelated base commits that can cover the lost file), and a correct rebase that adds then deletes a file is falsely called differs. Separately, the reopen guard in settle.sh ignores a reopen stamped in the same second as the marker note, so the real script closes the issue instead of escalating with why=reopened. Both causes were reproduced by captured runs: the first with the same git commands in scratch repositories, the second against the real settle.sh with the test suite's fake gh. The fix is local to two scripts, their plugin mirror, one design doc and the closeout tests. The existing rule stays: differing file sets escalate with why=merge_differs and write nothing. Out of scope (stated by the issue): the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions.

How the fix works, in plain bullets:

- In branch-landed.sh, files_merged K becomes one net call: git diff-tree -r --no-renames --name-only "${merge}~$1" "$merge" with the same redirections as today (stdin from /dev/null, stderr discarded, failure returns 1). For K=1 this is the same set as today because merge~1 is the first parent of the merge commit.
- Before the multi-commit retry (the branch that runs same_sets "$ncommits" when ncommits is above 1), a new helper proves that the K newest base commits are the pull request's own rebased commits. For every i from 0 to K-1 it reads the author time and subject of the commit with git diff-tree -s --no-renames --format='%at %s' for "${merge}~${i}" and for "${head}~${i}", each with stdin from /dev/null. A failed call returns 2 (match becomes unchecked, the existing handling). An empty or unequal pair returns 1 (match stays differs). Only when all K pairs are equal does the retry run same_sets "$ncommits". This uses only git diff-tree and git diff, needs no gh data and no separate parent check (a two-parent merge prints no identity line, so it fails the first pair).
- In settle.sh, line 387 only (the reopen guard) changes from [[ "$at" > "$MARK_AT" ]] to [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]. A literal >= is a bash syntax error inside [[ ]]. The same shorter text at line 360 (scan_marker, which keeps the latest counting marker) must NOT change.

## Files

- src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh: new net files_merged, the identity helper and the gated retry described above; update the comments of files_merged and the retry; the file text must not contain merge-base, --is-ancestor, branch --merged, rev-list, git log or python3, no em or en dash and no /home/ or /Users/ path; every git call keeps stdin from /dev/null and --no-renames; keep the file executable
- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: line 387 only, as described above
- plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh: byte copy of the edited source file, same mode
- plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: byte copy of the edited source file, same mode
- docs/designs/sc-closeout.md: line 279 (merged is the net change diff-tree of merge~K to merge), line 282 (the retry runs only when the K newest base commits carry the same author time and subject as the pull request's own newest K commits), line 284 and line 296 (the rebase row and the untested note), line 332 (a reopened time at or after the marker note escalates)
- tests/skills/test_closeout_protocol.py: the new tests and fixture helpers listed under Acceptance; the mirror byte-copy test in tests/commands/test_closeout_command.py must keep passing

## Acceptance

- Write the four failing-first regressions before touching the scripts and run them to see them fail on the current scripts, then pass after the fix. The first is test_truth_squash_that_lost_a_file_is_differs (a two-commit pull request, an earlier base commit that touches the file the squash lost; fails today with match=same). The second is test_truth_two_parent_merge_that_dropped_a_file_is_differs (same setup with a two-parent merge; fails today with match=same). The third is test_truth_rebase_that_adds_then_deletes_a_file_is_same (a rebase merge of a pull request that adds a file, edits another and deletes the first, with the base moved; fails today with match=differs). The fourth is an equal-timestamp reopen test (a counting done marker created at the same second as the reopened event; fails today because the close proceeds with how=closed_now instead of ISSUE escalated why=reopened note=already_there and no write).
- Add the fixture support the first two tests need: the squash and merge_commit helpers get a way to drop a named file from the merge result (merge with check off, then restore that path from the base and commit with today's message). Keep every existing caller working.
- Change test_truth_rebase_merge_needs_the_second_try: the diff-tree count for the three-commit rebase becomes 8 (one for the first try, two per commit for the identity check, one for the net comparison) and the diff call for merge~3...head stays. Do not pin other counts. test_truth_merge_commit_is_same_with_one_try keeps one diff-tree call.
- Add an equal-second squash case that must stay differs, where the squash subject equals the newest pull request commit subject but the author time differs, so the identity check is shown to be load-bearing.
- Add a retry case whose identity call fails (a pull request commit that cannot be read) and expect match=unchecked.
- Keep every existing closeout test passing, including the script-text test that forbids merge-base, rev-list, git log and python3 and the recorded-git-call check that allows only diff, diff-tree, fetch and remote.
- Run uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v, then make sync-dev and make verify-sync, then make lint. Never stage anything under .claude/ and never use git add -f on a .claude path.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-root-cause-analyst-hypothesis.md
- Fix variant check (captured): /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-variant.md
- Tie rule check (captured): /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-tie-rule.md
- Impact warning: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/impact/impact.md (degraded graph:unlisted; leads only: files_held 1 production caller, files_merged 1, same_sets 2, reopen_guard 1, all inside the two scripts)

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(HC0 was not run in this invocation, so applicability is unassessed. Downstream stages must not re-green a blocked or advisory closure, spec section 5.4 line 411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261203-082653 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261203-082653/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/reflect/pre-remediation-source-20261203083007/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
