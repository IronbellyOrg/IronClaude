# Codegraph grounding

## Run state

- index_state: unknown (the codegraph MCP server disconnected during this run; no codegraph call is made)
- access: none
- checked_at: 2026-12-23T03:45:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- token: graph:absent (Grep and Read serve every lookup)

## Resolved symbols

- scripts/ci_selection.py: PENDING_APPROVER (157), validate_rows (187), load_run (1517), reading_result (1575), _cmd_check pending note (1150)
- .github/workflows/test.yml: jobs plan, shard, test, test-summary
- .github/workflows/ci-trial.yml: step "Run the manifest"
- tests/hooks/test_launch_level_guard.py: SPD_RUNS (1029), LARGE_RUNS (1032), _spd_time callers
- tests/ci_support/lanes.yaml: shards
- tests/ci_support/ledger.yaml: 191 keep rows with the pending approver

## Dependents

- validate_rows: _cmd_ledger and _cmd_check of scripts/ci_selection.py; tests/ci_support/test_selection_ledger.py
- load_run and reading_result: _cmd_report; tests/ci_support/test_selection_report.py
- test.yml jobs: tests/identity/test_workflow_aggregators.py, test_split_graph_wired.py, test_ci_trial_workflow.py; .github/workflows/README.md; docs/developer-guide/test-suite-and-ci.md

## Pre-check

Checked by Grep and Read on 2026-12-23 for the regenerated plan: the named files and symbols exist in 14 of 14 tasks; check_compare (line 1016) reads the baseline folder `ci-record-big` for the shard group `big` of tests/ci_support/lanes.yaml; the tests using approver "an owner" are at test_selection_check.py:48 and test_selection_ledger.py:55; the pending-note test is at test_selection_check.py:1245; scripts/ci_selection.py symbols at the lines above; check_summary (line 819) rejects a missing lane record; tests/hooks/test_launch_level_guard.py LARGE_RUNS at 1032 and the loop-built ids near 2573; tests/ci_support/ledger.yaml writes the pending approver as a double-quoted string (lines 24, 33, 42); the branches require no status checks (scripts/staging_parity.py required_checks); the parametrized control of tests/identity/test_workflow_aggregators.py (line 467) removes `test` from the summary needs and Task 4 names it. The six baseline files exist under the stage 2 package. Unnamed dependents found: none.
