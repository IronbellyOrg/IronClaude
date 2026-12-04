# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-04T05:23:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed" after a running `codegraph init` for this worktree ended at about 05:23:09Z; waited 32 s of the 60 s bound)
- tokens: none
- Note: the work is text mentions in markdown, yaml and test constants, so the floor (Grep, Read) was the tool for every lookup; no symbol lookup was needed.

## Resolved symbols

- Python files named by the plan, all read before citing: `tests/agents/test_agent_frontmatter_policy.py` (`_ARTIFACT_BLOCKED` line 23, `_MEMORY_PROJECT` line 47, `_RF_WITHOUT_SKILL` line 52, `_BODY_SHA256` line 248, `test_memory_project_only_on_rf_task_researcher` line 172), `tests/unit/test_cli_install.py` (`_PACKAGE_RESOURCES` line 52, `_PLUGIN_RESOURCES` line 346), `tests/cli/test_install_retired_files.py` (`_REMOVED_IN_6_1_0_AGENTS` line 170), `src/superclaude/cli/install_retired_data.py` (`RETIRED_AGENTS` line 31, generated), `scripts/gen_retired_install_data.py` (generator), `tests/audit/test_dnsp_*.py` (`RF_ANALYST_SRC`, `WRAPPER_SOURCES`, `agent_sites`), `tests/skills/test_review_severity_rule.py` (`test_ej_fixtures_are_byte_copies_of_the_plan_tables` line 297).
- Release tags v5.0.0, v6.0.0 and v6.1.0 exist locally, and each of the six agent files exists at each tag, so the generator can hash them.

## Dependents

- Commands, skills, core, hooks, cli, eval suites and plugin commands and skills: no hit for any of the six names (word-bounded Grep, matches the accuracy check).
- Real readers of a file that is deleted: the four `tests/audit/test_dnsp_*.py` files read `src/superclaude/agents/rf-analyst.md` through `RF_ANALYST_SRC` (Task 6); `tests/agents/test_agent_frontmatter_policy.py` reads every agent file for pins (Task 4); `tests/unit/test_cli_install.py` lists the folder contents (Task 5); `tests/cli/test_install_retired_files.py` compares the generated registry with the tags (Task 2).
- Files that name the agents as text: 40 files under `src`, `plugins`, `tests` and `docs` (307 hits) before the change; the plan names each one.
- Not named by the issue and outside the plan: `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root; `docs/developer-guide/technical-architecture.md` ("48 agent files") and `docs/getting-started/upgrading.md` carry stale counts.

## Pre-check

- Files named by the tasks exist at the cited lines on 2026-12-04 (re-read this run through Grep and Read): 40 of 40.
- Dependents of the touched symbols that no task names: the root-level legacy files listed above (reported in the plan Constraints, not changed).
- `.dev/review-severity-rule/cap-edits.yaml` exists and its byte copy is `tests/skills/fixtures/review_severity_cap_edits.yaml` (Task 7 edits both).
