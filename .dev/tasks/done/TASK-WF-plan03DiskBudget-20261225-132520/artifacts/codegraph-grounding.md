# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; a background sync of files outside this plan was pending)
- checked_at: 2026-12-25T13:25:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- access: mcp
- graph tokens: none

## Resolved symbols

- `DiskBudgetPoller._compute_usage`: `src/superclaude/cli/eval/disk_budget.py:418-447` (Read). Walks with `root.rglob("*")`; the `is_symlink()` check at line 436 is outside the `try`.
- `DiskBudgetPoller._poll_loop`: `src/superclaude/cli/eval/disk_budget.py:404-416` (Read). No `try` around the measurement, so an exception ends the thread.
- `DISK_BUDGET_RETENTION_ADVICE`: `src/superclaude/cli/eval/disk_budget.py:149-157` (Read). Line 155 holds `--keep-home False`.
- `--keep-home` option of `eval run`: `src/superclaude/cli/eval/commands.py:1612-1620` (Read), `is_flag=True`.
- `docs/eval/retention.md:138` (Read): the quoted advice text.
- Test helpers `_write_bytes` and `_wait_for_breach`: `tests/cli/eval/test_disk_budget.py:69-87` (Read).

## Dependents

- `_compute_usage`: one caller, `_poll_loop` (`src/superclaude/cli/eval/disk_budget.py:413`, call site Read). No test calls it directly (Grep of `tests/cli/eval/test_disk_budget*.py`).
- `DISK_BUDGET_RETENTION_ADVICE`: imported and echoed by `eval run` (`src/superclaude/cli/eval/commands.py:71` and `:2015`, Grep); compared with the document by `test_retention_doc_quotes_advice_constant_verbatim` and checked by `test_retention_advice_constant_shape` (`tests/cli/eval/test_retention_policy.py:205-268`, Read), which needs `--max-disk-mb`, `--keep-home` and `docs/eval/retention.md` to stay in the text; `tests/cli/eval/test_retention_policy.py:357` checks the command's error output holds the text.

## Pre-check

- Task 1: `src/superclaude/cli/eval/disk_budget.py` and `tests/cli/eval/test_disk_budget.py` exist; `_compute_usage`, `_poll_loop`, `_write_bytes`, `_wait_for_breach` and `test_symlinks_are_skipped` (`tests/cli/eval/test_disk_budget.py:297`) resolve. Dependents named: `_poll_loop`. Unnamed dependents: none found.
- Task 2: `docs/eval/retention.md` exists and holds the advice at line 138; `eval_run` resolves at `src/superclaude/cli/eval/commands.py:1661`; `tests/cli/eval/test_retention_policy.py` exists. Dependents named: `commands.py` (prints the text), `test_retention_policy.py`. Unnamed dependents: none found (Grep of `DISK_BUDGET_RETENTION_ADVICE` in `src/`, `tests/cli/eval/` and `docs/eval/`).
- Count: 2 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
