# Codegraph grounding: TASK-WF-designSpecRev1-20261212-065133

This note is carried from the superseded package TASK-WF-designSpec-20261212-052451 (regenerate route). The new plan names the same files and symbols; no second readiness check was run (one per run). The task numbers in the Dependents and Pre-check paragraphs below are those of the first plan; the new plan's numbers are in the last Pre-check bullet.

## Run state

- index_state: fresh
- checked_at: 2026-12-12T05:27:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1272
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1272
- access: mcp (lookup tools listed)
- degraded tokens: none
- one readiness check this run (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)

## Resolved symbols

The source is a Markdown design; almost every file it names is Markdown, which the index does not hold. Symbols resolved with `codegraph_search` (rows are leads; each file was also read):

- `gate_problems` at `tests/skills/test_workflow_criteria_citation.py:51` (the test-local checker the new module copies in style)
- `test_plugin_mirror_matches_src` at `tests/commands/test_workflow_command.py:93`
- `test_base_branch_is_the_same_everywhere` at `tests/core/test_default_branch_agreement.py:17`
- `_resolve_run` at `src/superclaude/cli/asks/commands.py:38` and `discover_project_run` at `src/superclaude/cli/asks/relay.py:206` (worked-example sources only; no task changes them)

Files named by the source and confirmed to exist by Read or Glob in the design run: the six allowed product files, the two plugin mirrors, the third template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, `docs/developer-guide/lifecycle-matrix.md`, and the four historical packages under `.dev/tasks/done/`.

## Dependents

Grep (word-boundary patterns over `tests/`, then Read of each hit). A test that reads a file a task changes is a dependent that must stay green:

- `quality-gates.md` (src): `tests/commands/test_workflow_command.py` (lines 29, 71, 176), `tests/skills/test_workflow_criteria_citation.py` (lines 22, 120), `tests/cli/reflect/test_remediation_source_template.py:16` (its `test_gate_still_rejects_list_lines` needs the words "no checkbox" and "numbered" to remain), `tests/skills/test_task_workspace_lifecycle.py` (lines 121 and 405: the first yaml block must hold no `#` and the text "Field rules (outside the machine example" must remain), `tests/unit/test_cli_install.py` (lines 293, 425: install inventory).
- `00_mdtm_template_simple_task.md` (skill ref, templates copy, plugin mirror): `tests/commands/test_workflow_command.py` (line 23), `tests/skills/test_workflow_criteria_citation.py` (lines 20, 120), `tests/unit/test_cli_install.py` (lines 289, 334, 421).
- `sc-brainstorm-protocol/SKILL.md`: `tests/adversarial/test_scoring_contract_376.py:753-773` (needs the text "**Invoke**: `Skill sc-adversarial-protocol`" to remain), `tests/skills/test_primitive_dual_surface_lookup.py:17` (no hardcoded repo-source lookup paths in installed primitives), `tests/unit/test_cli_install.py:186`, `tests/skills/test_brainstorm_protocol.py`.
- `design.md` (commands): `tests/skills/test_codegraph_adoption.py` (lines 299, 357-381), `tests/recommend/test_routing_refresh.py:608-609` (the `## Usage` section must still hold `--output`).
- `.github/PULL_REQUEST_TEMPLATE.md`: `tests/core/test_default_branch_agreement.py:17-29` (reads the `origin/` base-branch line).

## Pre-check

Advisory, read-only; no change to the plan, no new readiness check (index_state stays fresh from the Run state above).

- Files each task names: all 25 existing files (six product files, two plugin mirrors, the plugin design copy, the question bank, eleven test files, the lifecycle page, four historical inputs) exist. The new files of Tasks 1 to 4 and 10 (`.dev/issues/1272/eval/`, `.dev/issues/1272/eval-report.md`, `tests/skills/test_launch_contexts.py`, `tests/skills/fixtures/launch_contexts/`) are absent, as a plan that creates them needs.
- Symbols: `gate_problems`, `test_plugin_mirror_matches_src` and `test_base_branch_is_the_same_everywhere` resolve at the lines recorded under Resolved symbols.
- Pinned inputs: the four sha256 values of source section 6.1 equal the freshly computed ones (`sha256sum`, 2026-12-12), so Task 1 starts from matching pins.
- Dependents: every test of the Dependents section is named in the acceptance criteria of the task that changes the file it reads (Task 5: brainstorm tests and the adversarial contract test; Task 6: codegraph-adoption and routing-refresh tests; Task 7: workflow, criteria-citation, reflect-template, workspace-lifecycle and install tests; Task 8: workflow, criteria-citation and install tests; Task 9: base-branch test). Dependents that no task names: none found. The source's own list of guards omitted `tests/adversarial/test_scoring_contract_376.py`, `tests/cli/reflect/test_remediation_source_template.py`, `tests/skills/test_task_workspace_lifecycle.py`, `tests/unit/test_cli_install.py` and `tests/recommend/test_routing_refresh.py`; the plan names them.
- Not checked: whether `/sc:implement` stops cleanly at the Task 5 wait (the source marks this UNVERIFIED too).
- Regenerated plan (2026-12-12, this package): 19 repo-relative paths with a directory part are named in backticks; 11 exist and 8 are files a task creates or the named runner writes (`.dev/issues/1272/eval-report.md`, `eval/cases.json`, `eval/replay.py`, `eval/results.json`, `eval/arms/arms.json`, the two runner files, and `tests/skills/test_launch_contexts.py`). All 12 existing test files named in the acceptance criteria exist (the two added to Task 5, `tests/skills/test_codegraph_adoption.py` and `tests/skills/test_tier2_tavily_consistency.py`, included). Dependents by new task number: Task 5 brainstorm tests and the adversarial contract test; Task 6 codegraph-adoption and routing-refresh tests; Task 7 base-branch test; Task 8 workflow, criteria-citation, reflect-template, workspace-lifecycle and install tests; Task 9 workflow, criteria-citation and install tests; Task 10 brainstorm and install tests.
