# Re-review card (repair 3, one re-review, reflect-reviewer agent, sonnet class, read-only)

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261201-003646/TASK-WF-designReport-20261201-003646.md`
Baseline: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/archive/TASK-WF-designReport-20261201-000734/TASK-WF-designReport-20261201-000734.md`
Diff used: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-4/diff-w.txt` (`diff -w baseline candidate`, 28 lines)
Scope: changed lines plus the prior blocking finding N-1. One reviewer, no calibration or adversarial merge (re-review per the remediation reference).

## Verdict: FAIL (2 Blocking open)

| id | status | evidence |
|---|---|---|
| N-1 | open | The repair added the tests listed before: test_issue_protocol.py:612-621, 667-694, 888, 891-895, 924-928 and 658-660 (diff-w lines 12, 16, 20, 22, 26, 28). Pins in four other places are still missing from the edit lists (F1 to F4). |
| N-2 | resolved | Plan line 35 now stores `status`, `first_tab` and `warnings` in the `worktree` object (diff-w line 8). |

## New findings
| id | claim | evidence | grade |
|---|---|---|---|
| F1 | The plan never mentions `tests/commands/test_issue_command.py`; two of its tests pin text that Task 14 rewrites in `commands/issue.md`. | test_issue_command.py:229 asserts `"the launched agent may" in will_not` (phrase at issue.md:101, a line Task 14 names); test_issue_command.py:235-236 asserts the claim row holds `launch-prompt.md`, `worktree.json` and `launch-result.json` (`launch-result.json` is at issue.md:84, also named by Task 14). The tests fail at the Task 14 checkpoint if the wording changes, and again at the Task 19 `uv run pytest` gate. The plan lists only test_issue_protocol.py and test_worker_contract.py (plan lines 180-224). | Blocking (Missing): Task 14 checkpoint and Task 19 gate |
| F2 | `test_st9_launch_result_file_is_documented_for_launched_and_failed` is not named in any edit list. | test_issue_protocol.py:604-609 requires that claim.md and SKILL.md each hold a line with `launch-result.json` that also contains `launched` and `failed`: claim.md:130 (inside the Wave 8 block Task 12 replaces) and SKILL.md:136 (a line Task 13 names). Rewriting either to the handoff wording breaks this test. | Blocking (Missing): Task 12 and Task 13 checkpoints |
| F3 | `test_pipeline_none_final_output_has_no_worktree_line_and_names_this_checkout` is not named. | test_issue_protocol.py:645 requires claim.md's `--pipeline none` Final output line (claim.md:155) to hold "No worktree created and no agent launched". Task 12 rewrites the Final output block; the plan says the `none` text keeps its meaning, so this test may survive, but it is not named as a guard. | Medium |
| F4 | The Task 12 edit list gives lines 927-928 but not 929-930. | test_issue_protocol.py:929-930 (needle "print no `Level:` line" on the claim.md:154 "Failed worktree or failed launch" line, which Task 12 rewrites); the acceptance text does say `none` prints no `Level:` line for a failed worktree. | Note |

Checked and clean: test_worker_contract.py:3632-3666, 3740 and 3269-3381 (no sign Task 15 or Tasks 12/13 rewrite those pinned lines); scope (the diff adds no file beyond tests and the plugin guard mirror); format (no checkbox or numbered lines, no `Depends on` change, no forward check).

Suggested fix (not applied, no further repair allowed in this run): name `tests/commands/test_issue_command.py` lines 229 and 235-236 in Task 14; name test_issue_protocol.py:604-609 in Tasks 12 and 13 and line 645 in Task 12.

finding_counts: blocking 2, label_high 0, medium 1, note 1
Self-reported confidence: 0.85 (pinned lines and the matching lines of claim.md, SKILL.md and issue.md were read; no test was run).
