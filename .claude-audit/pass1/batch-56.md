# Batch 56 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
The plugin builder does not copy the `core`, `examples`, `mcp` or `modes` folders (`scripts/build_superclaude_plugin.py:76`). "Drift list" means `docs/testing/release/plugin-drift.md`, a test-checked list of outdated plugin copies.

- [ ] `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` — panel usage examples; not built; outdated copy on drift list (line 43), so removal needs list update.
- [ ] `plugins/superclaude/core/BUSINESS_SYMBOLS.md` — business symbol table; not built; outdated copy on drift list (line 44).
- [ ] `plugins/superclaude/core/PRINCIPLES.md` — engineering principles; identical to source copy; not built; no specific reader found.
- [ ] `plugins/superclaude/core/RESEARCH_CONFIG.md` — research settings; not built; on drift list (line 45) and in `.secrets.baseline:178`.
- [ ] `plugins/superclaude/core/RULES.md` — behavior rules; identical to source copy; not built; no specific reader found.
- [ ] `plugins/superclaude/examples/deep_research_workflows.md` — research examples; not built; outdated copy on drift list (line 46).
- [ ] `plugins/superclaude/mcp/MCP_Context7.md` — documentation lookup server guide; not built; outdated copy on drift list (line 54).
- [ ] `plugins/superclaude/mcp/MCP_Morphllm.md` — bulk editing server guide; not built; outdated copy on drift list (line 55).
- [ ] `plugins/superclaude/mcp/MCP_Tavily.md` — web search server guide; not built; outdated copy on drift list (line 57).
- [ ] `plugins/superclaude/modes/MODE_Brainstorming.md` — brainstorming mode; identical to source copy; not built; no specific reader found.

## Keep (verified legitimate)
- `plugins/superclaude/agents/deep-research-agent.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:18`).
- `plugins/superclaude/agents/deep-research.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:19`).
- `plugins/superclaude/agents/devops-architect.md` — `scripts/build_superclaude_plugin.py:76`; `tests/agents/test_agent_frontmatter_policy.py:18`
- `plugins/superclaude/agents/finding-grader.md` — `tests/skills/test_spec_panel_stoprule_unattended.py:191`
- `plugins/superclaude/agents/implement-retry-adviser.md` — `tests/skills/test_task_workspace_lifecycle.py:928`
- `plugins/superclaude/agents/performance-engineer.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:20`).
- `plugins/superclaude/agents/pm-agent.md` — `tests/commands/test_help_text_fixes.py:91`
- `plugins/superclaude/agents/python-expert.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:21`).
- `plugins/superclaude/agents/quality-engineer.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:22`).
- `plugins/superclaude/agents/refactoring-expert.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:23`).
- `plugins/superclaude/agents/repo-index.md` — `scripts/build_superclaude_plugin.py:76`; `tests/agents/test_agent_frontmatter_policy.py:18`
- `plugins/superclaude/agents/requirements-analyst.md` — `scripts/build_superclaude_plugin.py:76`; `tests/agents/test_agent_frontmatter_policy.py:18`
- `plugins/superclaude/agents/root-cause-analyst.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:24`).
- `plugins/superclaude/agents/security-engineer.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:25`).
- `plugins/superclaude/agents/self-review.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:26`).
- `plugins/superclaude/agents/socratic-mentor.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:27`).
- `plugins/superclaude/agents/system-architect.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:28`).
- `plugins/superclaude/agents/technical-writer.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:29`).
- `plugins/superclaude/agents/workflow-reviser.md` — `tests/agents/test_workflow_reviser_readonly.py:53`
- `plugins/superclaude/commands/agent.md` — `scripts/build_superclaude_plugin.py:76`
- `plugins/superclaude/commands/analyze.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:30`).
- `plugins/superclaude/commands/brainstorm.md` — `tests/skills/test_codegraph_adoption.py:21`; outdated copy.
- `plugins/superclaude/commands/business-panel.md` — `tests/commands/test_help_text_fixes.py:16`
- `plugins/superclaude/commands/cleanup.md` — `tests/commands/test_help_text_fixes.py:40`
- `plugins/superclaude/commands/closeout.md` — `tests/commands/test_closeout_command.py:174`
- `plugins/superclaude/commands/design.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:34`).
- `plugins/superclaude/commands/document.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:35`).
- `plugins/superclaude/commands/explain.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:36`).
- `plugins/superclaude/commands/git.md` — `tests/commands/test_routing_plugin_parity.py:45`
- `plugins/superclaude/commands/help.md` — `tests/commands/test_routing_plugin_parity.py:45`
- `plugins/superclaude/commands/implement.md` — `tests/skills/test_implement_unattended.py:1005`
- `plugins/superclaude/commands/pm.md` — `tests/commands/test_help_text_fixes.py:90`
- `plugins/superclaude/commands/recommend.md` — `tests/commands/test_routing_plugin_parity.py:45`
- `plugins/superclaude/commands/reflect.md` — `tests/skills/test_codegraph_adoption.py:137`; outdated copy.
- `plugins/superclaude/commands/research.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:38`).
- `plugins/superclaude/commands/task.md` — `tests/skills/test_codegraph_adoption.py:24`; outdated copy.
- `plugins/superclaude/commands/troubleshoot.md` — built by `scripts/build_superclaude_plugin.py:76`; outdated (`plugin-drift.md:42`).
- `plugins/superclaude/commands/workflow.md` — `tests/skills/test_codegraph_adoption.py:287`
- `plugins/superclaude/core/CODEGRAPH.md` — `tests/core/test_codegraph_guide.py:135` requires it to match the source copy.
- `plugins/superclaude/mcp/MCP_Playwright.md` — `tests/docs/test_chrome_devtools_mcp_removed.py:16`; outdated copy.

## Add to .gitignore
- none

## Remaining / Not Audited
- none (first 20 lines of each file read; no tests or plugin build run)

## Summary
- DELETE: 0 | REVIEW: 10 | KEEP: 40 | .gitignore: 0
