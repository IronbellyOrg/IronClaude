# Codegraph grounding

## Run state

- index_state: stale (codegraph_status: "71960 references from an interrupted index run")
- checked_at: 2026-12-22T17:29:12Z (the readiness check of the sc:impact-protocol call of this troubleshoot run; not repeated here)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1614
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1614
- access: mcp; token: graph:stale
- Codegraph lookups were used only as leads; every row below was confirmed by Grep and Read (the permanent floor).

## Resolved symbols

- `_list_row_path` — src/superclaude/cli/sweep/probes.py:653 (Read)
- `_orca_reads` — src/superclaude/cli/sweep/probes.py:1615 (Read); the ledger drop branch is lines 1698-1701, `pathless_total += len(pathless)` is line 1706, the count row is lines 1771-1779
- `path_of_ident` — src/superclaude/cli/sweep/scope.py:113 (Read; read-only dependency)
- `collect_step` — src/superclaude/cli/sweep/module.py:56 (Read; replaces `ctx.runs` with `collected.trusted_runs` at line 64)
- Test helpers: `_ctx`, `_collect`, `_worker_id`, `_rows`, `_show_result` in tests/sweep/test_probes_allowlist.py:299-355; `_worker_list`, `_canned`, `_bind`, `_run`, `_payload`, `_source` in tests/sweep/test_cli_contract.py; `_put_ledger`, `_entry` in tests/sweep/test_project_scope.py:382-403 (that file is not in the change list; its two helpers are the pattern to copy)

## Dependents

- `_list_row_path`: called only by `_orca_reads` (probes.py:1693, 1695, 1723, 1734; call-site-verified)
- `_orca_reads`: called by `collect` (probes.py:2060; call-site-verified); `collect_step` (module.py:56) and the tests `_collect` (tests/sweep/test_readonly.py:151, tests/sweep/test_probes_allowlist.py:316) and `test_worker_shows_run_in_parallel_and_the_budget_counts_stay_exact` (tests/sweep/test_probes_allowlist.py:1398) reach it transitively (def-line rows)
- Existing tests that must stay green: tests/sweep/test_project_scope.py (foreign Runs, pathless worker, empty listing, ledger fallback)
- Sibling readers of the same field outside this plan (not changed): src/superclaude/cli/sweep/ledger.py:76-80, src/superclaude/cli/coord_standing/owned.py:176-184, src/superclaude/cli/observe/parse.py:68-78

## Pre-check

Checked 2026-12-22 by Grep, Glob and Read (no new readiness check; graph:stale as above):

- Files named by the tasks that exist: src/superclaude/cli/sweep/probes.py, tests/sweep/test_probes_allowlist.py, tests/sweep/test_cli_contract.py, tests/sweep/fixtures/SOURCES.md, tests/sweep/fixtures/captured-worker-list.json. Created by Task 1: tests/sweep/fixtures/captured-worker-list-concise.json (absent now, as expected).
- Symbols that resolve: `_list_row_path` (probes.py:653), `_orca_reads` (probes.py:1615), `path_of_ident` (scope.py:113), and the test helpers `_worker_id` (299), `_ctx` (304), `_collect` (316), `_rows` (328) in tests/sweep/test_probes_allowlist.py and `_canned` (153), `_bind` (172), `_run` (184), `_payload` (191), `_source` (226) in tests/sweep/test_cli_contract.py.
- Fixtures folder holds 20 `captured-*.json` files, which matches the count that SOURCES.md states (Task 1 raises it to 21).
- Dependents of the touched symbols that no task names: tests/sweep/test_readonly.py (`_collect`, line 151, reaches `_orca_reads` through `collect`) and tests/sweep/test_probes_allowlist.py::test_worker_shows_run_in_parallel_and_the_budget_counts_stay_exact; both are existing tests that the full `uv run pytest tests/sweep -q` run in Task 4 covers. No task changes them.
- `_put_ledger` and `_entry` live in tests/sweep/test_project_scope.py (not in the change list); Task 2 tells the executor to copy the few lines it needs into tests/sweep/test_cli_contract.py rather than import them.
