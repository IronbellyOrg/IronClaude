# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status at 2026-12-14T22:21Z: 5789 files, 0 added, 0 modified, 0 removed; latest file indexed 22:18Z)
- access: mcp
- checked_at: 2026-12-14T22:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
- graph tokens: none

## Resolved symbols

Each was read in this run before a task named it.

| Symbol | File | What the plan changes or reuses |
|---|---|---|
| `decide`, `_stale_flag`, `STALE_TASK_DAYS`, `_as_dt`, `source_line`, `build_ledger`, `add_run`, `merge_hook_entries`, `compute_counts` | src/superclaude/cli/sweep/ledger.py | `decide` writes `last_active_at`; a new `entry_recent` predicate; `source_line` gains the left-out count |
| `ledger_entry_in_scope`, `path_of_ident` | src/superclaude/cli/sweep/scope.py | unchanged; the new age check sits beside it in `_build_context` |
| `_build_context` | src/superclaude/cli/sweep/commands.py:541 | applies the age check to ledger entries and counts the Runs it leaves out |
| `fingerprint`, `field_values`, `QUIET_FINGERPRINT_FIELDS`, `WATCH_CONSUMED_FIELDS` | src/superclaude/cli/sweep/contract.py | `fingerprint` normalizes a copy first; the two field tuples stay |
| `NOTE_FUTURE` | src/superclaude/cli/sweep/classify.py:87 | dropped from the quiet fingerprint only |
| `discover_project_run`, `origin_repo_name`, `_names_project`, `Discovery`, `OBJECTIVE_PREFIX`, `read_runner` | src/superclaude/cli/asks/relay.py | the pure parts are extracted so the watcher reuses them |
| `observe`, `Observation`, `Unusable`, `UNREAD_NOTES`, `RUN_MISMATCH` | src/superclaude/cli/coord_watch/observation.py | the exactly-one-Run rule leaves `observe` |
| `CoordWatchModule` (`ingest`, `process`, `output`), `SPEC` | src/superclaude/cli/coord_watch/module.py | `process` looks up the coordinator Run |
| `WATCH_SEND`, `WATCH_FROM`, `send_runner` | src/superclaude/cli/coord_watch/policy.py | two read policies and a read runner are added |
| `send_wake` | src/superclaude/cli/coord_watch/send.py | unchanged |
| `Policy`, `check`, `ArgvRejected` | src/superclaude/cli/engine/allowlist.py | reused |
| `Allowlist`, `ModuleSpec`, `ModuleContext`, `call_timeout` | src/superclaude/cli/engine/contract.py | reused (`Allowlist` already has a `git` field) |
| `orca_runner`, `ORCA_TIMEOUT_SECONDS` | src/superclaude/cli/engine/orca.py | reused by the new read runner |
| `checked_runner`, `ASK_READ_ORCA`, `ASK_READ_GIT` | src/superclaude/cli/asks/policy.py | the model for the watcher's read policies |

## Dependents

Read at the call site (codegraph callers, then confirmed by Read or Grep).

- `ledger.decide`: called by `build_ledger` (ledger.py) and by `decide_one` in tests/run_ledger/test_rules.py:35.
- `ledger.source_line`: one caller, `_build_context` (commands.py).
- `contract.fingerprint`: called by `SweepModule.output` (sweep/module.py:285) and by tests/sweep/test_quiet_publication.py (two tests).
- `observation.observe`: called by `CoordWatchModule.ingest` (coord_watch/module.py:84) and by 16 tests in tests/coord_watch/test_observation.py.
- `relay.discover_project_run`: called by `asks/commands.py:_resolve_run`; pinned by tests/asks/test_run_discovery.py, tests/engine/test_allowlist_asks.py:34, tests/engine/test_callsite_inventory.py:197 (inventory row `("asks/relay.py", "discover_project_run", "read_runner", 1)`).
- `relay.origin_repo_name`: inventory row `("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git"`; the static test finds its `git` literal (tests/engine/test_callsite_static.py `test_the_git_call_is_seen_here_and_is_the_only_one`).
- coord_watch policy pins: tests/engine/test_registry_modules.py:32-33 (`allowlist.orca == WATCH_SEND.templates`, `git == ()`), tests/engine/test_zero_invocation.py (`WATCH_OK`, the `watch` runner row), tests/engine/test_callsite_inventory.py (`POLICIES`, `CALLS`, `built("coord_watch/policy.py")`), tests/engine/test_callsite_static.py (`WATCHER`, `found == 1`).
- Tests that run the real `coord_watch` module and so see a new lookup: tests/coord_watch/test_module.py (the `world` fixture records every `orca.orca_runner` call), tests/engine/test_quiet_tick.py (fake Orca by mode file; a `git` shim that logs and asserts no shim ran, lines 152 and 319), tests/engine/test_cli.py (coord_watch with a stub sweep), tests/engine/fake_modules.py (stub scan).
- Ledger readers: `_build_context` only (via `ledger.read_ledger`); `last_scan` and `record_scan` read the same file for `last_scan_at` and are unaffected by a new entry field.

## Pre-check

Run at 2026-12-14T22:30Z with Grep and shell reads (no second readiness check).

- Files the 11 tasks name that already exist: 35 of 35 found. The one file that does not exist yet is `src/superclaude/cli/coord_watch/target.py`, which Task 6 creates (so are `tests/coord_watch/test_target.py` and `tests/engine/test_allowlist_watch.py`).
- Symbols the tasks name, each found once: `decide`, `_stale_flag`, `STALE_TASK_DAYS`, `_as_dt`, `source_line`, `add_run`, `merge_hook_entries` (ledger.py); `_build_context` (commands.py); `fingerprint` (contract.py); `NOTE_FUTURE` (classify.py); `discover_project_run`, `origin_repo_name`, `_names_project`, `OBJECTIVE_PREFIX`, `Discovery` (relay.py); `observe`, `UNREAD_NOTES`, `RUN_MISMATCH`, `Observation`, `Unusable` (observation.py); `process`, `ingest`, `SPEC` (module.py); `WATCH_SEND`, `send_runner`, `WATCH_FROM` (policy.py); `call_timeout` (engine/contract.py).
- Dependents the plan does not name as a task, with the reason none needs an edit:
  - `src/superclaude/cli/asks/commands.py` (`_resolve_run` calls `discover_project_run`): behaviour is unchanged by Task 4, and its tests are in `tests/asks` and `tests/engine/test_zero_invocation.py` (the check that a refusal on the project Run lookup leaves `asks relay --check` at exit 0), both run by Task 4's acceptance command.
  - `src/superclaude/cli/coord_watch/pending.py`, `changes.py` and their tests: they read `Observation.run` and `Row`; Task 7 keeps both shapes (`observe` passes an empty `run`, `process` replaces it), so they need no edit.
  - The other matches of `source_line(` and `observe(` in the Grep (the sc-issue-protocol script, eval, issue_watch, observe renderer tests) are unrelated functions of the same name; the codegraph callers list for the sweep symbols is the one used above.
