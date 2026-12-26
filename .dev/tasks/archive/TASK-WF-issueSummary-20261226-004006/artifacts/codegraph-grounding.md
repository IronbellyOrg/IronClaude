# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed"; the status also reports pending references from an interrupted index run, so caller rows would be leads only)
- checked_at: 2026-12-26T00:40:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919
- access: mcp
- tokens: graph:empty (every file this plan names is Markdown, which codegraph does not index; Glob, Grep and Read were used)

## Resolved symbols

The source names no code symbol. Files and folders it names, confirmed on disk:

- `src/superclaude/commands/`: 46 command files (`*.md` without `README.md`), counted with `ls`.
- `src/superclaude/skills/`: 38 skill folders, counted with `ls -d`.
- `src/superclaude/commands/decide.md`, `src/superclaude/skills/sc-decide-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/core/WORKER-CONTRACT.md`: named by the source and its accuracy check.
- `docs/designs/`: exists; `docs/designs/decide-call-sites.md` does not exist yet.

## Dependents

None. The plan adds one new Markdown file and changes no existing file, so no caller or dependent has to keep working or be updated.

## Pre-check

Checked with a shell loop over every backticked `src/`, `docs/` and `.dev/` path in the plan (no new readiness check; the files are Markdown, so the floor was used):

- Tasks 1 to 6: every named path exists, except `docs/designs/decide-call-sites.md`, which Task 1 creates.
- All 46 command file names and all 38 skill folder names on disk appear in the plan (Task 2, Task 3, Task 4); none is unnamed.
- Symbols: none named. Dependents no task names: none found (the plan changes no existing file).

