# Task 9 timing (measured 2026-12-23)

## 1. `read_progress_inputs` over a synthetic fixture

- Fixture: 29 worktrees, each listing 105 to-do packages (plan, `source.md`, `return-contract.yaml` and a pinned `progress.md` per package, 12,180 files), one package bound per worktree by its changed ledger path, one `Budget` shared by all calls.
- Script: `/tmp/ic-1099-t9-timing.py` (run with `uv run --no-sync python -I`).
- Result: `worktrees=29 packages_each=105 files=12180 seconds=0.740 bound_packages=29 active_worktrees=29`.
- The plan names no pass line for this figure; it is recorded as measured.

## 2. One real run of the sweep on this checkout, after the change

- Command: `uv run superclaude sweep run` in `/home/coder/workspaces/worktrees/IronClaude/issue-1099`, exit 0.
- Wall time: 33.4 s (`real 0m33.412s`, user 21.4 s, sys 16.7 s). Pass line: under 90 s. Met.
- Worktrees scanned: 25 (`scope.worktrees` 25); no source in `sources[]` carries an `unscanned` reason, so no worktree row was marked unscanned because of the budget.
- File as printed: 1,081,778 bytes, under the 1,835,008 byte budget; no `packages_omitted` key on any `worktrees[]` entry; `progress.project.omittedWorktrees` 0.
- `progress` as published: 25 rows, coverage `partial` (2 rows with reason `no-evidence`, 9 with `package-unbound`), 11 active worktrees, 2 unknown, 12 finished or idle, tasks total 193, complete 66, open 127.
