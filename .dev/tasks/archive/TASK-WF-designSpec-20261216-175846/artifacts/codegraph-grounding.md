# Codegraph grounding: TASK-WF-designSpec-20261216-175846

## Run state

- index_state: fresh
- checked_at: 2026-12-16T16:51:22Z (the single readiness check of this run, taken when the plan reviewer ran; the status answer was "Changes since index: 0 added, 0 modified, 0 removed"; this regeneration reads that record and does not run the check again)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1414
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1414
- access: mcp (lookup tools listed)
- degraded tokens: none. Graph rows are leads; every line number below was read with Read in this run (the plan review of the first generation re-read all of them; its report is `.dev/reflect/pre-TASK-WF-designSpec-20261216-163856-20261216165122/REPORT.md`).
- This package supersedes TASK-WF-designSpec-20261216-163856 (regeneration after a review with 3 Blocking, 10 Medium and 13 Note findings).

## Resolved symbols

| Symbol | File | Line |
|--------|------|------|
| `MAX_FIX_CYCLES`, `RemediateError`, `route` | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 41, 68, 82 |
| `_cmd_route` | same | 166 |
| module docstring entry for `route` | same | 7 (line 6 is blank) |
| R1 and R3 rows inside `route` | same | 122, 126-131 |
| `_key_idx`, `_read_contract_key`, `_contract_lines` | same | 310, 648, 690 |
| `_ancestor_dir`, `_supersedes`, `_chain_cycles` | same | 766, 775, 785 |
| `place` (writes `artifacts/prior-findings.md` at line 973), `PLACE_FILES` | same | 913, 57 |
| `_FENCE_RE`, `_medium_rows`, `medium_ids` | same | 1035, 1052, 1104 |
| `main` (the `route` parser is at 1693-1713; its handler catches only `RemediateError` and `OSError`, 1816-1823) | same | 1682 |
| `_ID` (id pattern), `_FENCE` (fence pattern), `PRIOR_STATUSES` | `src/superclaude/cli/review/findings.py` | 51, 52, 48 |
| `_route`, `_later`, `_ROWS`, `test_route_rows_cover_every_rule_row` | `tests/skills/test_workflow_remediation.py` | 20, 28, 39, 182 |
| `_run`, `_mkpkg`, `_loop_start`, `_link`, `_route_cli`, `_printed`, `_refused` | same | 497, 537, 550, 557, 568, 585, 591 |
| `_snapshot`, `test_cli_route_writes_nothing` | same | 875, 886 |
| `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count`, `test_remediation_ref_rows_match_route`, `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route`, `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop`, `test_remediation_ref_holds_the_stop_definition_once`, `test_remediate_script_plugin_twin_is_byte_equal` | same | 2574, 2610, 2690, 2750, 2762, 2910 |
| pin of the whole `refs/remediation.md` line-111 sentence | same | 2801-2809 |
| `sync-dev`, `verify-sync` | `Makefile` | 110, 176 |

## Dependents

| Changed symbol | Dependents found | Call site confirmed by Read |
|----------------|------------------|----------------------------|
| `route` (new keyword `repeats`, new first row) | `_cmd_route` (def line 166); the tests call `rm.route` through `_route` at `tests/skills/test_workflow_remediation.py:20` after loading the script with `importlib` (the graph does not see this edge) | `_cmd_route` calls `route(` at `remediate.py:178`; `_route` at test line 22 |
| `_cmd_route` (new flow) | `main` (the parser binds it at `remediate.py:1693`) and every `_route_cli(` call in the test file | the parser binding at `remediate.py:1693` |
| `_chain_cycles` (read only) | `_cmd_route` | call at `remediate.py:170` |
| `_supersedes`, `_ancestor_dir` (reused, not changed) | `_chain_cycles` (lines 805, 814) and `medium_ids` (lines 1136, 1145) | read in this run |
| `_FENCE_RE`, `_medium_rows` (reused, not changed) | `medium_ids` (call at line 1152) | read in this run |
| `_ID` in `findings.py` (copied by value, guarded by a drift test) | the finding checker in `findings.py`; no other file imports it into `remediate.py` | not applicable |
| the remediation text and the `SKILL.md` sentence | the pins in `tests/skills/test_workflow_remediation.py` (lines 2574-2587, 2610-2615, 2690-2732, 2750-2759, 2762-2782, 2788-2809), `tests/commands/test_workflow_command.py:93-103` (twin equality of every `.md` under the skill), `tests/agents/test_workflow_reviser_readonly.py` (reads `refs/remediation.md`) and `tests/review/test_review_loop_end_to_end.py` (reads `SKILL.md`) | pins read in this run |
| `refs/return-contract.md` line 26 comment | its plugin twin; no test pins the comment | search run in this run |
| `document_review_loop_prompts.md` | six readers: `tests/review/test_review_cross_caller.py`, `tests/review/test_review_rules_text.py`, `tests/skills/test_review_brief_placement.py`, `tests/skills/test_review_prompt_overrides.py`, `tests/skills/test_spec_panel_review_loop.py`, `tests/unit/test_cli_install.py` | file list from a scoped search in this run |

## Pre-check

Advisory check, read-only, run after the Wave 3 gate with Glob and Grep (no new readiness check). It changes neither the plan nor its status.

- Files named by the 14 tasks: 6 edited source files and their 5 plugin twins exist (Glob of the plugin skill folder and of `plugins/superclaude/rules/prompts/`); the 9 reader test files named in Tasks 5, 10, 11, 12, 13 and 14 exist under `tests/`. Found: 20 of 20.
- Symbols named by the tasks resolve in `remediate.py` (Grep: `MAX_FIX_CYCLES` 41, `route` 82, `_cmd_route` 166, `_key_idx` 310, `_read_contract_key` 648, `_contract_lines` 690, `_ancestor_dir` 766, `_supersedes` 775, `_chain_cycles` 785, `_FENCE_RE` 1035, `_medium_rows` 1052, `medium_ids` 1104, `main` 1682) and in the test file (`_route` 20, `_later` 28, `_ROWS` 39, `test_route_rows_cover_every_rule_row` 182, `_mkpkg` 537, `_loop_start` 550, `_link` 557, `_route_cli` 568, `test_cli_forced_and_escalate` 634, `_snapshot` 875, `test_remediation_ref_rows_match_route` 2610, `test_remediate_script_plugin_twin_is_byte_equal` 2910). Found: 26 of 26, at the lines the tasks give.
- Dependents of the touched symbols that no task names: none found (the callers of `route`, `_cmd_route`, `_chain_cycles`, `_supersedes`, `_ancestor_dir` and `medium_ids` are all named in the acceptance criteria of Tasks 5, 6, 8 and 9).
