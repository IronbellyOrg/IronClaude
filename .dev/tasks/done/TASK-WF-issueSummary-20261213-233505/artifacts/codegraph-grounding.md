# Codegraph grounding for TASK-WF-issueSummary-20261213-233505

## Run state

- index_state: fresh
- checked_at: 2026-12-13T23:35:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1339
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1339
- access: mcp
- tokens: none (a build started by the session hook was running at the start; it ended after about 30 s, inside the 60 s wait, before `codegraph_status` was called)
- note: codegraph does not index Markdown, so the five target text files were located with Glob, Grep and Read; codegraph was used for the Python test files only.

## Resolved symbols

- tests/skills/test_workflow_criteria_citation.py: constants `TEMPLATE`, `TEMPLATE_COPY`, `GATES`, `PLUGIN_REFS`, `GATE_LINE`; tests `test_the_template_rule_is_in_the_skill_ref_and_the_template_copy`, `test_the_schema_min_gate_line_is_present_after_the_no_checkbox_line`, the plugin-mirror byte test and the templates-copy byte test. File outline read through `codegraph_node` with `symbolsOnly`, then the top 130 lines read.
- tests/commands/test_workflow_command.py: `test_template_00_authoring_contract` (line 190), `test_plugin_mirror_matches_src` (line 93), `test_workflow_template_is_bundled_and_installed` (line 79), `test_plan_uses_template_00` (line 69). Read.

## Dependents

- src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md: read by tests/skills/test_workflow_criteria_citation.py, tests/commands/test_workflow_command.py, tests/cli/reflect/test_remediation_source_template.py (needs the words "no checkbox" and "numbered" to stay), tests/skills/test_task_workspace_lifecycle.py (first YAML block must hold no `#`; the text "Field rules (outside the machine example" must stay), tests/unit/test_cli_install.py (packaged resource list); Wave 3 of src/superclaude/skills/sc-workflow-protocol/SKILL.md (line 83) and step 3 of src/superclaude/skills/sc-workflow-protocol/refs/remediation.md (line 47).
- src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md: read by the same two workflow tests, by tests/unit/test_cli_install.py and by Wave 2 of SKILL.md (line 73). Its comment must keep `./artifacts/`, `repo-relative` and `executor-owned`; its body outside the comment must hold no checkbox or numbered line.
- Byte-equal groups (SHA-256 checked at plan time): the two quality-gates.md copies (src, plugins) share 08c2da2b...; the three template copies (src skill ref, src templates/workflow, plugins) share c0e4a5b1...
- No other file in src, plugins, docs or scripts needs an edit; docs/testing, docs/memory and docs/designs only mention the files historically.

## Pre-check

Read-only check at plan time, by Glob, Grep and Read (the targets are Markdown, which the graph does not index):

- Every file a task names as an edit target exists: the two quality-gates.md copies and the three 00_mdtm_template_simple_task.md copies (hashes in Dependents above). The new file tests/skills/test_workflow_launch_context.py does not exist yet, as Task 4 expects.
- Every evidence file Task 1 and Tasks 2 and 3 name exists under .dev/issues/1339/evidence/: adopt-text.md, freeze.json, layer-m-results3.json, protocol.md, README3.md.
- Every existing guard test named in Task 4 exists and its relevant symbols resolved (see Resolved symbols and Dependents).
- Dependents of the changed files that no task edits: SKILL.md (Wave 2 line 73, Wave 3 line 83) and refs/remediation.md (line 47) only point at the two files; no edit needed.
- Finding: the issue's jq path for the gate decision (.gates.workflow) returns null on layer-m-results3.json; the decision lives under the keys gates_workflow_frozen_tolerant_scorer, gates_workflow_strict_scorer_not_the_decision and gates_workflow_blind_grader. Task 1 records this.

Count: 5 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents that need an edit.
