# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-23T02:28:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
- index status read with `codegraph_status`: 5897 files, 0 added, 0 modified, 0 removed since the index.

## Resolved symbols

- `_show_call` (function) src/superclaude/cli/sweep/probes.py:1940, called only by `_read_shows` (probes.py:1975).
- `ALLOWED_ORCA` src/superclaude/cli/sweep/probes.py:68 (12 templates; the show template at line 85).
- `parse_worker_show` src/superclaude/cli/sweep/probes.py:678, called by `_run_rows` (probes.py:1874) and by tests (tests/sweep/test_probes_allowlist.py, tests/observe/test_sweep_join.py:67).
- `_all_worker_pages` src/superclaude/cli/sweep/probes.py:1586 (reads `page.hasMore`, `page.nextCursor`, `page.total`, `page.limit`).
- `_fetch_workers` src/superclaude/cli/sweep/ledger.py:275 (reads `page.hasMore`, `page.nextCursor`).
- `_live_ids` src/superclaude/cli/sweep/ledger.py:75, called only by `decide` (ledger.py:133).

## Dependents

- The show argv: `tests/sweep/test_probes_allowlist.py` (EXPECTED_TEMPLATES line 72, `ws` helper line 160, fake matches at 437 and 1410), `tests/sweep/test_cli_contract.py:71`, `tests/sweep/test_readonly.py:41`, `tests/lifecycle/fake_orca.py:43` (TEMPLATES; `tests/lifecycle/test_fake_orca.py:54` requires it to cover `probes.ALLOWED_ORCA`), `tests/lifecycle/conftest.py:553` (reply key). `tests/engine/test_allowlist_sweep.py:27` and `tests/engine/test_allowlist_inbox.py:94` pin `len(probes.ALLOWED_ORCA) == 12` (a replaced template keeps it at 12).
- `cli/coord_watch` makes no Orca call (reads source names only); `tests/coord_watch/test_observation.py` and `tests/engine/test_quiet_tick.py` use only the source names.
- The paid harness `tests/paid/harness.py:770` builds its own show argv (not a reader of the sweep allowlist).
- Paging fixtures: `tests/run_ledger/test_build.py:76` (paged worker-list helper), `tests/sweep/test_ledger_input.py:228`, `tests/sweep/test_probes_allowlist.py:363` and `:1589`.
- The ledger live-worktree rule: `tests/run_ledger/test_rules.py:50` and `:195`.

## Pre-check

Checked after the plan was written (Grep and Read; no new readiness check):

- Every file and line the five tasks name exists: probes.py lines 85, 1586 and 1946; ledger.py lines 75 and 275 (`decide` starts at line 133); the test lines listed under Dependents; `src/superclaude/cli/sweep/module.py:375` (`MODULE = SweepModule()`).
- Dependents of the touched symbols that no task names, all checked and needing no edit: `tests/observe/test_sweep_join.py:67` (calls `parse_worker_show` with the nested shape), `tests/engine/test_allowlist_isolation.py:98` (instantiates each template, so the literal `--full` needs nothing), `tests/asks/test_run_discovery.py:459` (filters out the run-current template only), `tests/hooks/test_launch_level_guard.py:3355` (a guard text sample).
- `cli/observe/adapter.py` pages `worker-list` on its own and reads only nested row keys: outside this plan, named in the source as a separate follow-up.
- 5 tasks, 3 phases (quick cap 2 to 4); no checkbox, numbered line, template comment, `LC-` id, absolute path or `.dev/tasks/to-do/` prefix in the plan.
