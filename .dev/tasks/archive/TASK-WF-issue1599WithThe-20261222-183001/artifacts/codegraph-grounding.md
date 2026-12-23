# Codegraph grounding: TASK-WF-issue1599WithThe-20261222-183001

This package replaces TASK-WF-issue1599WithThe-20261222-181438 (regenerate route, review 1). The run state and the resolved symbols of that package's artifact (now at .dev/tasks/archive/TASK-WF-issue1599WithThe-20261222-181438/artifacts/codegraph-grounding.md) still hold: the readiness check runs once per run and is not repeated.

## Run state

- index_state: fresh (checked 2026-12-22T18:14:38Z by the first generation of this run)
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
- access: mcp; tokens: graph:truncated on every caller list (interrupted index run), each row confirmed with Grep and Read

## Resolved symbols

Unchanged from the archived artifact (same files and symbols).

## Dependents

The archived artifact's table plus the dependents that review 1 found and that this plan now names:

| Changed symbol | Dependent added | Named by task |
|---|---|---|
| `Row.fields()` (new key `progress`) | tests/coord_watch/test_changes.py:119-131 (exact six-key `new_row` expectation); `announce()` in src/superclaude/cli/coord_watch/changes.py:309-311 copies `row.fields()` | Task 5, Task 6 |
| PreToolUse Bash registrations | tests/hooks/test_freshness_subagent_start_policy.py:103-116 (exact set of three Bash commands) | Task 8, Task 10 |

## Pre-check

Run after the Wave 3 gate on this package; read-only; Grep, Glob and Read.

- Files named by tasks that exist: all, except the files the plan creates (the new gate script, its test file and the `./artifacts/` evidence files).
- Symbols that resolve: those of the archived artifact, plus `announce` (changes.py:309), `bash_commands` (tests/hooks/test_freshness_subagent_start_policy.py:106) and the `result.changes[0] == {...}` expectation (tests/coord_watch/test_changes.py:119).
- Open dependency: issue 1614 is not merged (checked 2026-12-22T18:09Z); only Task 2's live check needs it.
- One file outside the source's allowed list is needed and is now behind the plan approval: tests/cli/test_install_hooks.py (Task 8, one line).
- 12 tasks, 6 phases; 0 tasks name a symbol that does not resolve.
