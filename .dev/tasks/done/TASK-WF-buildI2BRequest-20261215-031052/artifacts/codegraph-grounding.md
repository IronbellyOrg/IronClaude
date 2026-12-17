# Codegraph grounding: TASK-WF-buildI2BRequest-20261215-030114

## Run state

- index_state: fresh (MCP `codegraph_status`: changes since index 0 added, 0 modified, 0 removed; 5695 files)
- checked_at: 2026-12-15T03:01:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- access: mcp (status, search, node, callers, callees, impact listed)
- tokens: none

## Resolved symbols

Read with Read or `cat` after the lookup (graph rows are leads only).

- `tests/skills/test_iteration_plan_protocol.py` (outline by Grep): module constants `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_UNBUILT_REF_LINES` (lines 29 to 31), `UNBUILT_REFS`, `BUILT_REFS`, `DENY_NAMES`, `DENY_BRANCHES`, `LITERAL_PATTERNS`; helpers `_section`, `_files`, `_rel`, `_prose`, `_frontmatter`, `_table_rows`, `_waves`; checks `check_layout` (size asserts at lines 144 to 149), `check_skill_md`, `check_file_table` (reads `refs/files.md`), `check_error_codes` (reads `refs/errors.md`), `check_result_block`; tests `test_layout_and_size_caps` and the three size negatives near lines 588 to 606.
- `tests/commands/test_iteration_plan_command.py` (codegraph_node symbolsOnly): `MAX_LINES` line 37, `SECTIONS` line 19, `check_text_rules` (size assert line 149), `check_section_order`, `check_usage`, `test_size_worker_rule_and_no_literal`, the long-file negative `test_an_unattended_section_a_source_path_a_literal_or_a_long_file_fails`.
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py`: rule markers `# 1` to `# 14` in the one decision function (lines 155 to 208), rules 15 and 16 in the closing loop (lines 240 and 244).
- `.../scripts/lib/mapcheck.py`: `map_1` to `map_26` (lines 44 to 581) and `CHECKS` built by `range(1, 27)` (line 618).
- `.../scripts/lib/assignment.py`: `rules_1_to_4`, `propose_owner`, `assign`, `_light_rule`, `light_ceiling`, `fits_light`, `is_candidate`.
- `.../scripts/lib/workmap.py` (lane order near lines 103 to 113), `.../scripts/lib/writeplan.py` (write-plan rules near lines 385 to 449), `.../scripts/lib/selection.py` lines 353 to 383 (sources of hard edges).

## Dependents

- `_table_rows` callers (codegraph_callers): `check_file_table` (:237), `_waves` (:123), `check_error_codes` (:254).
- `_section` callers: `check_waits` (:201), `check_result_block` (:215), `_waves` (:123), `check_error_codes` (:254).
- Names imported from `tests/skills/test_iteration_plan_protocol.py` by the ClickUp skill's tests (read-only Grep of the ClickUp build worktree; resolution: def-line, import lines read): `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. `tests/commands/test_iteration_plan_command.py` of this branch imports `DENY_BRANCHES`, `DENY_NAMES`. Eight distinct names were found, the brief says nine plus `_section`: the plan keeps every module-level name except the three size constants.
- `refs/files.md` and `refs/errors.md` are read by `check_file_table` and `check_error_codes`, named in `SKILL.md`, and have stale copies under `.claude/skills/sc-iteration-plan-protocol/refs/`.

## Pre-check

Checked with `test -e`, `jq` and Grep after the plan was written (floor tools; no new readiness check). Result: all files the tasks name exist (`docs/designs/sc-iteration-plan.md`, `docs/user-guide/commands.md` with its `/sc:iteration-plan` section at line 463, `design-spec.md`, `result.md`, `test_iteration_plan_return_contract.py`, `test_worker_contract.py`, `test_turn_end_marker.py`, `workers.py`, `state.py`, `prompt-card.md`); `data/vocabulary.json` holds `assign_rules`, `split_rules`, `select_reasons_in`, `select_reasons_out`, `dependency_kinds` and `unbuilt_waves`; the five negative tests Task 12 renames each exist once; the Makefile has `sync-dev`, `verify-sync` and `lint-architecture`. One wrong path found and fixed in Task 12: the guard script is `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, not directly under `hooks/`. Guard tests that Task 18 should run: `tests/hooks/test_iterplan_worker_guard.py` and `tests/hooks/test_iterplan_guard_lists.py`. Dependent not named by a task: `tests/cli/test_install_hooks.py` mentions the guard (not changed by this plan).
