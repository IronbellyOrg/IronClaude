# Batch 60 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/examples/deep_research_workflows.md` — Example not installed; only the package file-list test names it (tests/unit/test_cli_install.py:113).
- [ ] `src/superclaude/examples/tdd_template.md` — Possibly superseded by `templates/documents/tdd_template.md`; contents not compared. Package test names it (test_cli_install.py:113).
- [ ] `src/superclaude/hooks/README.md` — Stale: says edit hooks in `plugins/` and copy to `src/`, opposite of the project rule that `src/` is source.
- [ ] `src/superclaude/mcp/MCP_Airis-Agent.md` — Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493.
- [ ] `src/superclaude/mcp/MCP_Auggie.md` — Server guide; no installer or runtime reader found. Only the package file-list test names it.
- [ ] `src/superclaude/mcp/MCP_Context7.md` — Server guide; no installer or runtime reader found. Named by package test and a release-testing file pattern.
- [ ] `src/superclaude/mcp/MCP_Mindbase.md` — Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493.
- [ ] `src/superclaude/mcp/MCP_Morphllm.md` — Server guide; no installer or runtime reader found. Only the package file-list test names it.
- [ ] `src/superclaude/modes/MODE_Brainstorming.md` — Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- [ ] `src/superclaude/modes/MODE_Business_Panel.md` — Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- [ ] `src/superclaude/modes/MODE_DeepResearch.md` — Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- [ ] `src/superclaude/modes/MODE_Task_Management.md` — Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:139).
- [ ] `src/superclaude/modes/MODE_Token_Efficiency.md` — Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:140).
- [ ] `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` — Referenced (ib_agent_core.md:977), but describes another project's ("Rigorflow") layout and wrongly claims automatic loading.
- [ ] `src/superclaude/rules/core/agent_discipline_hook.md` — Installed with the rules, but no hook or file reads it; only test_cli_install.py:151 names it.
- [ ] `src/superclaude/rules/core/anti_sycophancy.md` — Likely wrong content: byte-identical to the anti-hallucination rules file. Still referenced (test_review_severity_rule.py:477).

## Keep (verified legitimate)
- `src/superclaude/commands/swarm-wizard.md` — tests/unit/test_cli_install.py:101 (pytest collects `tests/`, pyproject.toml:103)
- `src/superclaude/commands/sweep.md` — tests/commands/test_sweep_command.py:26
- `src/superclaude/commands/task.md` — tests/unit/test_cli_install.py:101
- `src/superclaude/commands/troubleshoot.md` — tests/troubleshoot/test_codegraph_grounding.py:15
- `src/superclaude/commands/workflow.md` — tests/commands/test_workflow_command.py:15
- `src/superclaude/commands/worktrees.md` — tests/commands/test_worktrees_command.py:11
- `src/superclaude/core/BASH_INSPECTION_POLICY.md` — src/superclaude/core/CLAUDE.md:3
- `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` — src/superclaude/cli/install_core.py:18 (installed; no command reading it found)
- `src/superclaude/core/BUSINESS_SYMBOLS.md` — src/superclaude/cli/install_core.py:19 (installed; no command reading it found)
- `src/superclaude/core/CLAUDE.md` — src/superclaude/cli/install_core.py:20
- `src/superclaude/core/CODEGRAPH.md` — src/superclaude/core/CLAUDE.md:21
- `src/superclaude/core/HOW-WE-WORK.md` — src/superclaude/core/CLAUDE.md:66
- `src/superclaude/core/ISSUE-BACKLOG.md` — src/superclaude/core/CLAUDE.md:43
- `src/superclaude/core/ISSUE-FULL.md` — src/superclaude/core/CLAUDE.md:43
- `src/superclaude/core/ISSUE-HANDOFF.md` — src/superclaude/core/CLAUDE.md:43
- `src/superclaude/core/ISSUE-STANDARD.md` — src/superclaude/core/CLAUDE.md:43
- `src/superclaude/core/ISSUE-TIERS.md` — src/superclaude/core/CLAUDE.md:43
- `src/superclaude/core/PRINCIPLES.md` — src/superclaude/core/CLAUDE.md:68
- `src/superclaude/core/RESEARCH_CONFIG.md` — src/superclaude/cli/install_core.py:29
- `src/superclaude/core/RULES.md` — src/superclaude/core/CLAUDE.md:67
- `src/superclaude/core/WORKER-CONTRACT.md` — src/superclaude/commands/sweep.md:20
- `src/superclaude/mcp/MCP_Playwright.md` — tests/docs/test_chrome_devtools_mcp_removed.py:14
- `src/superclaude/mcp/MCP_Tavily.md` — tests/docs/test_tavily_doc_alignment.py:114
- `src/superclaude/modes/MODE_Orchestration.md` — tests/core/test_codegraph_guide.py:140 (still never installed, like the other mode files)
- `src/superclaude/output-styles/pragmatic-helper.md` — Makefile:175
- `src/superclaude/output-styles/pragmatic.md` — src/superclaude/cli/pragmatic_helper.py:25
- `src/superclaude/rules/contextual/context_embedding.md` — src/superclaude/rules/core/ib_agent_core.md:48
- `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` — src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470
- `src/superclaude/rules/core/changelog_maintenance.md` — src/superclaude/rules/core/ib_agent_core.md:50
- `src/superclaude/rules/core/file_conventions.md` — src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470
- `src/superclaude/rules/core/ib_agent_core.md` — src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470
- `src/superclaude/rules/core/quality_gates.md` — src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470
- `src/superclaude/rules/core/report_templating.md` — src/superclaude/rules/core/ib_agent_core.md:402
- `src/superclaude/rules/core/tool_selection.md` — src/superclaude/rules/core/ib_agent_core.md:52

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only opening lines of each file were read; removing any file listed by the package test would also require updating that test)

## Summary
- DELETE: 0 | REVIEW: 16 | KEEP: 34 | .gitignore: 0
