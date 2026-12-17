# Codegraph grounding: TASK-WF-designSpec-20261216-163856

## Run state

- index_state: fresh
- checked_at: 2026-12-16T16:40:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1414
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1414
- access: mcp (lookup tools listed)
- degraded tokens: none. Graph rows are leads; every line number below was read with Read in this run before it went into a task.
- Switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset. No `init` or `index` build was running.

## Resolved symbols

| Symbol | File | Line |
|--------|------|------|
| `MAX_FIX_CYCLES`, `RemediateError`, `route` | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | 41, 68, 82 |
| `_cmd_route` | same | 166 |
| `_key_idx`, `_read_contract_key`, `_contract_lines` | same | 310, 648, 690 |
| `_ancestor_dir`, `_supersedes`, `_chain_cycles` | same | 766, 775, 785 |
| `place` (writes `artifacts/prior-findings.md` at line 973), `PLACE_FILES` | same | 913, 57 |
| `_FENCE_RE`, `_medium_rows`, `medium_ids` | same | 1035, 1052, 1104 |
| `main` (the `route` parser is at 1693-1713) | same | 1682 |
| `_ID` (id pattern), `_FENCE` (fence pattern) | `src/superclaude/cli/review/findings.py` | 51, 52 |
| `_route`, `_later`, `_ROWS`, `test_route_rows_cover_every_rule_row` | `tests/skills/test_workflow_remediation.py` | 20, 28, 39, 182 |
| `_run`, `_mkpkg`, `_loop_start`, `_link`, `_route_cli`, `_printed`, `_refused` | same | 497, 537, 550, 557, 568, 585, 591 |
| `_snapshot`, `test_cli_route_writes_nothing` | same | 875, 886 |
| `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count`, `test_remediation_ref_rows_match_route`, `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route`, `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop`, `test_remediation_ref_holds_the_stop_definition_once`, `test_remediate_script_plugin_twin_is_byte_equal` | same | 2574, 2610, 2690, 2750, 2762, 2910 |

## Dependents

| Changed symbol | Dependents found | Call site confirmed by Read |
|----------------|------------------|-----------------------------|
| `route` (new keyword `repeats`, new first row) | `_cmd_route` (def line 166); the tests call `rm.route` through `_route` at `tests/skills/test_workflow_remediation.py:20` after loading the script with `importlib` (the graph does not see this edge) | `_cmd_route` calls `route(` at `remediate.py:178`; `_route` at test line 22 |
| `_cmd_route` (new flow) | `main` (the parser binds it at `remediate.py:1693`) and every `_route_cli(` call in the test file (36 matches of the name, one is the definition at line 568) | the parser binding at `remediate.py:1693` |
| `_chain_cycles` (read only, not changed) | `_cmd_route` | call at `remediate.py:170` |
| `_supersedes`, `_ancestor_dir` (reused by the new narrow-state code, not changed) | `_chain_cycles` (lines 805, 814) and `medium_ids` (lines 1136, 1145) | read in this run |
| `_FENCE_RE`, `_medium_rows` (reused, not changed) | `medium_ids` (call at line 1152) | read in this run |
| `_ID` in `findings.py` (copied by value into the script, guarded by a drift test) | the finding checker in `findings.py` itself; no other file imports it into `remediate.py` | not applicable |
| the remediation text and the `SKILL.md` sentence | the pins in `tests/skills/test_workflow_remediation.py` (lines 2574-2587, 2610-2615, 2690-2732, 2750-2759, 2762-2782, 2788-2809), `tests/commands/test_workflow_command.py:93-103` (twin equality of every `.md` under the skill) | pins read in this run |
| `refs/return-contract.md` line 26 comment | its plugin twin; no test pins the comment (a scoped search found only the two copies) | search run in this run |
| `document_review_loop_prompts.md` | six readers: `tests/review/test_review_cross_caller.py`, `tests/review/test_review_rules_text.py`, `tests/skills/test_review_brief_placement.py`, `tests/skills/test_review_prompt_overrides.py`, `tests/skills/test_spec_panel_review_loop.py`, `tests/unit/test_cli_install.py` | file list from a scoped search in this run; contents were read by the design step |

## Pre-check

Run at 2026-12-16 after the plan passed the gate; read-only, no new readiness check (index_state stays fresh).

- Files named by the 11 tasks: all exist (the five `src/` files, their five `plugins/superclaude/` twins, `tests/skills/test_workflow_remediation.py`, the six prompt-file readers and `tests/commands/test_workflow_command.py`). Checked with Glob.
- Symbols and lines named by the tasks: all resolve at the stated lines (the outline of `remediate.py` and of the test file; the pins by Read). Counts: 0 missing files, 0 unresolved symbols.
- Dependents listed in the plan: real (see `## Dependents`). Dependents no task names: `src/superclaude/commands/workflow.md` and `docs/user-guide/commands.md` carry sentences about the stop but are outside the allowed files and are not edited (stated in the plan constraints); no other.
- One gap found: `make verify-sync` (Makefile line 176) reports a skill as MISSING when `.claude/skills/<name>` does not exist, and `.claude/skills/sc-workflow-protocol` does not exist in this worktree. Task 11 runs `make verify-sync` without first running `make sync-dev` (the Makefile target at line 110 that copies `src/superclaude/` into the ignored `.claude/` development copies). The gap is advisory here: this step never edits the plan; the review that follows can grade it.
