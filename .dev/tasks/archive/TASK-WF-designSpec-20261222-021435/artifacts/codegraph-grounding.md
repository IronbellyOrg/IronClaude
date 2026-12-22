# Codegraph grounding: TASK-WF-designSpec-20261222-021435

## Run state

- index_state: fresh (`codegraph_status`: 5612 files, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-22T02:15:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1101
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1101
- access: mcp (lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset; `graph:` tokens recorded below only for single lookups)

## Resolved symbols

| Symbol | Location (read with Read before citing) | Used by task |
|---|---|---|
| `SummaryFacts` (class) | `src/superclaude/cli/issue_pipeline/route_floor.py:118` | Task 1 |
| `read_summary` | `src/superclaude/cli/issue_pipeline/route_floor.py:185` | Task 1 |
| `applies` | `src/superclaude/cli/issue_pipeline/route_floor.py:199` | Task 1 |
| `decide` | `src/superclaude/cli/issue_pipeline/route_floor.py:285` | Task 1 |
| `_route_floor_gate` | `src/superclaude/cli/issue_pipeline/cli.py:176` | Task 1 (dependent) |
| `route_floor_check_command` | `src/superclaude/cli/issue_pipeline/cli.py:1130` | Task 1 (dependent) |
| `route_floor_refusal` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1941` | Task 1 (dependent, runs the CLI) |
| `resolve_project` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:871` | Task 9 |
| `read_live` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1053` | Task 9 |
| `parse_args` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:350` | Task 9 |
| `validate` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:371` | Task 9 |
| `main` | `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1257` | Task 9 |
| `STAGE_MOVES` | `src/superclaude/cli/issue_pipeline/complete.py:88` | Task 11 (text only, not edited) |

## Dependents

| Changed symbol | Dependents found (call edges only; an empty answer is not "no callers") | Resolution |
|---|---|---|
| `applies` | `decide` (`route_floor.py:285`) | def-line; call at `route_floor.py:309` read directly |
| `read_summary` | `decide` (`route_floor.py:285`), `test_read_summary_reads_the_complexity_word_before_the_parenthetical` (`tests/issue_pipeline/test_route_floor.py:231`) | def-line |
| `decide` | `_route_floor_gate` (`cli.py:176`), `route_floor_check_command` (`cli.py:1130`), `judge` and ten tests in `tests/issue_pipeline/test_route_floor.py` (lines 58, 153, 196, 222, 265, 320, 368, 394, 403) | def-line (shown 11 of 11) |
| `SummaryFacts` | `read_summary`, `applies`, and the equality in `tests/issue_pipeline/test_route_floor.py:235` | search result, read directly |
| `parse_args`, `validate` | `main` (`issue_prepare.py:1257`) only | def-line |
| `main` (issue_prepare) | the module's `__main__` guard and the tests in `tests/skills/test_issue_prepare.py` (Grep found the file; caller rows list the file itself) | `graph:truncated` not applicable; read directly |

## Pre-check

Run on 2026-12-22 after the plan passed the gate (read-only; no edit to the plan).

- Files named by the 13 tasks: every existing file resolves (Glob and Grep): `route_floor.py`, `cli.py`, `orca_worktree.py`, `issue_prepare.py`, `templates/issue-summary.md`, `refs/claim.md`, `refs/chains.md`, `refs/create.md`, `sc-recommend/SKILL.md`, `refs/delegation-vs-native-heuristics.md`, `prompts.py`, `core/HOW-WE-WORK.md`, `core/CLAUDE.md`, the three plugin mirrors, and the existing test files named in the tasks. The four new test files (`tests/issue_pipeline/test_route_floor_start_rule.py`, `tests/core/test_start_rule_block.py`, `tests/core/test_approved_plan_rule_copies.py`, `tests/recommend/test_start_rule_scenarios.py`) do not exist yet, as the tasks say.
- Symbols named by the tasks resolve: `_SUMMARY_TYPE` (`route_floor.py:88`), `_SUMMARY_COMPLEXITY` (`:89`), `read_summary` (`:185`), `applies` (`:199`), `decide` (`:285`), `PROJECTS_QUERY` (`issue_prepare.py:142`), `ITEMS_QUERY` (`:151`), `load_watcher_settings` (`:452`), `select_live` (`:977`), and the five existing test functions the tasks extend or keep (`test_level_table_copy_matches_guide` at `tests/core/test_claude_md_routing_block.py:28`, `test_existing_approved_plan_and_explicit_executor_keep_their_identity` at `tests/core/test_how_we_work_routing_table.py:429`, `test_prepare_alone_reads_neither_approval_nor_project` at `tests/skills/test_issue_prepare.py:435`, and the two recommend contract tests at `tests/skills/test_sc_recommend_routing_contract.py:96` and `:193`). `Makefile` has the targets `lint` (line 48), `sync-dev` (line 110) and `verify-sync` (line 176).
- Dependents of touched symbols that no task names: other tests that mention `issue_prepare` (`tests/skills/test_worker_contract.py`, `tests/skills/iteration_plan/test_names_match_watcher.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/release_testing_fakes.py`; found by Grep, contents not read). Tasks 9 and 10 add a flag and a branch to `issue_prepare.py` but only run `tests/skills/test_issue_prepare.py`; the executor should also run those four files (advisory, graph:unresolved for how they use `issue_prepare`).
- `graph:` notes: none that stopped a step.
