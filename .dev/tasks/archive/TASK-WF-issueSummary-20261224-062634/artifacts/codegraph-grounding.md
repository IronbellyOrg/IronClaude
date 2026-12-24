# Codegraph grounding

## Run state

- index_state: stale
- checked_at: 2026-12-24T06:26:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1734
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1734
- access: none (Grep, Glob and Read used for every lookup)
- token: graph:stale (status reports unknown changes since the index and pending references from an interrupted index run)

## Resolved symbols

- `_roster_read_lines`, `roster_report`, `approver_policy`, `_Cycle._steps`, `_Cycle._sweep`: `src/superclaude/cli/issue_watch/cycle.py`
- `verdict`: `src/superclaude/cli/issue_watch/predicates.py` (read only)
- `check_config_command`: `src/superclaude/cli/issue_watch/cli.py`
- `SKIP_REASONS`, `run_sweep`: `src/superclaude/cli/issue_watch/dispatch.py`
- `first_run`: `src/superclaude/cli/issue_watch/first_run.py`
- `record.sweep`: `src/superclaude/cli/issue_watch/record.py` (read only)

## Dependents

- `_roster_read_lines`: called by `roster_report` only (text search over `src`).
- `roster_report`: called by `check_config_command` in `cli.py` and by `first_run` in `first_run.py`.
- `approver_policy`: also used by `roster_report` and `_Cycle._steps`; its body does not change.
- `SKIP_REASONS['foreign_owner']`: read by the `run-all` report in `cli.py`; words pinned by `tests/issue_watch/test_cli.py`.
- `approver_loses_authority`: asserted in `tests/issue_watch/test_cli.py` and `tests/issue_watch/test_first_run.py`; described in `docs/designs/issue-watcher-setup.md`.

## Pre-check

- Plan files and symbols confirmed by text search and reads at f8f076baa: 5 tasks, all named files exist, all named symbols resolve.
- Dependents of touched symbols not named by any task: none found.
