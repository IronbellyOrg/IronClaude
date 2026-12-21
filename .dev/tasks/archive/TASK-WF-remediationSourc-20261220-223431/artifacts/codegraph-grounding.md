# Codegraph grounding

## Run state

- index_state: stale (829 files added since the index was built; an interrupted-resolution warning)
- checked_at: 2026-12-20T22:17:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238
- access: mcp (status tool only used; lookups ran on the Grep and Read floor, with two read-only codegraph callers/impact calls kept as leads)
- tokens: graph:stale

## Resolved symbols

- own_project_keys: src/superclaude/cli/asks/relay.py:174-199 (read)
- own_project_asks: src/superclaude/cli/asks/relay.py:202-217 (read)
- _in_project: src/superclaude/cli/asks/relay.py:220-224 (read)
- expired_asks: src/superclaude/cli/asks/relay.py:227-236 (read)
- _scan: src/superclaude/cli/asks/relay.py:450-472 (read)
- project_scope, ProjectScope.folders and ProjectScope.contains: src/superclaude/cli/sweep/scope.py:73-110, 35-43, 45-56 (read)
- store.observe: src/superclaude/cli/asks/store.py:145-271 (read)

## Dependents

- own_project_keys is called by own_project_asks (relay.py:210), expired_asks (relay.py:229) and _scan (relay.py:469, as scanned_keys). All three are named by Task 1.
- own_project_asks is called by _scan (relay.py:464) and record_scan (decision_ingest.py:335). Both are named by Task 1.
- Tests that call the helpers: tests/asks/test_asks.py lines 71 (rewritten by Task 2), 104, 845 and 1096; they are root-only or have a real `.git`, so only line 71 changes outcome (quality-engineer card of the troubleshoot run).
- tests/lifecycle/test_launch_paths.py:363 builds a real `.git` pointer layout (tests/lifecycle/conftest.py:202-209) and is expected to keep passing.

## Pre-check

- Files named by the plan exist: relay.py, decision_ingest.py, scope.py, test_asks.py, test_scope.py, test_relay_contract.py, test_launch_paths.py, test_import_boundaries.py.
- Symbols named by the plan resolve: `project_scope` is imported at relay.py:32; `test_only_the_destination_projects_asks_are_kept` is at test_asks.py:71 and `test_a_main_checkout_root_keeps_the_asks_of_its_worktrees` at :104; `NOW` and `RUN` are module constants of test_asks.py (lines 31-32).
- Dependents of the touched symbols that no task names: none found. `send` (relay.py:496) and `check` (relay.py:475) reach the helper only through `_scan` and `expired_asks` (hop 2).
- graph:stale: rows are leads; every call site cited above was read.
