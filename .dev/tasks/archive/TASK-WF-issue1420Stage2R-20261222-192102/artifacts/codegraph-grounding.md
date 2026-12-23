# Codegraph grounding for TASK-WF-issue1420Stage2R-20261222-192102

This package is the regeneration of the plan TASK-WF-issue1420Stage2R-20261222-183103 (route regenerate after its first review). The readiness check is made once per run; it is carried over from that run's record, not repeated.

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-22T18:35:55Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- degraded tokens: none. A graph row is a lead only; every name in the plan was also read in the file with Read or Grep.

## Resolved symbols

Read in `scripts/ci_selection.py` for this regeneration (line numbers re-read on 2026-12-22): `inventory` (109), `load_timings` (320), `moved_files` (331), `file_seconds` (345), `partition` (356), `assignment_hash` (376), `_cmd_partition` (382), `_is_path_lane` (547), `lane_files` (557), `row_covers` (564), `approves` (577), `check_plan` (594), `check_job` (638), `check_summary` (722), `check_compare` (845, returns a list of problems today), `_cmd_check` (907), `lane_words` (1006), `_cmd_lane` (1029), `PENDING_WORD` (1051), `build_parser` (1573). Other symbols as in the archived plan's grounding file. New in the plan, not yet existing: `shard_bins` and `shard_assignment` (Task 5), the `--expected` option of `check --phase compare` (Task 7) and the lane keys `sharded`, `shard` and `group` (Task 4).

## Dependents

- `partition` (function): callers `_cmd_partition` (:382) and, after Task 5, `shard_bins`; the existing tests at tests/ci_support/test_selection_partition.py:146-171 call the command with an explicit count, which Task 6 keeps working.
- `check_compare`: one caller `_cmd_check` (:907); its return changes from a list to `(problems, notes)` in Task 7, so the tests of tests/ci_support/test_selection_check.py (compare tests around lines 522-546) are updated in the same task.
- `lane_files`: callers `check_plan` and `check_job`; both take the assignment in Task 5.
- Every step of `.github/workflows/test.yml` that runs `scripts/ci_selection.py check` must end with the baseline conditional (tests/identity/test_workflow_aggregators.py:184-190); Task 8 gives the plan check its own step.
- The display names "Test on Python 3.10" and "Test Summary": tests/identity/conftest.py:18, tests/identity/test_staging_parity.py:292 and :334, tests/identity/test_workflow_aggregators.py:68-72, scripts/staging_parity.py:611-628 and :698-704 (job names of the whole Tests workflow are compared between two heads).
- The draft file is read by tests/identity/test_reading_a_not_wired.py and tests/docs/test_test_suite_and_ci_page.py; the first four steps of `test` are compared with the trial workflow in tests/identity/test_ci_trial_workflow.py:27-35.

## Pre-check

Checked on 2026-12-22 against this checkout before the reflect call: every file a task names exists (see the archived plan's list; unchanged) and every existing symbol a task names resolves at the lines above. Dependents not named by a task: none found. Count: 13 tasks, 0 unresolved names.
