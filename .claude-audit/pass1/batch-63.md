# Batch 63 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/examples/deep_research_workflows.md` — example `/sc:research` walkthroughs; `examples/` is not installed and the only hit in src/tests/scripts/plugins is the package file list at tests/unit/test_cli_install.py:113; no reader found.
- [ ] `src/superclaude/examples/tdd_template.md` — Technical Design Document template (version "1.2"); a second file of the same name is at src/superclaude/templates/documents/tdd_template.md; only the file list at tests/unit/test_cli_install.py:113 names this copy. Likely duplicate.
- [ ] `src/superclaude/hooks/README.md` — folder note saying hooks are copied from `plugins/superclaude/hooks/` and "In v5.0" plugins will be used directly; that contradicts the project rule that `src/` is the source, and no plugins/superclaude/hooks/README.md exists. Stale.
- [ ] `src/superclaude/scripts/README.md` — folder note with the same "edit in plugins/, copy to src/" claim; lists 2 files but the folder also holds `ic`; no plugins/superclaude/scripts/README.md exists. Stale.
- [ ] `src/superclaude/mcp/MCP_Airis-Agent.md` — description of the Airis Agent tool server; `mcp/` docs are not installed or loaded; only the file list at tests/unit/test_cli_install.py:130 names it. No loader found.
- [ ] `src/superclaude/mcp/MCP_Auggie.md` — description of the Auggie code-search server (content looks current); not installed or loaded; only the file list at tests/unit/test_cli_install.py:130 names it. No loader found.
- [ ] `src/superclaude/mcp/MCP_Mindbase.md` — description of the MindBase memory server; not installed or loaded; only the file list at tests/unit/test_cli_install.py:130 names it. No loader found.
- [ ] `src/superclaude/mcp/MCP_Morphllm.md` — description of the Morphllm bulk-edit server; not installed or loaded; only the file lists at tests/unit/test_cli_install.py:130 and :393 name it. No loader found.
- [ ] `src/superclaude/modes/MODE_Task_Management.md` — task-management mode text; docs/developer-guide/technical-architecture.md:242 says mode files are not installed and nothing reads them; only the file list at tests/unit/test_cli_install.py:139 names it.
- [ ] `src/superclaude/modes/MODE_Token_Efficiency.md` — compressed-output mode text; same status (not installed, no reader, technical-architecture.md:242); only the file list at tests/unit/test_cli_install.py:140 names it.
- [ ] `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` — map of the "Rigorflow Framework" repo (version 5.2, dated 2025-10-29), claims session-hook auto-loading; installed by folder copy, but likely describes a layout that is not this repo. Body not checked against the tree.
- [ ] `src/superclaude/rules/core/agent_discipline_hook.md` — "MANDATORY CHECKPOINT" rule text without frontmatter; installed by folder copy, but the only filename hit in src/tests/scripts/plugins/docs guides is the file list at tests/unit/test_cli_install.py:151; no hook found that reads it.

## Keep (verified legitimate)

- `src/superclaude/core/RESEARCH_CONFIG.md` — research depth settings, installed core file (referenced by: src/superclaude/cli/install_core.py:29, tests/core/test_research_config.py:13)
- `src/superclaude/core/RULES.md` — behavioral rules, installed core file (referenced by: src/superclaude/cli/install_core.py:30, src/superclaude/core/CLAUDE.md:67)
- `src/superclaude/core/WORKER-CONTRACT.md` — rules for commands run as Orca workers (referenced by: src/superclaude/cli/install_core.py:31, tests/skills/test_worker_contract.py:19)
- `src/superclaude/mcp/MCP_Context7.md` — Context7 docs-server description (referenced by: src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:17)
- `src/superclaude/mcp/MCP_Playwright.md` — Playwright server description (referenced by: tests/docs/test_chrome_devtools_mcp_removed.py:14)
- `src/superclaude/mcp/MCP_Tavily.md` — canonical Tavily capability reference (referenced by: tests/docs/test_tavily_doc_alignment.py:114)
- `src/superclaude/modes/MODE_Brainstorming.md` — brainstorming mode text, not installed (referenced by: src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:9)
- `src/superclaude/modes/MODE_Business_Panel.md` — business panel mode text, not installed (referenced by: src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:9)
- `src/superclaude/modes/MODE_DeepResearch.md` — research mode text, not installed (referenced by: src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:17, src/superclaude/modes/MODE_Orchestration.md:41)
- `src/superclaude/modes/MODE_Orchestration.md` — tool-selection mode text, content pinned by a test (referenced by: tests/core/test_codegraph_guide.py:140)
- `src/superclaude/output-styles/pragmatic-helper.md` — generated helper-agent style, read at subagent start (referenced by: src/superclaude/hooks/scripts/pragmatic-subagent.js:7, src/superclaude/cli/pragmatic_helper.py:26)
- `src/superclaude/output-styles/pragmatic.md` — Pragmatic output style, source of the helper file (referenced by: src/superclaude/cli/pragmatic_helper.py:25; installed by src/superclaude/cli/install_user_setup.py:209)
- `src/superclaude/rules/contextual/context_embedding.md` — context review rule, installed rule group "contextual" (referenced by: src/superclaude/cli/install_user_setup.py:40, src/superclaude/rules/core/ib_agent_core.md:48)
- `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` — evidence and completion rules (referenced by: tests/skills/test_review_severity_rule.py:473)
- `src/superclaude/rules/core/anti_sycophancy.md` — anti-flattery rules (referenced by: tests/skills/test_review_severity_rule.py:477)
- `src/superclaude/rules/core/changelog_maintenance.md` — changelog rules used by the release procedure (referenced by: docs/developer-guide/release-procedure.md:5)
- `src/superclaude/rules/core/file_conventions.md` — file and task naming rules (referenced by: src/superclaude/rules/core/ib_agent_core.md:44, src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:474)
- `src/superclaude/rules/core/ib_agent_core.md` — core task-execution rules (referenced by: tests/skills/test_issue_worker_agents.py:905, src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:180)
- `src/superclaude/rules/core/quality_gates.md` — output quality checks (referenced by: tests/cli/test_install_user_setup.py:44, src/superclaude/rules/core/ib_agent_core.md:42)
- `src/superclaude/rules/core/report_templating.md` — stub-first report rule (referenced by: src/superclaude/rules/core/ib_agent_core.md:402)
- `src/superclaude/rules/core/tool_selection.md` — tool choice rules (referenced by: src/superclaude/rules/core/ib_agent_core.md:52)
- `src/superclaude/rules/prompts/agent_library.md` — list of worker and review agents with prompt paths (referenced by: src/superclaude/rules/core/ib_agent_core.md:343)
- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` — generic reviewer prompt (referenced by: tests/skills/test_review_severity_rule.py:187)
- `src/superclaude/rules/prompts/automated_qa_workflow_worker_prompt.md` — generic worker prompt (referenced by: src/superclaude/rules/core/ib_agent_core.md:368)
- `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` — code-analysis reviewer prompt (referenced by: tests/skills/test_review_severity_rule.py:188)
- `src/superclaude/rules/prompts/doc_code_analyst_worker_prompt.md` — code-analysis worker prompt (referenced by: src/superclaude/rules/prompts/agent_library.md:58)
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` — review-loop prompts for `/sc:spec-panel` (referenced by: tests/review/test_review_rules_text.py:9, src/superclaude/commands/spec-panel.md:268)
- `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` — documentation reviewer prompt (referenced by: tests/skills/test_review_severity_rule.py:189)
- `src/superclaude/rules/prompts/documentation_expert_worker_prompt.md` — documentation worker prompt (referenced by: src/superclaude/rules/prompts/agent_library.md:59)
- `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` — candidate-scoring reviewer prompt (referenced by: tests/skills/test_review_severity_rule.py:190)
- `src/superclaude/rules/prompts/recruiting_expert_worker_prompt.md` — candidate-scoring worker prompt (referenced by: src/superclaude/rules/prompts/agent_library.md:60)
- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` — model tier table with scores and prices, updated 2026-12-22 (referenced by: src/superclaude/skills/ccsession-tag/README.md:714)
- `src/superclaude/skills/ccsession-tag/README.md` — guide to the ccsession command and model shim (referenced by: src/superclaude/skills/ccsession-tag/SKILL.md:45, tests/skills/test_turn_end_marker.py:50)
- `src/superclaude/skills/ccsession-tag/SKILL.md` — marker file that makes the installer copy the ccsession folder; the command itself is retired (skill-folder loading convention; its own text at line 10-13 states this)
- `src/superclaude/skills/confidence-check/SKILL.md` — pre-implementation confidence check skill (referenced by: src/superclaude/cli/install_skill.py:19, src/superclaude/core/RULES.md:57)
- `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` — adversarial debate and merge skill (skill-folder loading convention; its refs are pinned by tests/adversarial/test_scoring_contract_376.py:113)
- `src/superclaude/skills/sc-adversarial-protocol/refs/artifact-templates.md` — output formats for the debate pipeline (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:122)
- `src/superclaude/skills/sc-adversarial-protocol/refs/debate-protocol.md` — step-by-step debate protocol (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:81)

## Add to .gitignore

(none)

## Remaining / Not Audited

- None. Method note: the first 25 lines of all 50 files were read. Reference searches covered `src/`, `tests/`, `scripts/`, `plugins/` and parts of `docs/`; `.dev/` was not searched. The body of `DIRECTORY_STRUCTURE.md` was not compared with the real tree, and drift between `src/` and the `plugins/` copies was not checked.

## Summary

- DELETE: 0 | REVIEW: 12 | KEEP: 38 | .gitignore: 0
