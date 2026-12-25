# Plugin drift baseline (row P1)

The plugin copy in `plugins/superclaude/` is a second install path and it is already stale against the source tree. This file records how stale it is, so that the test `tests/skills/test_release_testing_baselines.py` can fail on any change to that state without demanding that the plugin be refreshed (a refresh is a separate decision). `make build-plugin` is not a refresh.

## How the lists were made

A twin is a file of `plugins/superclaude/` whose same relative path also exists as a file under `src/superclaude/`. Every plugin file was compared byte for byte with its twin (`cmp`). A plugin file with no twin is never listed (today only `skills/sc-recommend/refs/HOW-WE-WORK.md`, a copy kept by hand). `__pycache__` folders are ignored. Package markers (`__init__.py`) count as twins, so the totals are 143 twins of which 50 differ; a count that leaves the markers out gives 131 twins.

The test fails on a plugin file that differs from its twin and is not in the list below, on a listed file that now matches its twin or is gone (shrink the list), and on a changed count.

## Files that differ from their source twin

One path per line, sorted. The test reads every line of this file that is exactly a `plugins/superclaude/...` path.

```text
plugins/superclaude/__init__.py
plugins/superclaude/agents/backend-architect.md
plugins/superclaude/agents/deep-research-agent.md
plugins/superclaude/agents/deep-research.md
plugins/superclaude/agents/performance-engineer.md
plugins/superclaude/agents/python-expert.md
plugins/superclaude/agents/quality-engineer.md
plugins/superclaude/agents/refactoring-expert.md
plugins/superclaude/agents/root-cause-analyst.md
plugins/superclaude/agents/security-engineer.md
plugins/superclaude/agents/self-review.md
plugins/superclaude/agents/socratic-mentor.md
plugins/superclaude/agents/system-architect.md
plugins/superclaude/agents/technical-writer.md
plugins/superclaude/commands/analyze.md
plugins/superclaude/commands/brainstorm.md
plugins/superclaude/commands/business-panel.md
plugins/superclaude/commands/cleanup.md
plugins/superclaude/commands/design.md
plugins/superclaude/commands/document.md
plugins/superclaude/commands/explain.md
plugins/superclaude/commands/reflect.md
plugins/superclaude/commands/research.md
plugins/superclaude/commands/spec-panel.md
plugins/superclaude/commands/task.md
plugins/superclaude/commands/test.md
plugins/superclaude/commands/troubleshoot.md
plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md
plugins/superclaude/core/BUSINESS_SYMBOLS.md
plugins/superclaude/core/RESEARCH_CONFIG.md
plugins/superclaude/examples/deep_research_workflows.md
plugins/superclaude/hooks/hooks.json
plugins/superclaude/hooks/scripts/auggie-flag-clear.sh
plugins/superclaude/hooks/scripts/freshness-file-changed.sh
plugins/superclaude/hooks/scripts/freshness-post-read.sh
plugins/superclaude/hooks/scripts/freshness-pre-edit.sh
plugins/superclaude/hooks/scripts/freshness-session-start.sh
plugins/superclaude/hooks/scripts/freshness-subagent-start.sh
plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh
plugins/superclaude/hooks/scripts/freshness-user-prompt.sh
plugins/superclaude/mcp/MCP_Context7.md
plugins/superclaude/mcp/MCP_Morphllm.md
plugins/superclaude/mcp/MCP_Playwright.md
plugins/superclaude/mcp/MCP_Tavily.md
plugins/superclaude/modes/MODE_Business_Panel.md
plugins/superclaude/modes/MODE_DeepResearch.md
plugins/superclaude/modes/MODE_Orchestration.md
plugins/superclaude/modes/MODE_Task_Management.md
plugins/superclaude/skills/confidence-check/SKILL.md
plugins/superclaude/skills/confidence-check/confidence.ts
```

## The four counts of the plugin copy

The counting rule, the same as the one row P1 prints:

- `commands`: the `*.md` files directly in `plugins/superclaude/commands/`, not counting a file whose name contains `README`.
- `skills`: the folders directly in `plugins/superclaude/skills/`.
- `agents`: the `*.md` files directly in `plugins/superclaude/agents/`.
- `hook_scripts`: every entry directly in `plugins/superclaude/hooks/scripts/`.

The counts line, which the test reads (exactly one line of this file has this shape):

```text
commands=22 skills=7 agents=20 hook_scripts=15
```
