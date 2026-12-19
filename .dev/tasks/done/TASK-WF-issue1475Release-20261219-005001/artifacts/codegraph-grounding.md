# Codegraph grounding

## Run state

- index_state: absent (the codegraph MCP server disconnected during this session; no lookup tool is listed)
- token: graph:absent
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475
- access: none. Glob, Grep and Read did every lookup (the permanent floor).

## Resolved symbols

Read in full on this branch (not from the graph):

- `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`: `step_entries` (line 329), `load_steps` (313), `catalogue_rows` (233), `origin_repo` (200), `make_work` (220), `parse_flags` (89, flag list on line 95, value checks 112 to 155, assignment 156 to 174), `need_set` (180), `refuse` (81), `usage_error` (74), `clip` (216).
- `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`: `check_form` (219, first-line form `FIRST_RE` line 170), `cmd_result` (444).
- `docs/testing/release/e2e-install.sh`: scenario list (line 57), `fresh_candidate` (298), `do_install` (274), `run` (122), end of run and keep rule (526 to 534).
- `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`: "Who runs a row" (lines 5 to 11).
- `docs/testing/release/README.md`: "Placeholders" (34 to 46), "Format of a step file" (48 to 76), "The shared install script" (104 to 130).

## Dependents

- `step_entries` and `load_steps` are used by `expand_rows` in `common.sh` (lines 426, 437, 438, 453) and so by `file-tests.sh` and `record.sh`. This plan calls them and does not change them.
- `parse_flags` is used by every script of the skill; this plan adds one flag name (`baseline`) and changes no existing value check.
- `docs/testing/release/e2e-install.sh` is called by the step files of rows U1 to U3 and A1 to A4 (`docs/testing/release/XC-cross-cutting.md`) and tested by `tests/skills/test_release_testing_e2e_install.py`. This plan adds one scenario and changes none of the seven.
- `tests/skills/test_release_testing_protocol.py` lists the scripts (`SCRIPTS`, line 56) and the shared helpers (`SHARED_HELPERS`, line 475).

## Pre-check

Checked with Read and Grep on this branch: every named file exists and each symbol and line resolved.

- `e2e-install.sh` lines 40, 57, 512, 531 to 533, `common.sh` lines 95, 113, 156, `record.sh` lines 135 and 444, `test_release_testing_e2e_install.py` line 586, `test_release_testing_record.py` lines 66 to 82, `test_release_testing_protocol.py` line 56: all real.
- `SKILL.md` lines 17 and 37 to 41: the file table and the `ROLES` sentence exist; Task 4 now names the exception the runner needs there (it takes `--staging` only).
- `CHANGELOG.md` `## [Unreleased]` is empty at line 5; older headings use `Added:`, the label required here is `New:`. Task 5 now says so.
- `tests/skills/test_release_testing_run_test.py` does not exist yet (Task 6 creates it).
- Dependents of the touched symbols that no task names: none found. `parse_flags` callers (`record.sh`, `file-tests.sh`, `promote.sh`, `build-template.sh`) are named in Task 2.
