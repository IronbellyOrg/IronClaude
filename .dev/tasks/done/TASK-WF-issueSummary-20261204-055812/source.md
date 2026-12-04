# Summary: #1188 [FEATURE] Remove six unused agents (follow-up of #572)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1188
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`). About 40 files, one subsystem (agent roster), no security or data migration. The scout first guessed complex; the work is mechanical deletion and mention cleanup, over 4h and under 16h.
- Effort estimate: 8 hours
- spec-route: design — Medium, and the issue states acceptance criteria (the test-plan grep, pytest run and `make verify-sync`).

## What the issue asks for

Delete six agents that no command, skill, core file, hook or cli code names: business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher. Remove their plugin copies, every mention in other agents, templates, tests and docs, refresh pins, and mark the rows on the dispositions page as removed. The owner approved this on 2026-12-04. The #572 phases it waited on (PRs 1190 to 1194) have merged, so it can start now. The accuracy check found the mention lists out of date and a few steps missing.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/` | Six files to delete |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/agents/` | Plugin copies of the three persona agents |
| `src/superclaude/agents/rf-qa.md` (line 146) | Names rf-analyst; needs rewording |
| `src/superclaude/templates/documents/`, `templates/workflow/`, `templates/modularization-template-review/` | Many mentions of the rf agents |
| `tests/agents/test_agent_frontmatter_policy.py` | Name lists, `_MEMORY_PROJECT`, `_RF_WITHOUT_SKILL`, `_BODY_SHA256` pins |
| `tests/unit/test_cli_install.py`, `tests/cli/test_install_retired_files.py`, `src/superclaude/cli/install_retired_data.py` | Install listings and retired-file registry (the registry step is missing from the issue) |
| `tests/audit/test_dnsp_*.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml` | Further mentions |
| `docs/developer-guide/agent-dispositions.md` | Rows and the 54 count to update |
| `docs/user-guide/agents.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Doc mentions outside the issue's test-plan grep |
| Prior removals #1192, #1193, #1194 | Pattern to copy |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1188/analysis/analyze-agents.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1188/accuracy-check.md`

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261204-052215 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-052215/)
- Review report: .dev/reflect/pre-issue1188-20261204052803/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261204-055334 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-055334/)
- Review report: .dev/reflect/pre-issue1188-20261204052803/re-review-1-card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
