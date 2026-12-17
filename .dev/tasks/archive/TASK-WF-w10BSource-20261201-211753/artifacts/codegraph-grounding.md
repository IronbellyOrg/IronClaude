# Codegraph grounding: TASK-WF-w10BSource-20261201-211753

## Run state

- index_state: fresh (MCP status 2026-12-01T21:17Z: 0 added, 0 modified, 0 removed; 4696 files)
- access: mcp (lookup tools listed)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-818
- tokens: none

## Resolved symbols

- `launch_argv` function, `src/superclaude/cli/issue_watch/launch.py:145` (12-element argv, no permission flag; read in full, lines 145 to 166)
- `retry_argv` function, `src/superclaude/cli/issue_watch/launch.py:169` (read, lines 169 to 182)
- claim launcher argv, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2012` to `2016` (read; found by Grep, markdown and Python outside the graph's symbol list)

## Dependents

The plan changes no symbol. `launch_argv` has 24 callers (shown 20/24): `retry_argv`, `launch` (`launch.py:413`) and 22 tests (`tests/issue_watch/test_launch.py`, `test_security_invariants.py`, `test_cli.py`, `test_no_text.py`). None is touched, so no dependent needs an update. The tests that pin the 12 and 14 element argv (`test_launch.py:141`, `test_security_invariants.py:986`) stay valid, which is the claim the new file makes about the argv.

Docs that name the new file: `docs/designs/issue-watcher-setup.md` (lines 5, 266, 619, 623), `docs/designs/issue-watcher.md` (lines 33, 775, 854), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 1076). Line 775 of `docs/designs/issue-watcher.md` says the file "is written by the owner during FU-1", which the runbook (section 14.1.2) now contradicts. Not in this plan's scope: reported for the coordinator.

## Pre-check

2026-12-01 21:25 UTC, advisory, read-only. 5 tasks checked. Every file the plan names exists (`docs/designs/issue-watcher-setup.md`, `docs/designs/issue-pipeline-fu1.md`, `launch.py`, `orca_worktree.py`); `docs/designs/issue-watcher-live-test.md` is absent, as Task 1 expects. Anchors confirmed by grep: fu1 `RECORDED: a` at line 152, owner acceptance quote at line 18; runbook verdict list at lines 637 to 645, section 14.2 rule at line 660, R19 row at line 679, FU-6 row at line 706; `launch_argv` at `launch.py:145`, `retry_argv` at `launch.py:169`, claim argv at `orca_worktree.py:2013`. Dependents of touched symbols: none touched, so none unlisted. No `graph:*` note.
