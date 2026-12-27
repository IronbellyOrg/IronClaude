# Reference search before removing the modes and MCP folders

Command per name: `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`. Files that hold a hit are listed; hits inside the four removed folders are left out.

- `MCP_Airis-Agent.md`: `docs/developer-guide/technical-architecture.md`, `tests/unit/test_cli_install.py`
- `MCP_Auggie.md`: `tests/unit/test_cli_install.py`
- `MCP_Context7.md`: `docs/testing/release/plugin-drift.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/unit/test_cli_install.py`
- `MCP_Mindbase.md`: `docs/developer-guide/technical-architecture.md`, `tests/unit/test_cli_install.py`
- `MCP_Morphllm.md`: `docs/reference/complexity-consumer-inventory.md`, `docs/testing/release/plugin-drift.md`, `tests/unit/test_cli_install.py`
- `MCP_Playwright.md`: `docs/testing/release/plugin-drift.md`, `tests/docs/test_chrome_devtools_mcp_removed.py`, `tests/unit/test_cli_install.py`
- `MCP_Tavily.md`: `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md`, `docs/testing/release/plugin-drift.md`, `docs/testing/v5.0.0/post-release-report.md`, `docs/testing/v5.0.0/user/D02-mcp-servers.md`, `docs/testing/v6.4.0/user/D02-mcp-servers.md`, `docs/user-guide/mcp-servers.md`, `src/superclaude/core/RESEARCH_CONFIG.md`, `src/superclaude/examples/deep_research_workflows.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/docs/test_tavily_doc_alignment.py`, `tests/unit/test_cli_install.py`
- `MODE_Brainstorming.md`: `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/unit/test_cli_install.py`
- `MODE_Business_Panel.md`: `docs/designs/decide-call-sites.md`, `docs/testing/master-51f0c9a1/audit.log`, `docs/testing/master-51f0c9a1/post-release-report.md`, `docs/testing/release/plugin-drift.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/unit/test_cli_install.py`
- `MODE_DeepResearch.md`: `docs/developer-guide/agent-dispositions.md`, `docs/testing/release/plugin-drift.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `tests/unit/test_cli_install.py`
- `MODE_Introspection.md`: `tests/unit/test_cli_install.py`
- `MODE_Orchestration.md`: `docs/testing/release/plugin-drift.md`, `tests/core/test_codegraph_guide.py`, `tests/unit/test_cli_install.py`
- `MODE_Task_Management.md`: `docs/mcp/mcp-integration-policy.md`, `docs/testing/release/plugin-drift.md`, `tests/unit/test_cli_install.py`
- `MODE_Token_Efficiency.md`: `tests/unit/test_cli_install.py`
- `__init__.py`: a package marker name shared by the whole repository; not listed.
- `airis-agent.json`: `tests/unit/test_cli_install.py`
- `auggie.json`: `tests/unit/test_cli_install.py`
- `context7.json`: `tests/unit/test_cli_install.py`
- `mindbase.json`: `tests/unit/test_cli_install.py`
- `morphllm.json`: `tests/cli/test_install_mcp_registry.py`, `tests/unit/test_cli_install.py`
- `playwright.json`: `tests/docs/test_chrome_devtools_mcp_removed.py`, `tests/unit/test_cli_install.py`

## Removed files (40)

- `plugins/superclaude/mcp/MCP_Context7.md`
- `plugins/superclaude/mcp/MCP_Morphllm.md`
- `plugins/superclaude/mcp/MCP_Playwright.md`
- `plugins/superclaude/mcp/MCP_Tavily.md`
- `plugins/superclaude/mcp/__init__.py`
- `plugins/superclaude/mcp/configs/__init__.py`
- `plugins/superclaude/mcp/configs/context7.json`
- `plugins/superclaude/mcp/configs/morphllm.json`
- `plugins/superclaude/mcp/configs/playwright.json`
- `plugins/superclaude/modes/MODE_Brainstorming.md`
- `plugins/superclaude/modes/MODE_Business_Panel.md`
- `plugins/superclaude/modes/MODE_DeepResearch.md`
- `plugins/superclaude/modes/MODE_Introspection.md`
- `plugins/superclaude/modes/MODE_Orchestration.md`
- `plugins/superclaude/modes/MODE_Task_Management.md`
- `plugins/superclaude/modes/MODE_Token_Efficiency.md`
- `plugins/superclaude/modes/__init__.py`
- `src/superclaude/mcp/MCP_Airis-Agent.md`
- `src/superclaude/mcp/MCP_Auggie.md`
- `src/superclaude/mcp/MCP_Context7.md`
- `src/superclaude/mcp/MCP_Mindbase.md`
- `src/superclaude/mcp/MCP_Morphllm.md`
- `src/superclaude/mcp/MCP_Playwright.md`
- `src/superclaude/mcp/MCP_Tavily.md`
- `src/superclaude/mcp/__init__.py`
- `src/superclaude/mcp/configs/__init__.py`
- `src/superclaude/mcp/configs/airis-agent.json`
- `src/superclaude/mcp/configs/auggie.json`
- `src/superclaude/mcp/configs/context7.json`
- `src/superclaude/mcp/configs/mindbase.json`
- `src/superclaude/mcp/configs/morphllm.json`
- `src/superclaude/mcp/configs/playwright.json`
- `src/superclaude/modes/MODE_Brainstorming.md`
- `src/superclaude/modes/MODE_Business_Panel.md`
- `src/superclaude/modes/MODE_DeepResearch.md`
- `src/superclaude/modes/MODE_Introspection.md`
- `src/superclaude/modes/MODE_Orchestration.md`
- `src/superclaude/modes/MODE_Task_Management.md`
- `src/superclaude/modes/MODE_Token_Efficiency.md`
- `src/superclaude/modes/__init__.py`

## Documents and files that pointed at one (21)

- `docs/designs/decide-call-sites.md`
- `docs/developer-guide/agent-dispositions.md`
- `docs/developer-guide/technical-architecture.md`
- `docs/mcp/mcp-integration-policy.md`
- `docs/reference/complexity-consumer-inventory.md`
- `docs/testing/master-51f0c9a1/audit.log`
- `docs/testing/master-51f0c9a1/post-release-report.md`
- `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md`
- `docs/testing/release/plugin-drift.md`
- `docs/testing/v5.0.0/post-release-report.md`
- `docs/testing/v5.0.0/user/D02-mcp-servers.md`
- `docs/testing/v6.4.0/user/D02-mcp-servers.md`
- `docs/user-guide/mcp-servers.md`
- `src/superclaude/core/RESEARCH_CONFIG.md`
- `src/superclaude/examples/deep_research_workflows.md`
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`
- `tests/cli/test_install_mcp_registry.py`
- `tests/core/test_codegraph_guide.py`
- `tests/docs/test_chrome_devtools_mcp_removed.py`
- `tests/docs/test_tavily_doc_alignment.py`
- `tests/unit/test_cli_install.py`
