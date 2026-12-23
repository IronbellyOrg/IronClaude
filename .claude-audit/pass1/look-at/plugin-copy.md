# Look at: plugin-copy (17 files)

A person decides. Not a removal list.

- `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` (batch 56): panel usage examples; not built; outdated copy on drift list (line 43), so removal needs list update.
- `plugins/superclaude/core/BUSINESS_SYMBOLS.md` (batch 56): business symbol table; not built; outdated copy on drift list (line 44).
- `plugins/superclaude/core/PRINCIPLES.md` (batch 56): engineering principles; identical to source copy; not built; no specific reader found.
- `plugins/superclaude/core/RESEARCH_CONFIG.md` (batch 56): research settings; not built; on drift list (line 45) and in `.secrets.baseline:178`.
- `plugins/superclaude/core/RULES.md` (batch 56): behavior rules; identical to source copy; not built; no specific reader found.
- `plugins/superclaude/examples/deep_research_workflows.md` (batch 56): research examples; not built; outdated copy on drift list (line 46).
- `plugins/superclaude/mcp/MCP_Context7.md` (batch 56): documentation lookup server guide; not built; outdated copy on drift list (line 54).
- `plugins/superclaude/mcp/MCP_Morphllm.md` (batch 56): bulk editing server guide; not built; outdated copy on drift list (line 55).
- `plugins/superclaude/mcp/MCP_Tavily.md` (batch 56): web search server guide; not built; outdated copy on drift list (line 57).
- `plugins/superclaude/mcp/configs/context7.json` (batch 04): identical to the `src/` copy; plugin build skips `mcp/`; no test reads this copy.
- `plugins/superclaude/modes/MODE_Brainstorming.md` (batch 56): brainstorming mode; identical to source copy; not built; no specific reader found.
- `plugins/superclaude/modes/MODE_Business_Panel.md` (batch 57): Stale copy; plugin build skips `modes/`; drift list (docs/testing/release/plugin-drift.md:58) would need updating.
- `plugins/superclaude/modes/MODE_DeepResearch.md` (batch 57): Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:59, which a test checks.
- `plugins/superclaude/modes/MODE_Introspection.md` (batch 08): identical to source twin; plugin build skips modes; test globs (`test_codegraph_guide.py:232`) still scan the folder.
- `plugins/superclaude/modes/MODE_Orchestration.md` (batch 57): Stale copy, not built; named by tests/core/test_codegraph_guide.py:141 and plugin-drift.md:60.
- `plugins/superclaude/modes/MODE_Task_Management.md` (batch 57): Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:61, which a test checks.
- `plugins/superclaude/modes/MODE_Token_Efficiency.md` (batch 57): Identical to source copy; not built; no reference to this plugin path found.
