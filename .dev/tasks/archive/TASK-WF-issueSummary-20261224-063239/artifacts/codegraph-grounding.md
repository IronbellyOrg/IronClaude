# Codegraph grounding

## Run state

- index_state: stale
- checked_at: 2026-12-24T06:32:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1691
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1691
- access: none (floor: Grep, Read)
- token: graph:stale (status reported unknown changes and references pending from an interrupted index run)

## Resolved symbols

- `scripts/ci_selection.py:970` `load_expected`
- `scripts/ci_selection.py:1033` `check_compare` (difference loop 1106-1136, unused-entry notes 1137-1139)
- `scripts/ci_selection.py:658` `row_covers`, `scripts/ci_selection.py:671` `approves` (unchanged)
- `scripts/ci_selection.py:1151` `_cmd_check` (compare branch 1207-1215, unchanged)
- `scripts/ci_selection.py:1248-1250` check epilog, `scripts/ci_selection.py:2040-2046` `--expected` help
- `tests/ci_support/record.py:48` `_item_outcome` (result words: passed, failed, error, skipped, xfailed, xpassed, not-run)
- `docs/developer-guide/test-suite-and-ci.md:88` the compare sentence

## Dependents

- `check_compare`: `_cmd_check` (`scripts/ci_selection.py:1209`); tests `_compare` (`tests/ci_support/test_selection_check.py:815`), `_split_compare` (`:915`), direct calls at `:999`, `:1007`, `:1016`
- `load_expected`: `_cmd_check` (`scripts/ci_selection.py:1214`); test `test_the_expected_file_is_read_with_a_tab_before_the_reason` (`tests/ci_support/test_selection_check.py:1118`, `:1124`)
- Search of `.github`, `Makefile`, `scripts` and `tests/ci_support` found no other user of `--expected`; no workflow runs the compare phase
- Ledger: no `move` row in `tests/ci_support/ledger.yaml`; no recorded test id in `tests/ci_support/timings.json` contains ` -> `

## Pre-check

- Named files exist: scripts/ci_selection.py, tests/ci_support/test_selection_check.py, docs/developer-guide/test-suite-and-ci.md, tests/ci_support/ledger.yaml (Read or Grep this run).
- Named symbols resolve: load_expected, check_compare, CHECK_EPILOG, _cmd_check, the named load test.
- Dependents of the touched symbols not named by a task: check_compare test helpers _compare and _split_compare (covered by the "existing compare tests pass unchanged" criterion).
