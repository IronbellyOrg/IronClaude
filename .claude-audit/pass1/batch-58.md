# Batch 58 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `plugins/superclaude/agents/deep-research.md` — plugin copy of the "deep-research" agent; near-duplicate of `deep-research-agent.md` (same heading "Deep Research Agent", same job). Both names are still used (src/superclaude/commands/agent.md:36 vs research.md:7), so which one is the survivor is a human call.

## Keep (verified legitimate)

- `docs/user-guide/agents.md` — user guide to the specialist agents (referenced by: docs/getting-started/installation.md:883, docs/user-guide/mcp-servers.md:350)
- `docs/user-guide/brainstorm.md` — guide to `/sc:brainstorm` v2 (referenced by: docs/user-guide/commands.md:1151, docs/user-guide/modes.md:82)
- `docs/user-guide/ccsession.md` — guide to the ccsession session-naming command (referenced by: docs/user-guide/session-management.md:72, docs/user-guide/freshness-hooks.md:93)
- `docs/user-guide/cli-groups.md` — list of the 21 `superclaude` command groups (referenced by: README.md:35, README.md:138)
- `docs/user-guide/codegraph.md` — guide to the codegraph code-graph server (referenced by: README.md:98, docs/developer-guide/codegraph-integration.md:5)
- `docs/user-guide/commands.md` — per-command reference for `/sc:` commands (referenced by: README.md:221, CONTRIBUTING.md:82)
- `docs/user-guide/eval-pipeline.md` — user guide to `superclaude eval`; its "Last verified 2026-05-22" stamp is old (referenced by: docs/user-guide/cli-groups.md:16, docs/eval/retry.md:81)
- `docs/user-guide/flags.md` — guide to hint flags, already reworded to say they do not auto-activate (referenced by: tests/skills/test_release_prep_ends_at_open_pr.py:229, docs/user-guide/commands.md:765)
- `docs/user-guide/freshness-hooks.md` — guide to the installed freshness hooks (referenced by: README.md:40)
- `docs/user-guide/how-we-work.md` — one-paragraph pointer to the routing guide HOW-WE-WORK.md (referenced by: README.md:94, README.md:218)
- `docs/user-guide/mcp-installation.md` — MCP server install guide (referenced by: README.md:64, docs/user-guide/cli-groups.md:14)
- `docs/user-guide/mcp-servers.md` — guide to the MCP servers (referenced by: README.md:221)
- `docs/user-guide/memory-system.md` — guide to the ReflexionPattern error-memory helper (referenced by: tests/skills/test_workflow_archive.py:1160, src/superclaude/skills/sc-implement-protocol/refs/ledger.md:184)
- `docs/user-guide/modes.md` — guide to behavioral modes, already reworded to say modes are not loaded files (referenced by: docs/getting-started/installation.md:882, docs/user-guide/mcp-servers.md:349)
- `docs/user-guide/observer.md` — guide to the `superclaude observe` dashboard (referenced by: README.md:35, docs/user-guide/cli-groups.md:21)
- `docs/user-guide/orchestrator-mode.md` — guide to coordinator, workers, sweep and closeout (referenced by: README.md:35, docs/designs/orchestrator-mode.md:3)
- `docs/user-guide/run-ledger.md` — guide to the Run ledger file (referenced by: src/superclaude/hooks/scripts/run-ledger-record.sh:20, docs/user-guide/cli-groups.md:20)
- `docs/user-guide/session-management.md` — guide to project memory and resuming work (referenced by: README.md:101)
- `plugins/superclaude/agents/backend-architect.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :24)
- `plugins/superclaude/agents/deep-research-agent.md` — plugin mirror of the `/sc:research` agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan; name used at src/superclaude/commands/research.md:7)
- `plugins/superclaude/agents/devops-architect.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :26)
- `plugins/superclaude/agents/finding-grader.md` — plugin mirror of the blind grader agent (referenced by: tests/skills/test_spec_panel_stoprule_unattended.py:191)
- `plugins/superclaude/agents/implement-retry-adviser.md` — plugin mirror of the retry adviser agent (referenced by: tests/skills/test_task_workspace_lifecycle.py:928)
- `plugins/superclaude/agents/performance-engineer.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :28)
- `plugins/superclaude/agents/pm-agent.md` — plugin mirror of the PM agent (referenced by: tests/commands/test_help_text_fixes.py:91, tests/skills/test_review_severity_rule.py:412)
- `plugins/superclaude/agents/python-expert.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :30)
- `plugins/superclaude/agents/quality-engineer.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :31)
- `plugins/superclaude/agents/refactoring-expert.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :32)
- `plugins/superclaude/agents/repo-index.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :33)
- `plugins/superclaude/agents/requirements-analyst.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :34)
- `plugins/superclaude/agents/root-cause-analyst.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :35)
- `plugins/superclaude/agents/security-engineer.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :36)
- `plugins/superclaude/agents/self-review.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :37)
- `plugins/superclaude/agents/socratic-mentor.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :38)
- `plugins/superclaude/agents/system-architect.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :39)
- `plugins/superclaude/agents/technical-writer.md` — plugin mirror of the agent (referenced by: tests/agents/test_agent_frontmatter_policy.py:18 directory scan, name pinned at :40)
- `plugins/superclaude/agents/workflow-reviser.md` — plugin mirror of the restricted plan-repair agent (referenced by: tests/agents/test_workflow_reviser_readonly.py:53)
- `plugins/superclaude/commands/agent.md` — plugin mirror of `/sc:agent`; line 12 says the plugin starts it at session start, which src/superclaude/core/HOW-WE-WORK.md:299 does not back (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback)
- `plugins/superclaude/commands/analyze.md` — plugin mirror of `/sc:analyze` (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback; tests/skills/test_issue_worker_agents.py:794 folder scan)
- `plugins/superclaude/commands/brainstorm.md` — plugin mirror of `/sc:brainstorm` (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback; tests/skills/test_issue_worker_agents.py:794 folder scan)
- `plugins/superclaude/commands/business-panel.md` — plugin mirror of `/sc:business-panel` (referenced by: tests/commands/test_help_text_fixes.py:16)
- `plugins/superclaude/commands/cleanup.md` — plugin mirror of `/sc:cleanup` (referenced by: tests/commands/test_help_text_fixes.py:40)
- `plugins/superclaude/commands/closeout.md` — plugin mirror of `/sc:closeout`, pinned byte-identical to the source copy (referenced by: tests/commands/test_closeout_command.py:174)
- `plugins/superclaude/commands/design.md` — plugin mirror of `/sc:design` (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback; tests/skills/test_issue_worker_agents.py:794 folder scan)
- `plugins/superclaude/commands/document.md` — plugin mirror of `/sc:document` (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback; tests/skills/test_issue_worker_agents.py:794 folder scan)
- `plugins/superclaude/commands/explain.md` — plugin mirror of `/sc:explain` (referenced by: plugin mirror convention; src/superclaude/cli/install_commands.py:154 folder fallback; tests/skills/test_issue_worker_agents.py:794 folder scan)
- `plugins/superclaude/commands/git.md` — plugin mirror of `/sc:git`, pinned byte-identical to the source copy (referenced by: tests/commands/test_routing_plugin_parity.py:41-47)
- `plugins/superclaude/commands/help.md` — plugin mirror of `/sc:help`, pinned byte-identical to the source copy (referenced by: tests/skills/test_task_workspace_smoke.py:41, tests/commands/test_routing_plugin_parity.py:41)
- `plugins/superclaude/commands/implement.md` — plugin mirror of `/sc:implement`, pinned byte-identical to the source copy (referenced by: tests/skills/test_implement_commit_option.py:15, tests/skills/test_task_workspace_smoke.py:41)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20-25 lines of all 50 files were read. Reference greps covered `src/`, `tests/`, `scripts/`, `plugins/`, `docs/` and the root `*.md`; `.dev/` was not searched. All 32 plugin files have a same-named source copy under `src/superclaude/`; whether the copies are byte-identical was not checked (Pass 3). `Makefile:607` says `make build-plugin` is broken because `plugins/superclaude/manifest/` is missing, so whether the plugin mirror still ships anywhere is unverified.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
