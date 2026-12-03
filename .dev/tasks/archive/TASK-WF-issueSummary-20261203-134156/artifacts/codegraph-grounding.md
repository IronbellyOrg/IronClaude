# Codegraph grounding

## Run state

- index_state: fresh (4943 files, 0 pending file changes), with a degraded note: `codegraph_status` reports 108173 unresolved references from an interrupted index run, so caller and impact edges may be missing. Token: graph:degraded
- checked_at: 2026-12-03T13:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774
- access: mcp
- Decision: the scope is documentation prose, so lookups used Grep and Read (the floor). HEAD equals the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6, so line numbers of the source were checked on this checkout.

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md`: L4 row at line 196 ("1 per rolling 60 minutes, 2 per lineage"), restart-budget bullet at line 201, Never bullet at line 442 ("relaunch a dead worker by itself"), coordinator role sentence at line 77.
- `docs/user-guide/orchestrator-mode.md:11` (outward actions are the coordinator's alone) and `:19` (a session you opened).
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:219` and `:2179` (performs every outward action).
- `docs/designs/issue-pipeline-fu1.md:32,49,138` (approval label wording).
- `docs/designs/issue-watcher.md:3` (never run live), `:1015` (R37 history, keep).
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md:13,57` (Nothing manual; organization field `Approved`).
- `.dev/iterations/iteration-3/epics/E1-ryan.md:223,388` (R38 covers merging; restart at most once an hour).
- Other lines named in the source were not re-verified one by one; each task tells the executor to re-read the line before editing.

## Dependents

- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` must stay byte-identical to `src/superclaude/core/HOW-WE-WORK.md`.
- `src/superclaude/core/CLAUDE.md` holds a copy of the HOW-WE-WORK level table.
- `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_protocol.py` pin contract and claim wording.

## Pre-check

All 16 tasks name files that exist at the baseline (checked with Glob and Grep; `tests/docs` may not exist, and Task 16 allows creating the new test file there). Line 191 of `src/superclaude/skills/sc-issue-protocol/refs/claim.md` holds the stops-after-implementation message. Line-level claims for the design documents are re-checked by the executor before each edit (stated in Constraints). Dependents not named by a task: none found. Floor used (Grep, Glob, Read); no codegraph lookup was run because the scope is prose.
