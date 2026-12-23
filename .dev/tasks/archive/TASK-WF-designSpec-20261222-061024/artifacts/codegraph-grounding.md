# Codegraph grounding: TASK-WF-designSpec-20261222-061024

## Run state

- index_state: fresh
- checked_at: 2026-12-22T06:10:15Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset)
- note: markdown files are not indexed, so the skill, reference and agent files named by the plan were located with Grep, Glob and Read (the floor, normal evidence)

## Resolved symbols

Read in this session (Read of the range) unless marked.

| Name | File and range | Note |
|---|---|---|
| `route` | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:84` | pure routing rows R0 to R9; not changed |
| `_cmd_route` | `remediate.py:180-243` | the CLI entry; new flow |
| `_surgical_open`, `_narrow_state`, `_chain_cycles` | `remediate.py:874`, `:883`, `:837` | read |
| `mark` | `remediate.py:900-970` (regenerate branch `:932-953`) | read |
| `_diff_w`, `place` | `remediate.py:974`, `:990-1073` | read; `place` reads the archived source only (`:1022`, `:1047`) |
| `_medium_rows`, `medium_ids` | `remediate.py:1129`, `:1467` | read `_medium_rows`; `medium_ids` outline only |
| `_check_current_card`, `_PRIOR_STATUSES`, `repeat_count` | `remediate.py:1247`, `:1320`, `:1353-1464` | read |
| `main` | `remediate.py:2045` (subparsers, `add` at `:2049`) | read |
| findings reader | `src/superclaude/cli/review/findings.py:48`, `:251`, `:304-309` | outline and grep; not changed |
| reviewer grading bullets | `src/superclaude/agents/reflect-reviewer.md:117-124` | read in this run |
| shared review prompt | `src/superclaude/rules/prompts/document_review_loop_prompts.md:44-63` | read |
| remediation reference | `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (all) | read |
| tests | `tests/skills/test_workflow_remediation.py` (fixtures `:555-636`, `:3440-3529`), `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py` | read in part |

## Dependents

Graph rows are leads; call sites outside the indexed Python (tests load the script by path) were taken from Read and Grep.

- `repeat_count`: one caller, `_cmd_route` (`remediate.py:180`).
- `_PRIOR_STATUSES`: reaches `repeat_count` (`:1353`) and `_cmd_route` (`:180`) only.
- `_check_current_card`: one caller, `repeat_count` (`:1353`); the new route flow also calls it.
- `_surgical_open`: callers `_cmd_route` (`:180`) and `_narrow_state` (`:883`).
- `place` and `mark`: callers `main` (`:2045`) through the CLI lambdas; the tests call them as `rm.place` and `rm.mark` (Read of `test_workflow_remediation.py`).
- findings reader: `findings.py parse_block` is called by `ledger.py:163`, `cluster_cmd.py:151` and `verify_cmd.py:96` (grep of `parse_block(` in `src/`); not by `remediate.py`.
- Dependents of the grading text: re-reviews and the final review (`remediation.md:96`, `:102`) read `reflect-reviewer.md`; a quick first review does not (design-spec section 8, UNVERIFIED effect of the Wave 4 sentence).
- Plugin twin: `plugins/superclaude/skills/sc-workflow-protocol/` must stay byte-equal (tests `test_workflow_remediation.py:2974`, `:3630`); a template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` must equal the skill's (`tests/commands/test_workflow_command.py:84`).

## Pre-check

Run at Wave 4 on 2026-12-22 (read-only; the plan is not edited by it).

- Files named by the 14 tasks: 28 of 28 exist (the source and tests of the three allowed test files, the skill folder files, `reflect-reviewer.md`, the shared review prompt and its twin, `managed-workspace.md` and its twin, the template and its `src/superclaude/templates/workflow/` copy, `findings.py`, the eval suites folder with `eval_smoke.yaml`, `suite.schema.json` and `README.md`, `spec-panel.md`, the spec-panel stop-rule skill). `plugins/superclaude/agents/reflect-reviewer.md` and `plugins/superclaude/templates/workflow/00_mdtm_template_simple_task.md` do not exist; no task creates them.
- Symbols and tests named by the tasks that exist today: `_diff_w`, `place`, `mark`, `main`, `_validate_package`, `_surgical_open`, `_narrow_state`, `_check_current_card`, `_structured`, `_kind_in`, `_whole_token`, `_medium_rows`, `repeat_count`, `_PRIOR_STATUSES`, the test helpers `_mkpkg`, `_chain`, `_with_reviews`, `_two_surgical`, `_card`, `_fl`, `_pl`, `_route_cli`, `write_pkg`, `gate`, `assert_pass`, `_TASK_HEADING`, and the existing tests the tasks keep green (names grep-confirmed in `tests/skills/test_workflow_remediation.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_plan_gate.py`). The command `uv run superclaude eval describe --suite eval_smoke` runs and prints the suite.
- Symbols the tasks add (absent today, by design): `changed_sections`, `_complexity`, `_cmd_complexity`, `_check_prior_lines`, `regraded_check`, the `complexity` subcommand, the `_set_label` test helper, `REPEAT_OUTCOME` (only patched with `raising=False` in a test, never defined).
- Dependents of the touched symbols that no task edits, and why that is intended: `commands/workflow.md` line 95 and `managed-workspace.md` line 10 (rule-3 option only, not built); `src/superclaude/cli/review/findings.py` and its callers `ledger.py:163`, `cluster_cmd.py:151`, `verify_cmd.py:96` (unchanged; their status list differs on purpose and Task 4 and Task 12 pin the difference); `src/superclaude/commands/spec-panel.md` and `sc-spec-panel-stoprule-protocol/SKILL.md` (they read the shared prompt; Task 12 scopes the new bullet to workflow plan re-reviews).
- Not verified by any step: which existing `_route_cli` call sites route an open surgical package (Task 6 changes nothing for a non-Simple package, so they are unaffected); whether any tool outside the callers above reads a workflow re-review card; how a quick first review reads the Wave 4 sentence (Task 9, shown by the recorded run).
- Count: 14 tasks, 28 named files found, 0 named symbols or files missing, 0 dependents named by no task that need an edit.
