# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T09:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1783
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1783
- access: MCP
- graph:* token: none. The changed files are Markdown primitives, so lookups used Grep and Read.

## Resolved symbols

Files named by the source were read with Grep and Read: the agent files under src/superclaude/agents, the command files under src/superclaude/commands, sc-cleanup-audit-protocol/SKILL.md, sc-validate-tests-protocol/SKILL.md.

## Dependents

- audit-scanner: src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md:12 relies on its tool list being exactly Read, Grep, Glob.
- rf-qa, rf-qa-qualitative: tests/audit/test_dnsp_*.py, tests/agents/test_tavily_tool_parity.py, src/superclaude/cli/eval/suites/agent_grounding_drift.yaml (line citations).
- closeout --plan wording: tests/skills/test_closeout_protocol.py (lines 2464, 4630), tests/commands/test_closeout_command.py:174.
- agent body text: tests/agents/test_agent_frontmatter_policy.py pins it.

## Pre-check

9 tasks checked: named files exist; cited lines read except troubleshoot --diagnosability-handoff placement and spec-panel --downstream, which the tasks check.
