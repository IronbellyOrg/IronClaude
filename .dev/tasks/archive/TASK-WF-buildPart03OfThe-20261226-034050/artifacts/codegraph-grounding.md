# Codegraph grounding: TASK-WF-buildPart03OfThe-20261226-034050

## Run state

- index_state: fresh, carried from the one readiness check of this run (made for the first package, TASK-WF-buildPart03OfThe-20261226-025757, at 2026-12-26T02:58Z); no second check was run and no code file changed since
- checked_at: 2026-12-26T02:58Z
- access: mcp for the first package; this regenerated package was grounded with Grep and Read only
- worktree_root and projectPath: the checkout that holds this package (branch ironbelly/issue-1670 at 36d08f26e)
- tokens: none

## Resolved symbols

All in `.dev/eval-workspaces/exp-subtract-first/` (read with Read on 2026-12-26):

- `run.py`: `main` at line 170 (the command parser; commands `prepare`, `save`, `counts`), `HERE` at line 22, the import of `atomic_write`, `sha256_file`, `write_json_atomic` at lines 15 to 19; `prepare` at line 37 writes `"replaced": []` at line 67 and, per case, only `package`, `task` and the three snapshot ids at lines 69 to 70 (no file list).
- `cases.py`: `census(root)` at line 41 returns one row per past task with `pkg`, `task` and `files` (the list from the `files=` field of the task's `complete` line, lines 59 to 61 and 69); `ROOT` is the checkout root that `prepare` passes as its default.
- `tests/test_cases.py`: `test_help_lists_the_commands` at line 354 (expects the command names in the help text).
- `conftest.py`: puts the folder on the import path, so `tests/test_score.py` can `import score`, `import run` and `import cases`.
- `frozen/cases.json`: keys `scored` (12 case ids), `pilot` (2), `reserve` (8), `replaced` (empty list today), `cases`.
- `score.py`, `PLAN.md`, `results.jsonl`, `results.md`, `tests/test_score.py`: do not exist yet.

## Dependents

- `run.main`: one caller outside the file by Grep, the help test at `tests/test_cases.py` line 354. Task 5 updates it.
- `cases.census`: called by `run.prepare` (line 46) and, new in this plan, read-only by one test of Task 5. No signature changes.
- Adding three commands changes no existing command.

## Pre-check

Checked 2026-12-26 after the Wave 3 gate, with Grep and Read (no new readiness check):

- Files the tasks name that exist: `run.py`, `cases.py`, `tests/test_cases.py`, `frozen/cases.json`, the part file, the specification (section 5.5 at line 173, FR-15 at line 299, FR-16 at lines 300 to 308, FR-19 at line 293, FR-21 at line 311, FR-22 at line 312, FR-24 at line 314, section 8 at line 325, section 9 at line 361, "Broken runs" at line 412, "What the result may claim" at line 420) and the design (signatures at lines 95 to 102, section 6 at lines 129 to 151).
- Files the tasks create, confirmed absent: `score.py`, `tests/test_score.py`, `PLAN.md`.
- Dependents of touched symbols that no task names: none.
- Result: 5 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
