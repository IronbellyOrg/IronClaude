# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-25T04:23:13Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1641
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1641
- access: mcp
- tokens: graph:unresolved (the status answer reports 16747 pending references from an interrupted index run, so caller edges may be missing; every caller below was found with Grep on a word-boundary pattern and confirmed by Read)

## Resolved symbols

- `mark_created` : src/superclaude/cli/asks/decision_store.py:300-321 (Read)
- `created_marker` : src/superclaude/cli/asks/decision_store.py:285-297 (Read)
- `was_created` : src/superclaude/cli/asks/decision_store.py:324-326 (Read)
- `_fsync_dir` : src/superclaude/cli/asks/decision_store.py:241-246 (Read)
- `_append_locked` : src/superclaude/cli/asks/decision_store.py:329-372 (Read)
- `write_atomic` : src/superclaude/cli/engine/state.py:65-79 (Read; makes the parent folders, syncs the file, renames, syncs no folder)
- marker tests : tests/asks/test_decision_store.py:1319-1435 (Read)
- state-home fixture : tests/asks/conftest.py:19-26 (Read)

## Dependents

Call sites of `mark_created` (Grep `\bmark_created\b` over src and tests, each Read):

- src/superclaude/cli/asks/decision_store.py:346, inside `_append_locked`, under `contextlib.suppress(OSError)`, only for the Coordinator ledger file. Reached by `append`, `_put` and the batch writer `_append_batch` of src/superclaude/cli/asks/decision_ingest.py.
- src/superclaude/cli/asks/decision_commands.py:1309, inside `_create_ledger`, under the ledger lock; an `OSError` becomes the stop `io_error`. It is not reached when `_ledger_state` answers `exists` (ledger and marker both present, lines 1266-1267).
- tests/asks/test_decision_store.py (lines 1329, 1337, 1342, 1360, 1362, 1375, 1379, 1386, 1509, 1585) and tests/asks/test_decision_view.py:1047.

Readers of the marker: `was_created` at src/superclaude/cli/asks/decision_commands.py:249 and 1265. Nothing lists the marker folder `decisions-created` (Grep over src, tests and docs: only the path builder and three test lines that check the folder is absent or remove it).

## Pre-check

Checked 2026-12-25 with Grep and Read (no new readiness check).

- Files named by tasks exist: src/superclaude/cli/asks/decision_store.py, tests/asks/test_decision_store.py, tests/asks/conftest.py, src/superclaude/cli/asks/decision_commands.py, src/superclaude/cli/engine/state.py.
- Symbols resolve: `mark_created`, `created_marker`, `was_created`, `_fsync_dir`, `_append_locked`, `write_atomic`, `private_umask`, `_create_ledger`, and the five existing tests Task 2 names (tests/asks/test_decision_store.py:1334, 1346, 1366, 1392, 1422).
- Listed dependents are real: the two source call sites (decision_store.py:346, decision_commands.py:1309) were Read.
- Dependents no task names: tests/asks/test_decision_view.py:1047 calls `ds.mark_created`; Task 2 covers it by running that test file. Count: 0 unnamed source dependents, 1 test dependent covered by a run.
