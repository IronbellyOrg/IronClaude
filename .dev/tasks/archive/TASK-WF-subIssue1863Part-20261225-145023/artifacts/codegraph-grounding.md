# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-25T14:50:46Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- access: mcp
- tokens: none

## Resolved symbols

The source names four new files; none exists yet (Glob `.dev/eval-workspaces/*/test_*.py` and the folder `.dev/eval-workspaces/exp-finding-followups/` returned nothing). No existing symbol is changed by this plan, so no symbol lookup was needed. Facts the plan rests on, checked with Grep and read-only shell commands:

| Fact | How checked |
|---|---|
| The pool commit `74166bceb2780e625b227a91e27f94e844af838e` holds 784 files matching `.dev/tasks/done/*/artifacts/retries/*/notes.md` | `git ls-tree -r --name-only <commit> -- .dev/tasks/done` filtered and counted |
| A notes file's line 1 is a commit id; finding lines look like `A1 r1-1 F1.1 note <path>:<line> ac=<...> n,n,n,n <text>` | `git show <commit>:<path>` on four notes files |
| `pyproject.toml:103` sets `testpaths = ["tests"]`, so the runner tests run only when the folder is named | Grep |
| `pyproject.toml:174-175` excludes `.dev/` from the linter, but the linter does check the folder when it is named on the command line | `uv run ruff check --no-cache -v .dev/eval-workspaces/shadow-model-combos/analysis/` printed "Checked 1 files" |
| The repository has no `conftest.py` at its root; `tests/conftest.py` is not loaded for tests outside `tests/` | `ls` |

## Dependents

None. The plan adds new files in a new folder; nothing in `src/` or `tests/` imports them.

## Pre-check

Checked with Glob, Grep and Read (the tasks name only new files, so there is no symbol to look up in the index).

- Tasks 1 to 4: the five files they create (`schema.py`, `test_schema.py`, `notes.py`, `test_notes.py`, `.gitignore`, `cases.json` under `.dev/eval-workspaces/exp-finding-followups/`) do not exist yet, as expected for new files.
- The two specification files the Constraints name exist under `.dev/brainstorms/20261225-140602-finding-followups-experiment/`.
- The dispute line form in Task 2 was read from `~/.claude/skills/sc-implement-protocol/refs/qa.md:200`; `git grep -i dispute` over the notes files at the pool commit returned no line.
- Dependents no task names: none found (new folder, nothing imports it).
- Result: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
