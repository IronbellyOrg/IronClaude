# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-23T03:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- access: mcp
- tokens: none

## Resolved symbols

| Item | Where (read in this run) |
|---|---|
| `detect` (gone-row handling) | `src/superclaude/cli/coord_watch/changes.py:421` add-only branch for `inbox` and `pr`; `:434` `row_gone` |
| Change watcher paragraph | `src/superclaude/core/WORKER-CONTRACT.md:175` |
| `change-watcher` pin list | `tests/skills/test_worker_contract.py:405` |
| Results table and intro | `docs/developer-guide/sweep-engine-runbook.md:19`, `:25` to `:37` |
| Seed-input record paragraph | `docs/developer-guide/sweep-engine-runbook.md:142` |
| "had not seeded" lines | `docs/developer-guide/sweep-engine.md:7`, `:9`, `:156`, `:164`, `:170` |
| `CUTOVER_GATES`, date pattern, row tests | `tests/engine/test_runbook.py:250`, `:344`, `:274` to `:352` |

## Dependents

- `tests/engine/test_runbook.py` reads the runbook rows and the guide lines (Tasks 1 and 2).
- `tests/skills/test_worker_contract.py` reads the contract paragraph (Task 3).
- No code symbol is changed by the plan.

## Pre-check

- Task 1: files exist; the cited rows and test names were read. Dependents named.
- Task 2: files exist; the five guide lines were matched by search and lines 7, 9, 156, 164, 170 read.
- Task 3: files exist; the clause is at line 175, the code branch at lines 421 and 434, the pin list at line 405, the runbook paragraph at line 142.
- Dependents of touched symbols that no task names: none found (`gone from the sweep` searched in `src`, `docs`, `tests`, `plugins`: one hit, the contract line).
- Count: 3 tasks checked, 0 missing files, 0 unnamed dependents.
