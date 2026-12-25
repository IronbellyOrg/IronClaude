# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-25T14:50:46Z (the one readiness check of this run, made for the first package `TASK-WF-subIssue1863Part-20261225-145023`; not repeated for this replacement package)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674
- access: mcp
- tokens: none

## Resolved symbols

The source names four new files; none exists yet. No existing symbol is changed by this plan, so no symbol lookup was needed. Facts the plan rests on, checked with read-only shell commands:

| Fact | How checked |
|---|---|
| The pool commit `74166bceb2780e625b227a91e27f94e844af838e` holds 784 files matching `.dev/tasks/done/*/artifacts/retries/*/notes.md` | `git ls-tree -r --name-only <commit> -- .dev/tasks/done` filtered and counted |
| Those files hold 1,835 non-empty lines after line 1; a rough pattern reads about 1,611 as findings, 198 as superseded and about 30 as unparsed (26 plus the 4 lines whose word after the tag has no digit) | `.dev/reflect/pre-subIssue1863-20261225145457/artifacts/count_unparsed.py`, run on 2026-12-25 |
| On the pool commit (a merge commit) `git diff-tree --no-commit-id --name-only -r -m --first-parent` lists 1,277 files and a comparison with the first parent lists 52 | run by both debate advocates of the first review, `.dev/reflect/pre-subIssue1863-20261225145457/adversarial/adversarial/debate-transcript.md` |
| `git diff --cached --merge-base origin/integration --name-only` is accepted by the installed git and exits 0 | run on 2026-12-25 with nothing staged (empty output) |
| `uv run superclaude evidence check` has the options `--staged` and `--range A...B` | `uv run superclaude evidence check --help` |
| `pyproject.toml` sets `testpaths = ["tests"]` and excludes `.dev/` from the linter unless the folder is named | Grep and a `ruff check -v` run for the first package |

## Dependents

None. The plan adds new files in a new folder; nothing in `src/` or `tests/` imports them.

## Pre-check

Checked with Glob and Read (the tasks name only new files, so there is no symbol to look up in the index).

- Tasks 1 to 4: the files they create under `.dev/eval-workspaces/exp-finding-followups/` do not exist yet, as expected for new files.
- The two specification files the Constraints name exist under `.dev/brainstorms/20261225-140602-finding-followups-experiment/`.
- Dependents no task names: none found (new folder, nothing imports it).
- Result: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
