# Codegraph grounding for TASK-WF-issue1623TheCoor-20261222-173739

## Run state

- index_state: fresh (taken from the first package of this run; no new readiness check)
- checked_at: 2026-12-22T16:55:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
- degraded: graph:unresolved (incomplete caller edges; every caller row was confirmed with Grep or Read)

## Resolved symbols

Same files and symbols as the superseded package TASK-WF-issue1623TheCoor-20261222-165439 (its artifacts/codegraph-grounding.md is in the archive). Added in this package: `ask_format._HARD` (`src/superclaude/cli/sweep/ask_format.py` line 95) and `store.finish_relay` (`src/superclaude/cli/asks/store.py` line 333).

## Dependents

As in the superseded package, plus `tests/skills/test_coordinator_protocol.py` lines 691 to 697 (row-count test) and `tests/asks/test_asks.py` lines 1247 to 1278 (the `coverage_excluded` reopen test).

## Pre-check

The files and line numbers named by the plan were read in the first review run; the citations added by the regeneration (`store.py` line 333, `ask_format.py` line 95, the two test ranges above) were read in this run.
