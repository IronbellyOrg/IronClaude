# Codegraph grounding for TASK-WF-issue1420Stage2R-20261222-183103

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-22T18:35:55Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- status answer: 5802 files, 74354 nodes, 239102 edges, "Changes since index: 0 added, 0 modified, 0 removed"; no init or index build was running (`pgrep` printed nothing); `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset.
- degraded tokens: none. A graph row is a lead only; every name in the plan was also read in the file with Read or Grep.

## Resolved symbols

Read with Read (and listed by `codegraph_node` with `symbolsOnly`) in `scripts/ci_selection.py`: `inventory` (109), `load_ledger` (161), `validate_rows` (187), `moved_files` (331), `file_seconds` (345), `partition` (356), `assignment_hash` (376), `_cmd_partition` (382), `build_timings` (425), `_cmd_timings` (473), `_selection` (543), `_is_path_lane` (547), `lane_files` (557), `row_covers` (564), `row_covers_file` (571), `approves` (577), `check_plan` (594), `check_job` (638), `check_summary` (722), `check_compare` (845), `_cmd_check` (907), `lane_words` (1006), `_cmd_lane` (1029), `PENDING_WORD` (1051), `read_manifest` (1055), `load_run` (1261), `reading_result` (1319), `build_parser` (1573). In `tests/ci_support/lanes.py`: `_validate`, `load_lanes`, `exclusions`, `lane_names`, `expected_artifacts`, `marker_expression`, `fingerprint`. New in the plan, not yet existing: `shard_assignment` (Task 5) and the lane keys `sharded`, `shard` and `group` (Task 4).

## Dependents

Graph rows are `def-line` leads; the call sites were confirmed in the files read for the plan.

- `lane_files`: callers `check_plan` (scripts/ci_selection.py:594, call at line 599) and `check_job` (:638, call at line 647); total 2, nothing truncated. Task 5.
- `load_lanes`: 15 callers, of which the source callers are `_cmd_check` (:907, call at 916), `_cmd_lane` (:1029, call at 1033), `inventory` (:109, call at 117) and the loader helpers `expected_artifacts`, `lane_names`, `marker_expression`, `exclusions` in tests/ci_support/lanes.py; test callers `table` fixtures in tests/ci_support/test_selection_check.py:53 and tests/identity/test_workflow_aggregators.py:243, tests/ci_support/test_lanes.py, tests/ci_support/test_selection_lane.py. Tasks 4, 5, 6, 9.
- `check_summary`: one caller `_cmd_check` (:907). Task 7.
- `lane_words`: one caller `_cmd_lane` (:1029). Task 6.
- `expected_artifacts`: one caller, `test_expected_artifacts_for_each_event` (tests/ci_support/test_lanes.py:61). Task 4.
- Not graph-derived, read with Grep: the display names "Test on Python 3.10" and "Test Summary" are pinned by tests/identity/conftest.py:18, tests/identity/test_staging_parity.py:292 and :334, tests/identity/test_workflow_aggregators.py:68-72, tests/ci_support/test_selection_report.py:11-12 and scripts/ci_selection.py:1243-1244; the draft file is read by tests/identity/test_reading_a_not_wired.py and tests/docs/test_test_suite_and_ci_page.py; the first four steps of `test` are compared with the trial workflow in tests/identity/test_ci_trial_workflow.py:27-35.

## Pre-check

Checked on 2026-12-22 against this checkout before the reflect call: every file a task names exists (tests/ci_support/lanes.py, lanes.yaml, timings.json, trials/S-01.txt to S-10.txt, test_lanes.py, test_selection_check.py, test_selection_lane.py, test_selection_partition.py, test_trial_manifests.py, test_selection_trials.py, tests/identity/test_workflow_aggregators.py, test_reading_a_not_wired.py, test_ci_trial_workflow.py, test_staging_parity.py, conftest.py, tests/docs/test_test_suite_and_ci_page.py, docs/developer-guide/test-suite-and-ci.md, .github/workflows/test.yml, ci-trial.yml, README.md, the draft file, the Makefile and the stage 1 runbook under .dev/tasks/done/). Every existing symbol a task names resolves. Dependents not named by a task: none found beyond the list above; `scripts/ci_selection.py` is shown by the graph as used by four other files (the two `vcs_submodules.py` copies of the git skill, `src/superclaude/cli/issue_watch/launch.py` and `src/superclaude/cli/observe/render.py`); that row is a lead and was not checked further. Count: 13 tasks, 0 unresolved names, 0 unnamed dependents found by the checks above.
