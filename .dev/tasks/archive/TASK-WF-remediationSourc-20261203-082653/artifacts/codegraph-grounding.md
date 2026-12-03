# Codegraph grounding (plan TASK-WF-remediationSourc-20261203-082653)

## Run state

- index_state: unknown (not checked: no codegraph lookup tool and no MCP status tool were listed in this session; the codegraph server disconnected earlier in the run)
- checked_at: 2026-12-03T08:26:53Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1120
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1120
- access: none (CLI 1.6.2 exists at /opt/codegraph/v1.6.2/bin/codegraph; the CLI transport applies only in the status-only branch)
- tokens: graph:unlisted
- floor used: Grep and Read for every lookup below (normal evidence, never a stop)

## Resolved symbols

- files_held at src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:150
- files_merged at src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:156
- same_sets at src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:165
- retry branch (ncommits above 1) at src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:189-198
- reopen_guard at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:376; the comparison to change is line 387; the same shorter text at line 360 is scan_marker and stays
- plugin mirror copies at plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh and settle.sh with the same line numbers
- tests: tests/skills/test_closeout_protocol.py (BRANCH_LANDED at line 37, SETTLE at line 38, _check_git_calls at 764, test_truth_rebase_merge_needs_the_second_try at 862, squash and merge_commit helpers near 626-655, add_pr near 673); mirror byte test in tests/commands/test_closeout_command.py around 135-152

## Dependents

Read at the cited lines; leads only (Grep fallback, none call-site verified by codegraph):

- files_held is called by same_sets at branch-landed.sh:167
- files_merged is called by same_sets at branch-landed.sh:168
- same_sets is called at branch-landed.sh:183 (first try, K=1) and :191 (retry, K=ncommits)
- reopen_guard is called at settle.sh:829 after a counting done marker is found
- MARK_AT is read only at settle.sh:387 (assigned at :360)
- match= is read by settle.sh (set_match accepts same, differs, unchecked; the differs gates at 799-802, 876-880, 948, 1118, 1211) and by scripts/worktree_cleanup.py:1375-1382 which reads only the first word of the line
- The closeout tests run both scripts as processes and do not name these functions

## Pre-check

Read-only, Grep and shell floor (no codegraph; token graph:unlisted), 2026-12-03T08:28Z:

- Files named by the tasks all exist: the two src scripts, the two plugin copies, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py.
- Symbols and tests named by the tasks resolve: test_truth_rebase_merge_needs_the_second_try, test_truth_merge_commit_is_same_with_one_try, test_rerun_after_a_reopen_stops_and_writes_nothing, test_the_latest_counting_marker_is_the_one_the_guard_uses, test_truth_script_source_has_no_ancestry_and_no_python, the helpers squash, merge_commit, rebase_merge, pr_branch, _check_git_calls, _merged_state, and the constants CLOSED_EVENT and REOPENED_EVENT.
- make targets lint (Makefile:48), sync-dev (Makefile:109) and verify-sync (Makefile:166) exist; a byte-copy mirror test exists in tests/commands/test_closeout_command.py.
- Doc lines 279, 282, 284, 296 and 332 hold the sentences the tasks say they hold. settle.sh line 360 and line 387 hold the text Task 6 describes.
- Pull request numbers already used by pr_branch( in the truth tests: 41 to 51 (Task 2 tells the implementer to pick unused numbers).
- Dependents of the touched symbols that no task names: none found (same_sets, files_held, files_merged and reopen_guard are called only from the two scripts; match= is read by settle.sh, which Task 5 and Task 6 leave unchanged, and by scripts/worktree_cleanup.py, which reads only the first word of the line).
- Count: 8 tasks checked, 0 unresolved references, 0 unnamed dependents.
