# SuperClaude Agents

This directory contains agent definition files for specialized AI agents.

## Important

`src/superclaude/agents/` is the source of truth for these agents.

When updating an agent:

1. Edit the file in `src/superclaude/agents/`
2. Run `make sync-dev`

## Paths inside agent files

Agents run in other projects after `superclaude install`, where `src/superclaude/` does not exist. Never point an agent at another primitive with a `src/superclaude/...` path; use `~/.claude/skills/<name>/SKILL.md`, `~/.claude/agents/<name>.md` or `~/.claude/commands/sc/<name>.md`. See the "Never Hardcode `src/superclaude/` Paths" rule in the repository `CLAUDE.md`.
