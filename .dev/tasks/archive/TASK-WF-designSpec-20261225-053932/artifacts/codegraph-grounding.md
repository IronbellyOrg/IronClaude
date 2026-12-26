# Codegraph grounding

## Run state

- index_state: fresh (`Changes since index: 0 added, 0 modified, 0 removed`)
- checked_at: 2026-12-25T05:41:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- access: mcp
- tokens: none from the readiness check. The files this plan changes are Markdown, JSON and Python test files; codegraph does not index Markdown, so the files and their dependents were resolved with Glob, Grep and Read (the floor), which is normal evidence here.

## Resolved symbols

Files the source names, all present on checkout 46dd933c7 (checked with `ls`):

- src/superclaude/commands/auggie-review.md
- src/superclaude/skills/sc-auggie-review-protocol/SKILL.md
- src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md
- src/superclaude/skills/sc-auggie-review-protocol/refs/severity-rubric.md
- src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md
- src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json
- src/superclaude/agents/auggie-reviewer.md
- src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md
- src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md
- src/superclaude/core/HOW-WE-WORK.md and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
- docs/user-guide/commands.md, docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md, docs/testing/release/G03-review-reflect.md
- tests/commands/test_auggie_review_revagent.py, tests/skills/test_raw_output_spool_wording.py, tests/pr_submit/test_static_grep.py, tests/skills/test_worker_contract.py, tests/agents/test_codegraph_rosters.py, tests/agents/test_agent_frontmatter_policy.py, tests/core/test_how_we_work_routing_table.py, tests/recommend/fixtures/routing_refresh_cases.json

Not present, to be created: tests/commands/test_auggie_review_engine.py.

No copy of the seven review files exists under plugins/superclaude/ (only the routing guide copy).

## Dependents

Files that mention the review command, its agent, `prism-b` or the model option, found with one recursive text search over src, tests, docs and plugins (dated records under docs/testing/v* and docs/testing/master-* left out):

- Tests that must keep passing unchanged: tests/commands/test_auggie_review_remediation_chain.py, tests/commands/test_impact_command.py, tests/skills/test_codegraph_adoption.py, tests/skills/test_model_alias_policy.py, tests/unit/test_cli_install.py, tests/identity/test_no_typed_names.py, tests/cli/reflect/test_remediation_source_template.py, tests/pr_submit/test_auggie_fallback.py, tests/pr_submit/test_autonomy_gates.py, tests/pr_submit/test_idempotency.py, tests/pr_submit/test_planted_instruction.py, tests/pr_submit/test_run_log.py, tests/pr_submit/test_worktree_protocol.py
- Tests the plan changes: the eight named under Resolved symbols
- Source files that mention the command and are not changed (they name the command, the fallback file or the state machine, not the program): src/superclaude/commands/pr-submit.md, src/superclaude/commands/swarm-wizard.md, src/superclaude/commands/troubleshoot.md, src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/pr_submit/fsm.py, models.py, run_log.py, severity_router.py, src/superclaude/skills/ccsession-tag/MODEL-TIERS.md, src/superclaude/skills/sc-bare-review/SKILL.md, src/superclaude/skills/sc-issue-protocol/refs/tiers.md, src/superclaude/skills/sc-post-release-protocol/SKILL.md, src/superclaude/skills/sc-pr-submit-protocol/SKILL.md and its refs loop-guard.md, severity-routing.md, state-machine.md, thread-reply.md, src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
- Documents to read for statements the change makes false (Task 11): docs/user-guide/agents.md, docs/user-guide/codegraph.md, docs/reference/model-aliases.md, docs/developer-guide/agent-dispositions.md, docs/developer-guide/plugin-mirror.md
- src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md lines 59-76 cite line numbers of the rubric, which is why the rubric keeps its line count.

## Pre-check

- Method: Glob, Grep and Read (the files are Markdown, JSON and tests that read text; codegraph has no rows for them). No new readiness check.
- Files named by tasks: all 22 existing files are present; `tests/commands/test_auggie_review_engine.py` is the one new file. The four extra test files named in Task 15 (`tests/unit/test_cli_install.py`, `tests/identity/test_no_typed_names.py`, `tests/skills/test_mcp_proxy_names.py`, `tests/skills/test_model_alias_policy.py`) are present.
- Program wording outside the plan: one search of `src/superclaude` (the review skill folder left out) for `prism-b`, the model option, `AUGGIE_MODEL`, the program check and "Auggie CLI" found hits only in `src/superclaude/commands/auggie-review.md` (Task 7), `src/superclaude/core/HOW-WE-WORK.md` lines 193 and 400 (Task 10) and `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md` line 37 (Task 9). No dependent is left without a task.
- Not checked here: the exact line numbers quoted from the test files (taken from the requirements file, which read them on checkout 46dd933c7); each task re-reads its file before editing.
- Count: 17 tasks, 23 named files, 0 missing, 0 dependents without a task.
