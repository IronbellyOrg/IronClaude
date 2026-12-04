# Codegraph grounding for TASK-WF-issue572Revised-20261203-231740

## Run state

Reused from the first plan's run of this same `/sc:workflow` invocation (one readiness check per run); not checked again.

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-03T22:20:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-572
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-572
- access: none (no codegraph MCP tool listed; CLI `status` skipped because a `codegraph.js init --yes` process was running)
- floor in use: Grep, Glob, Read, `git grep`

## Resolved symbols

Resolved by `git grep`, Grep and Read during the first plan and the review that followed (the review report is `.dev/reflect/pre-TASK-WF-issueSummary-20261203223150/REPORT.md`): the 54 agent files, `tests/unit/test_cli_install.py` agent list (lines 55 to 66), `tests/agents/test_agent_frontmatter_policy.py` pins and `_MEMORY_PROJECT`, `tests/audit/test_hidden_input_guard.py` builder constants and tests, `tests/audit/test_dnsp_all_agents_fail_bypass.py` team-lead constants and tests, `tests/skills/fixtures/review_severity_cap_edits.yaml` rows C-012 to C-017 and the `handled_elsewhere` entries, `src/superclaude/cli/install_retired_data.py`, `scripts/gen_retired_install_data.py`, `tests/cli/test_install_retired_files.py`.

## Dependents

The dependents of the three removed agents, by file and line, are listed in the plan's tasks and in `source.md` ("Facts the new plan can rely on"). Cross-naming among the three agents (counted with `grep -c -w`): rf-task-executor names rf-task-builder 4 and rf-team-lead 8; rf-task-builder names rf-task-executor 2 and rf-team-lead 7; rf-team-lead names rf-task-executor 6 and rf-task-builder 7.

## Pre-check

Run with Python reading the plan and the repository (read-only), 2026-12-03:

- 27 repo paths named in backticks in the plan: all exist (two files that the plan creates, `docs/developer-guide/agent-dispositions.md` and `tests/audit/fixtures/fix-cycles-rule.txt`, were excluded from the check).
- 48 cited line numbers checked against the text each task says is there (for example `rf-qa.md` line 308, `test_cli_install.py` lines 63 and 64, `test_dnsp_all_agents_fail_bypass.py` lines 59, 320, 368, 376, 396, 403, the `handled_elsewhere` lines 498 to 514): all match.
- 26 files in `src`, `tests`, `plugins` and `docs/developer-guide` name one of the three agents; the only ones the plan does not name by full path are `rf-qa-qualitative.md`, `pipeline-complete_report_template.md` and `track-scope-map_template.md`, which Task 5 names by short name. The audit fixtures under `tests/audit/fixtures/execution_context/` and `tests/audit/fixtures/hidden_input_guard/` are left unedited on purpose.
