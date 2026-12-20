# Codegraph grounding: TASK-WF-issue1550Release-20261220-163412 (regenerated plan)

## Run state

- Same run as TASK-WF-issue1550Release-20261220-153511 (regenerate route); the one readiness check of the run is reused, not repeated.
- index_state: fresh; checked_at: 2026-12-20T15:35:45Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550; access: mcp
- degraded: graph:empty (bash scripts are not in the index; Grep and Read used for every shell lookup)

## Resolved symbols

| Symbol | File | How resolved |
|---|---|---|
| `parse_flags` (86), `catalogue_rows` (245), `find_candidates` (273), `read_subs` (294), `found_number` (307), `expand_rows` (407) | `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` | Read |
| `create_parent` (294), `cmd_open` (314, open-parent branch 327-348, `--commit` refusal 332-341), `cmd_rows` (471; `expand_rows` 500, "no rows" refusal 502, `read_subs` 508) | `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` | Read |
| `build_rows` (656-676), `compute_build` (794-825), verdict jq `FINAL_JQ` (504-569), `check` edited-record refusal (993) | `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` | Read |
| candidate marker line | `src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md:24` | Read |
| safety column | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (column 6) | Read |
| candidate lookup and Testing section | `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:9, 13-19, 29, 58-60` | Read |
| `_proposal` prints `proposed <version> (part X/Y/Z)` | `scripts/release_prep.py:740-780` | codegraph_search, Read |

## Dependents

- `common.sh` is sourced by every script of the skill; `expand_rows` is called only by `file-tests.sh cmd_rows` and `record.sh build_rows`; `run-test.sh:106` reads one row through `catalogue_rows` and needs no mode.
- Exact output pinned by tests: `PARENT <P> X=<X> state=new|open` (12 assertions in `tests/skills/test_release_testing_file_tests.py`), the sent parent body for a full open (`test_open_creates_the_parent_and_prints_state_new`, via `created_body` at line 178), the `BUILD` line (`tests/skills/test_release_testing_record.py:1258`, `tests/skills/test_release_testing_protocol.py:951`), the full `rows` stdout (`test_release_testing_file_tests.py:1102, 1285, 1896`).
- `tests/skills/test_release_testing_protocol.py:818` requires every refusal token the scripts print to be named in the skill text.
- `tests/commands/test_release_testing_command.py:15, 68, 78, 90, 107` pin the option rows, argument hint, usage line and STOP rules.
- `tests/skills/test_worker_contract.py:5075-5094` classifies the pipeline skill's shell lines; no new shell line is added there.
- Docs that state the changed usage (outside the issue's allowed files): `src/superclaude/core/HOW-WE-WORK.md:237, 240, 309` (byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`), `docs/user-guide/commands.md:468, 828-837, 845`, `docs/user-guide/flags.md:283-287`, `docs/testing/release/G01-routing-help.md:188`, `docs/testing/release/README.md:5`.

## Pre-check

Floor used (no new readiness check).

- Files: every repo path the six tasks name exists (test -e on each).
- Symbols: `parse_flags`, `expand_rows`, `read_subs`, `find_candidates`, `create_parent`, `cmd_open`, `cmd_rows`, `build_rows`, `compute_build` resolve as shell functions; the test fixtures `arm`, `existing`, `rows_parent`, `setup_rows` (file-tests tests) and `arm`, `sub`, `parent_for`, `rcomment` (record tests) exist.
- Dependents named by no task: `docs/developer-guide/release-pipeline.md:74` (already missing the Coder options before this change), the version-pinned test docs under `docs/testing/v6.4.0/` and the design record `docs/designs/sc-release-testing.md:47, 169, 237` still show older usage. They are history or already stale and outside the issue's files; left on purpose.
- Count: 6 tasks checked, 0 missing files, 0 unresolved symbols, 3 dependent groups outside the tasks (all left on purpose).
