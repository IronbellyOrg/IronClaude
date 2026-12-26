# Codegraph grounding: TASK-WF-buildPart03OfThe-20261226-025757

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-26T02:55:28Z)
- checked_at: 2026-12-26T02:58Z
- access: mcp
- worktree_root and projectPath: the checkout that holds this package (branch ironbelly/issue-1670 at 36d08f26e)
- tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-subtract-first/` (read with Read after the lookup):

- `run.py`: `main` at line 170 (the command parser; commands `prepare`, `save`, `counts`), `HERE` at line 22, the import of `atomic_write`, `sha256_file`, `write_json_atomic` at lines 15 to 19.
- `src/superclaude/cli/review/decide/eval/runner_env.py`: `atomic_write(path, data)` at line 159 (reused to write `results.md`).
- `tests/test_cases.py`: `test_help_lists_the_commands` at line 354 (expects the command names in the help text).
- `conftest.py`: puts the folder on the import path, so `tests/test_score.py` can `import score` and `import run`.
- `frozen/cases.json`: keys `scored` (12 case ids), `pilot` (2), `reserve` (8), `replaced` (empty list today), `cases`.
- `score.py`, `PLAN.md`, `results.jsonl`, `results.md`, `tests/test_score.py`: do not exist yet.

## Dependents

- `run.main`: `codegraph_callers` gives one row, the file `run.py` itself (the `sys.exit(main())` line at the end). By Grep, the tests call it as `run.main([...])` in `tests/test_cases.py` (the help test at line 354). No other caller.
- Adding three commands changes no existing command; the one dependent to update is `test_help_lists_the_commands`.

## Pre-check

Checked 2026-12-26 after the Wave 3 gate, with Grep and Read (no new readiness check):

- Files the tasks name that exist: `run.py` (`main` at line 170, `HERE` at line 22, the `atomic_write` import at lines 15 to 19), `tests/test_cases.py` (`test_help_lists_the_commands` at line 354), `frozen/cases.json` (`replaced` is written as an empty list at `run.py` line 67), the part file, the specification (section 8 at line 325, "Tokens of a side for one pair" at line 340, "Change against the issue" at line 359, section 10 "Broken runs" at line 412 and "What the result may claim" at line 420, FR-15 at line 299, FR-16 at line 300, FR-21 at line 311, FR-22 at line 312, FR-24 at line 314) and the design.
- Files the tasks create, confirmed absent: `score.py`, `tests/test_score.py`, `PLAN.md`.
- Dependents of touched symbols that no task names: none. `run.main` has one caller outside the file, the help test, and Task 5 updates it.
- Result: 5 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
