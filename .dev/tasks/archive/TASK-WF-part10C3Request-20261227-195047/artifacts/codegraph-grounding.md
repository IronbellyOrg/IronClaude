# Code grounding

## Run state

index_state: unknown (status reported "changes since index: unknown" and pending references)
access: mcp
checked_at: 2026-12-27T19:36:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
note: graph:stale; Grep and Read were used instead.

## Resolved symbols

- `.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py`: `run_call`, `_settle`, `_reason`, `run_step`, `call_deps`, `REASONS`.
- `.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py`: `Case`, `Study`, `review_row`, `disprove_row`.
- `.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py`: `check_start`, `verify`, `main`.
- `.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py`: `load_case`, `load_list`.
- `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py`: `write_records`, `read_records`, check record fields.
- `src/superclaude/cli/review/decide/eval/runner_supervisor.py`: `Supervisor`, `_run_unit` (lines 456-516), `_launch` (561-640), `_commit`.
- `src/superclaude/cli/review/decide/eval/runner_env.py`: `InputGuard.check`.
- `src/superclaude/cli/review/decide/eval/runner.py`: how the upstream is found (lines 338-343).

## Dependents

- `run_call` is called by `run_step` in `calls.py` and by `tests/test_run_call.py`; `run_step` by `rows.py` and `tests/test_run_step.py`.
- The failed-start behaviour is pinned by `tests/test_run_call.py`, `test_a_program_that_does_not_start_says_so_on_both_runs`, and used by `tests/test_rows.py` (`program_not_started`).
