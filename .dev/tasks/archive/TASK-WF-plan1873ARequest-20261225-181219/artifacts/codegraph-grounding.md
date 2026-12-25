# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T16:40:23Z (the one readiness check of this run, made for the first package `TASK-WF-plan1873ARequest-20261225-164023`; the later packages are its regeneration and repairs in the same run, so the check was not repeated)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- access: mcp (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- tokens: none
- This file is carried forward by hand each time the plan is placed in a new package folder (the placement step copies only the plan and `source.md`). Its findings were made for the plan as regenerated (`TASK-WF-plan1873ARequest-20261225-172134`); the repairs since then changed format rules and tests only and named no new file or symbol.

## Resolved symbols

This plan adds new files only, all under `.dev/eval-workspaces/exp-find-then-disprove/`, which does not exist yet (checked with `ls`). It changes no existing symbol and imports none: this piece uses the standard library only, so no graph lookup of a symbol was needed.

| Thing the source names | Where it is | How it was confirmed |
|---|---|---|
| The specification to copy | `.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md`, 481 lines, sha256 `12da6dd68dd59942bccf9b97c5678de2f6f0324d784888185eb4e0613bf4017c` | `sha256sum`, `wc -l` |
| The design to copy | `.dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md`, 167 lines, sha256 `995c321a7270fbb9a921b3527be0dee831c9cdcb52017ad5658d1ec33388b0e8` | `sha256sum`, `wc -l` |
| The format table of the specification | `merged-requirements.md:239-245` (section 4, "Shared formats") | Read |
| The four answer names (`amiss`, `false`, `harm`, `constraint`) | `src/superclaude/skills/sc-implement-protocol/refs/qa.md:345` (the `chk=` line) | Grep with line number |
| The existing code that records one model call (read only, not imported) | `src/superclaude/cli/review/decide/eval/evidence.py:233-249` (no model name found gives no value), `:338` (`seconds` may be empty) | Read |
| Default test paths | `pyproject.toml:103` (`testpaths = ["tests"]`) | Read |
| The folder layout | `design-spec.md`, section 2 (`ftd/formats.py`, `tests/` with a `conftest.py`) | Read |

## Dependents

No existing file imports from the new folder, and the new code imports no existing project module. Nothing that exists depends on this change.

## Pre-check

- Files named by tasks that must already exist: the two documents above, `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (Task 3) and `pyproject.toml` (Constraints). All exist.
- Files named by tasks that must not exist yet: everything under `.dev/eval-workspaces/exp-find-then-disprove/` (the directory is absent; git does not ignore paths under it, checked with `git check-ignore`).
- The untracked-file remainder that Task 1 saves is empty today (checked: `git status --short --untracked-files=all` shows only paths under `.dev/tasks/`, `.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/` and `.dev/reflect/`).
- Symbols touched: none existing. Dependents left unnamed by a task: none found.
- Count: 5 tasks checked, 0 unresolved names. Plan: the `.md` file named like the package folder above this one.
