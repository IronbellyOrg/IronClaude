# Codegraph grounding: TASK-WF-buildSpec-20261201-051709

## Run state

- index_state: fresh (MCP `codegraph_status`: "Changes since index: 0 added, 0 modified, 0 removed"; 4476 files; latest file indexed 2026-12-01T04:04:27Z)
- note: the status reports 70 references from an interrupted index run, so some caller and impact edges may be missing; every caller row below is a lead and was confirmed by Grep and Read
- checked_at: 2026-12-01T05:18:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
- access: mcp for status; the changed files are Markdown and one new Python script, so symbol lookups were not needed and Grep, Glob and Read did the file resolution
- degraded tokens: none beyond the pending-references note above (not a closed-list token; the state is fresh)

## Resolved symbols

Files the source names, all confirmed on disk at the worktree root:

- src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md (ID_REGEX at line 211; capture-group list lines 214 to 219; Pass 1 fence rule line 221)
- src/superclaude/skills/sc-reflect-protocol/SKILL.md (Step 1B.2b at line 284; not edited)
- src/superclaude/skills/sc-issue-protocol/SKILL.md (files inventory table lines 28 to 52; 199 lines)
- src/superclaude/skills/sc-issue-protocol/refs/claim.md (Wave 4 lines 54 to 64; Wave 5 step 2 line 81; Final output section)
- src/superclaude/skills/sc-issue-protocol/refs/chains.md (rows Feature medium and Feature complex lines 12 and 13; stage chains lines 27 to 39)
- src/superclaude/skills/sc-issue-protocol/scripts/ (origin_repo.py, clickup_claim.py, orca_worktree.py; issue_criteria.py is new)
- src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md (template comment lines 9 to 22)
- src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md (schema-min list lines 24 to 29)
- plugins/superclaude/skills/sc-workflow-protocol/refs/ (both refs byte-identical to src today)
- tests/skills/test_issue_protocol.py (inventory two-way test near line 147; chain flag test near line 839; row count near line 855)
- .dev/eval-workspaces/sc-reflect/evals/evals.json (44 entries with numeric ids) and cases/pre-trivial-coverage-gap/ (input/spec.md, input/tasklist.md, expected.yaml)
- CHANGELOG.md ([Unreleased] section)

## Dependents

Files that read or mirror a file this plan changes and must keep passing or being true:

- coverage-mapping.md: tests/unit/test_cli_install.py, src/superclaude/commands/reflect.md, src/superclaude/skills/sc-reflect-protocol/SKILL.md
- claim.md: tests/skills/test_issue_protocol.py, tests/commands/test_issue_command.py, tests/issue_pipeline/test_brief.py, tests/skills/test_worker_contract.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_issue_t1_fallback.py, tests/skills/test_issue_orca_worktree.py, src/superclaude/commands/issue.md, src/superclaude/agents/issue-worker-t1.md and issue-worker-t2.md, refs/chains.md
- chains.md: tests/skills/test_issue_protocol.py, tests/skills/test_model_alias_policy.py, tests/skills/test_issue_worker_agents.py, src/superclaude/skills/sc-issue-protocol/SKILL.md, docs/designs/sc-issue-command.md and two sibling design docs
- sc-issue-protocol/SKILL.md: tests/commands/test_issue_command.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_worker_contract.py, the three issue-worker agent files, src/superclaude/commands/issue.md
- 00_mdtm_template_simple_task.md and quality-gates.md: tests/commands/test_workflow_command.py, tests/cli/reflect/test_remediation_source_template.py (mirrors the gate's checkbox and numbered-line patterns), tests/skills/test_task_workspace_lifecycle.py, tests/unit/test_cli_install.py, src/superclaude/skills/sc-workflow-protocol/SKILL.md and refs/remediation.md, and the two plugin mirror files

Dependents of the touched files that no task names: none found beyond the list above (Grep over tests, src, docs, Makefile and pyproject.toml).

## Pre-check

Run 2026-12-01 before the reflect call (Grep, Glob and Read; index_state fresh, no codegraph lookup needed for Markdown and new-file tasks):

- Files named by tasks that must already exist: 29 of 29 present; the four new files (`scripts/issue_criteria.py`, `tests/skills/test_issue_criteria.py`, `tests/skills/test_reflect_coverage_parsing.py`, `tests/skills/test_workflow_criteria_citation.py`) are absent, as the tasks say.
- Symbols and lines the tasks anchor on resolve: `ID_REGEX` at `coverage-mapping.md:211`; Step 1B.2b at reflect `SKILL.md:284`; the template line "Every source requirement maps to at least one task" at `00_mdtm_template_simple_task.md:13`; the no-checkbox line at `quality-gates.md:29`; claim Wave 4 "Missing or empty file: retry the worker once" at `claim.md:64`; `--output` in `commands/design.md:23`; `sync-dev`, `verify-sync` and `lint` targets in the `Makefile`.
- Dependents named by a task: every test file in the Dependents list is named in Tasks 5, 6, 8 or in an acceptance bullet.
- Dependents of touched symbols that no task names: `docs/designs/sc-issue-command.md`, `docs/designs/issue-watcher-status-pipelines.md` and `docs/designs/sc-issue-claim-pipeline-flag.md` describe the claim chains and Wave 4 in prose; they are design records, not tested, and are left as they are. `src/superclaude/commands/issue.md` describes claim at a level the change does not alter.
- Hazard noted: `/sc:implement` enumerates `R-NNN` and `T-NNN` identifiers as tasks (`sc-implement-protocol/SKILL.md:92`); generated `REQ-<issue><ddd>` IDs contain neither, and the script neutralises incidental `R-` and `T-` tokens in criterion text, so no phantom task is expected.
- Hazard noted: issue 898's open pull request 969 edits `sc-workflow-protocol/SKILL.md` (Wave 4 reflect call) and its plugin mirror; this plan edits only the two refs and their mirrors, so the two changes touch different files.
