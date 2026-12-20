# Codegraph grounding: TASK-WF-issue1550Release-20261220-153511

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed"; 91396 pending references from an interrupted index run, so some caller edges are missing)
- checked_at: 2026-12-20T15:35:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
- access: mcp
- degraded: graph:empty (the release testing scripts are bash; the index holds no shell symbols, so `codegraph_search expand_rows` returned nothing and every shell lookup used Grep and Read)

## Resolved symbols

| Symbol | File | How resolved |
|---|---|---|
| `parse_flags`, `catalogue_rows`, `find_candidates`, `expand_rows` | `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (lines 86, 245, 273, 407) | Read |
| `create_parent`, `cmd_open`, `cmd_rows` | `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` (lines 294, 314, 471) | Read |
| `build_rows`, `compute_build`, `cmd_build`, `PRINT_JQ` | `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (lines 656, 794, 827, 572) | Read |
| parent body template, candidate marker | `src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md` (line 24) | Read |
| safety column | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (column 6; yes on C1, U1 to U3, A1 to A6) | Read |
| `_pick`, `_proposal` (the version rule, prints `proposed X.Y.Z (part X/Y/Z)`) | `scripts/release_prep.py` (lines 376, 740) | codegraph_search, then Read |
| pipeline skill and result block | `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, `templates/result.md` | Read |
| commands | `src/superclaude/commands/release-testing.md`, `src/superclaude/commands/release-pipeline.md` | Read |

## Dependents

- `common.sh` is sourced by every script of the skill (`file-tests.sh`, `record.sh`, `promote.sh`, `run-test.sh`, `preflight.sh`, `build-template.sh`); `expand_rows` is called only by `file-tests.sh` `cmd_rows` (line 500) and `record.sh` `build_rows` (line 657), found by Grep.
- `parse_flags` is called by every `cmd_*` function with its own allowed-flag list; a new flag name changes nothing for a caller that does not list it.
- The exact `PARENT <P> X=<X> state=new|open` line is pinned by 12 assertions in `tests/skills/test_release_testing_file_tests.py`; the exact `BUILD ...` line by `tests/skills/test_release_testing_record.py:1258` and `tests/skills/test_release_testing_protocol.py:951`; so neither line is changed.
- `tests/skills/test_release_testing_file_tests.py:178` (`created_body`) fills the parent template's slots; a new slot must be filled there.
- `tests/skills/test_release_testing_templates.py:29` requires the candidate marker to be the line just above the closing marker; a new marker line goes above the candidate marker.
- `tests/commands/test_release_testing_command.py:15,68,78,90` pin the option rows, the argument hint and the usage line of the command.
- `tests/skills/test_worker_contract.py:5075-5094` classifies the shell lines of the pipeline skill; no new shell line is added there.
- `src/superclaude/core/HOW-WE-WORK.md:237,240,309` name the usage of both commands; its byte copy is `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

## Pre-check

Floor used (shell files are not in the index; no new readiness check).

- Files: all 19 files the six tasks name exist (test -f on each).
- Symbols: `parse_flags`, `expand_rows`, `create_parent`, `cmd_open`, `cmd_rows`, `compute_build`, `PRINT_JQ`, `created_body`, `DEFAULT_CATALOGUE`, `parent_for`, `arm`, `OPTION_ROWS` and `LABELS` resolve by Grep and Read.
- Dependents named by no task: `docs/developer-guide/release-pipeline.md:74` writes `/sc:release-testing [--commit <sha>]` (already missing the two Coder options before this change; a developer guide, outside the issue's file list; left as is). `refs/run.md:19` names the safety rows in prose; the issue keeps that rule and the scripts read the catalogue, so it is not changed.
- Count: 6 tasks checked, 0 missing files, 0 unresolved symbols, 2 dependents outside the tasks (both left on purpose).
