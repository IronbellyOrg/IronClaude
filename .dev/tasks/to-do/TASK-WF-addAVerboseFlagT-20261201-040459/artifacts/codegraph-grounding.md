# Codegraph grounding

## Run state

- index_state: stale (codegraph_status reports 73167 pending references from an interrupted index run)
- checked_at: 2026-12-01T04:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-898
- access mode: Grep, Glob and Read floor

## Resolved symbols

- `doctor` (src/superclaude/cli/main.py, lines 503-534, already has `--verbose`)
- `run_doctor` (src/superclaude/cli/doctor.py, line 17)
- tests: tests/unit/test_cli_doctor.py

## Dependents

- `run_doctor` is referenced by src/superclaude/cli/main.py, tests/unit/test_cli_doctor.py and four other test files (Grep).

## Pre-check

- 2 tasks: files exist, symbols resolve, 0 unnamed dependents of concern.
