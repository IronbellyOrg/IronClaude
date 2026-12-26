# Codegraph grounding

## Run state

- index_state: fresh (the one readiness check of this run, made for the first package `TASK-WF-issueSummary-20261226-004006`; it was not run again for this replacement package)
- checked_at: 2026-12-26T00:40:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919
- access: mcp
- tokens: graph:empty (every file this plan names is Markdown or a script cited by line, which the lookups do not cover; Glob, Grep and Read were used)

## Resolved symbols

The source names no code symbol. Files and folders it names, confirmed on disk:

- `src/superclaude/commands/`: 46 command files (`*.md` without `README.md`), counted with `ls`.
- `src/superclaude/skills/`: 38 skill folders, counted with `ls -d` (the folder also holds one file, `__init__.py`, which is not a skill folder).
- `src/superclaude/commands/decide.md`, `src/superclaude/skills/sc-decide-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/core/WORKER-CONTRACT.md`: named by the source.
- The places the first review found, each confirmed with a Read of the line: `src/superclaude/skills/sc-release-split-protocol/SKILL.md` lines 177, 228, 374; `src/superclaude/commands/cleanup.md` lines 142 to 144; `src/superclaude/commands/task.md` line 95; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 359; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` line 77; `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 38; `src/superclaude/skills/ccsession-tag/session_keep.py` line 1111; `src/superclaude/skills/sc-task-protocol/SKILL.md` lines 235 to 236.
- Size of the helper read: the skill folders hold 259 Markdown files, 81 Python files and 25 shell scripts; the command files hold 6,467 lines.
- `docs/designs/`: exists; `docs/designs/decide-call-sites.md` does not exist yet.

## Dependents

None. The plan adds one new Markdown file and changes no existing file, so no caller or dependent has to keep working or be updated.

## Pre-check

Checked with a shell loop over every backticked `src/`, `docs/` and `.dev/` path in the plan (no new readiness check; the floor was used):

- Tasks 1 to 6: every named path exists, except `docs/designs/decide-call-sites.md`, which Task 1 creates.
- All 46 command file names and all 38 skill folder names on disk appear in the plan (Task 2, Task 3, Task 4); none is unnamed.
- Symbols: none named. Dependents no task names: none found (the plan changes no existing file).
