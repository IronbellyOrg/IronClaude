# Codegraph grounding

## Run state

- index_state: not fresh (codegraph_status at 2026-12-22 reported 158842 references pending from an interrupted index run)
- graph token: graph:stale
- Lookups: Grep, Glob and Read only (permanent floor); not an error.

## Resolved symbols

- `tests/hooks/test_ask_format_check.py`: `test_the_script_is_executable_and_stored_as_755` (line 184), `HOOK` (line 20)
- `tests/hooks/test_ask_format_check_registration.py`: `test_the_script_is_a_file_with_mode_755` (line 78), `SCRIPT`, `ROOT` (line 17)
- `tests/skills/test_release_testing_build_template.py`: `test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n` (line 311), `SCRIPT` (line 274), `REPO_ROOT` (line 28)
- Tracked targets: `src/superclaude/hooks/scripts/ask-format-check.sh` and `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`, both stored as git mode 100755.

## Dependents

- No production symbol changes. The three test functions have no callers (pytest collects them). The new helper has the three tests and its own test file as dependents.

## Pre-check

Checked with Grep and Glob (graph:stale, no codegraph lookups):

- Files named by tasks: 3 of 3 edited test files exist; `tests/hooks/__init__.py` exists; `tests/hooks/git_mode.py` and `tests/hooks/test_git_mode.py` are new (created by Tasks 1 and 2).
- Symbols: the three test functions resolve at the lines recorded above; `SCRIPTS_DIR` is defined at line 30 of the skills test file.
- `stat` imports: after Tasks 3 and 4 the `stat` import is unused in `tests/hooks/test_ask_format_check.py` (only use at line 185) and in `tests/hooks/test_ask_format_check_registration.py` (only use at line 80), so both imports are removed; in the skills test file `stat` stays in use.
- Dependents of touched symbols not named by a task: none found.
