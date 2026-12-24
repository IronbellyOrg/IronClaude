# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T06:30:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1713
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1713
- access: mcp
- tokens: none
- note: the first status call ran while a build was still going; after it ended, a second call reported 0 added, 0 modified, 0 removed.

## Resolved symbols

- `scripts/ci_selection.py`: `TIMINGS_PATH` :331, `load_timings` :337, `file_seconds` :362, `_cell` :274, `build_timings` :500, `_cmd_timings` :548, `MAX_LISTED` :559, `check_summary` :836, `_cmd_check` :1151, `MIN_RUNS` :1521, `build_parser` :1883, `InputError` :72
- `tests/ci_support/record.py`: `Recorder._write_timing` :274 (file name `timing-<worker>.json`, per item `setup`, `call`, `teardown`, `outcome`)
- `.github/workflows/test.yml`: job `test-summary` :386-426 downloads `ci-record-*` into one folder per artifact and runs `check --phase summary` :421
- `docs/developer-guide/test-suite-and-ci.md`: `timings --from DIR` :91, aggregation section :102-104
- `tests/ci_support/test_selection_check.py`: `_write_lane` :491, `_records` :510
- `tests/ci_support/test_selection_partition.py`: `build_timings` callers :92 and :368, `timings` command tests :294-355

## Dependents

- `build_timings`: callers 1/1 `_cmd_timings` (call site `scripts/ci_selection.py:549`); tests call it at `tests/ci_support/test_selection_partition.py:92` and `:368`
- `check_summary`: callers 1/1 `_cmd_check`; tests call it through `_summary` in `tests/ci_support/test_selection_check.py:526`
- `_cmd_check`: registered by `build_parser`

## Pre-check

- Tasks checked: 4. Named files missing: 0. Unresolved symbols: 0. Dependents no task names: 0 by the symbol lookups. The plan review later found one test that depends on guide text (`tests/docs/test_test_suite_and_ci_page.py`), which this check missed.
