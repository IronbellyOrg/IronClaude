# Codegraph grounding: TASK-WF-designSpec-20261222-070259

This package regenerates TASK-WF-designSpec-20261222-061024 after its first review (route `regenerate`). The readiness check of the run is the one below; it is not repeated.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T06:10:15Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed" again at 2026-12-22T06:18Z; lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset)
- note: markdown files are not indexed, so the skill, reference and agent files named by the plan were located with Grep, Glob and Read (the floor, normal evidence)

## Resolved symbols

Read in this run (Read of the range) unless marked.

| Name | File and range | Note |
|---|---|---|
| `route` | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:84-160` | pure routing rows R0 to R9; not changed; R1 at `:136-137` |
| `_cmd_route` | `remediate.py:180-243` | the CLI entry; new flow with the R1 exception |
| `_surgical_open`, `_narrow_state`, `_chain_cycles` | `remediate.py:874`, `:883`, `:837` | read; `_narrow_state` returns None at 3 cycles (`:890-891`) |
| `reserve`, `prepare` | `remediate.py:477`, `:504-528` | read; `prepare` rewrites the front-matter `slug:` line (`:519-520`) |
| `mark` | `remediate.py:900-970` (regenerate branch `:932-953`) | read |
| `_diff_w`, `place` | `remediate.py:974`, `:990-1073` | read; `place` reads the archived source only (`:1022`, `:1047`) and refuses a slug other than the new id (`:1019-1020`) |
| `_medium_rows`, `medium_ids` | `remediate.py:1129`, `:1467` | read `_medium_rows` |
| `_check_current_card`, `_PRIOR_STATUSES`, `repeat_count` | `remediate.py:1247`, `:1320`, `:1353-1464` | read |
| `main` | `remediate.py:2045`; refusals caught at `:2184-2192` (`RemediateError`, `OSError` only) | read |
| findings reader | `src/superclaude/cli/review/findings.py:48`, `:251`, `:304-309` | outline and grep; not changed |
| reviewer grading bullets | `src/superclaude/agents/reflect-reviewer.md:117-124` | read |
| shared review prompt | `src/superclaude/rules/prompts/document_review_loop_prompts.md:44-69` | read; `:61` lets a reviewer pick any category |
| remediation reference | `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (all) | read |
| tests | `tests/skills/test_workflow_remediation.py` (fixtures `:555-636`, `:3395-3505`; goldens `:1944-1981`; cap test `:3605-3609`), `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py` | read in part |

## Dependents

Graph rows are leads; call sites outside the indexed Python (tests load the script by path) were taken from Read and Grep.

- `repeat_count`: one caller, `_cmd_route` (`remediate.py:180`).
- `_PRIOR_STATUSES`: reaches `repeat_count` (`:1353`) and `_cmd_route` (`:180`) only.
- `_check_current_card`: one caller, `repeat_count` (`:1353`); the new route flow also calls it.
- `_surgical_open`: callers `_cmd_route` (`:180`) and `_narrow_state` (`:883`).
- `place` and `mark`: callers `main` (`:2045`) through the CLI lambdas; the tests call them as `rm.place` and `rm.mark`. The only existing test that pins the text of `revision-log.md` exactly is `test_place_surgical_output_is_byte_equal_to_today` (`tests:1975-1979`); two others check substrings (`:2008`, `:2018`).
- `test_cli_route_repeat_at_the_cap_skips_link_checks` (`tests:3605-3609`) is the one existing call that reaches `_cmd_route` with a review file that is not a card on an open surgical head; its state is the one route row R1 decides.
- findings reader: `findings.py parse_block` is called by `ledger.py:163`, `cluster_cmd.py:151` and `verify_cmd.py:96`; not by `remediate.py`.
- Dependents of the grading text: re-reviews and the final review (`remediation.md:96`, `:102`) read `reflect-reviewer.md`; a quick first review does not (UNVERIFIED effect of the Wave 4 sentence).
- Plugin twin: `plugins/superclaude/skills/sc-workflow-protocol/` must stay byte-equal (tests `test_workflow_remediation.py:2974`, `:3630`); a template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` must equal the skill's (`tests/commands/test_workflow_command.py:84`).

## Pre-check

Run at Wave 4 on 2026-12-22 (read-only; the plan is not edited by it).

- Files named by the 14 tasks: 39 repo-relative paths resolve. Six tokens are not repo paths and are not missing files: `refs/remediation.md`, `refs/return-contract.md` and `commands/workflow.md` are skill-folder or command-folder relative names, `pkg/source.md` and `pkg/artifacts/prior-findings.md` are paths inside a package at run time, and `artifacts/revision-log.md` is written by `place`. The plugin twins of `remediate.py`, the shared prompt and `managed-workspace.md` exist, as does the `src/superclaude/templates/workflow/` copy of the template. `plugins/superclaude/agents/reflect-reviewer.md` does not exist; no task creates it.
- Symbols and tests named by the tasks that exist today: `_diff_w`, `place`, `mark`, `main`, `prepare`, `_validate_package`, `_surgical_open`, `_narrow_state`, `_check_current_card`, `_structured`, `_kind_in`, `_whole_token`, `_medium_rows`, `repeat_count`, `_PRIOR_STATUSES`, `MAX_FIX_CYCLES`, `PRINTED_ROUTES`, `PLACE_FILES`; the test helpers `_mkpkg`, `_chain`, `_with_reviews`, `_two_surgical`, `_card`, `_fl`, `_pl`, `_route_cli`, `_refused`, `_refused_card`, `repaired_copy`; and the tests `test_place_surgical_output_is_byte_equal_to_today`, `test_cli_route_repeat_at_the_cap_skips_link_checks`, `test_cli_route_same_blocker_escalates_with_review`, `test_revision_number_increments`. `uv run superclaude eval describe --suite eval_smoke` runs and prints the suite.
- Symbols the tasks add (absent today, by design): `changed_sections`, `_complexity`, `_read_source_text`, `_cmd_complexity`, `_check_prior_lines`, `regraded_check`, the `complexity` subcommand, the `_set_label` and `_refused_regraded` test helpers, `REPEAT_OUTCOME` (only patched with `raising=False` in a test, never defined).
- Dependents of the touched symbols that no task edits, and why that is intended: `commands/workflow.md` line 95 and `managed-workspace.md` line 10 (rule-3 option only, not built); `src/superclaude/cli/review/findings.py` and its callers `ledger.py:163`, `cluster_cmd.py:151`, `verify_cmd.py:96` (unchanged; their status list differs on purpose and Task 4 and Task 12 pin the difference); `src/superclaude/commands/spec-panel.md` and `sc-spec-panel-stoprule-protocol/SKILL.md` (they read the shared prompt; Task 12 scopes the new bullet to workflow plan re-reviews).
- Existing tests that the new flow reaches and that the plan keeps green on purpose: `test_cli_route_repeat_at_the_cap_skips_link_checks` (Task 6, state decided by row R1) and `test_place_surgical_output_is_byte_equal_to_today` (Task 1 edits its golden).
- Not verified by any step: whether any tool outside the callers above reads a workflow re-review card; how a quick first review reads the Wave 4 sentence (Task 9, shown by the recorded run).
- Count: 14 tasks, 39 repo paths found, 0 named symbols or files missing, 0 dependents named by no task that need an edit.
