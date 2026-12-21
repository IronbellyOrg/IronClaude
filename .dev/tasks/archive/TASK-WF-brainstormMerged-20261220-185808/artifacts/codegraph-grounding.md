# Codegraph grounding: TASK-WF-brainstormMerged-20261220-185808

## Run state

- index_state: fresh
- checked_at: 2026-12-20T18:58:12Z
- worktree_root: the issue-1561 worktree of this repository (the `projectPath` passed on every call)
- access: mcp (codegraph_status, codegraph_node, codegraph_callers listed and used)
- tokens: none
- status answer: 5432 files indexed, "Changes since index: 0 added, 0 modified, 0 removed"

## Resolved symbols

Every row below was confirmed by Read of the file before a task names it.

- `tick_command` (cli.py:46), `engine_group` (cli.py:30), `_emit` (cli.py:34): the `--root` option is `required=True, type=click.Path(exists=True, file_okay=False)` at cli.py:39-44; `run_tick` is called at cli.py:57; a controller exception prints `[engine tick] <Type>` and exits 1 (cli.py:58-61).
- `run_tick` (worker.py:529): per-root lock via `tick_lock(root_key(resolved))` before `plan_tick`; `term_after_s` and `kill_grace_s` default to `TERM_AFTER_S = 240.0` and `KILL_GRACE_S = 5.0` (worker.py:54-59); returns `TickResult(status, modules, worker_exit)` (worker.py:77); `TickBusy` becomes `skipped_overlap`.
- `UntrustedCwd` (worker.py:513), `worker_cwd` (worker.py:517): a root that holds `/` is refused.
- `orca_runner` (orca.py:30): fixed argv, no shell, `ORCA_TIMEOUT_SECONDS = 30`; raises `FileNotFoundError` when no Orca binary is found; returns `(returncode, stdout)`.
- `registry.TICK_BUDGET_S = 240.0`, `TICK_OVERHEAD_S = 30.0` (registry.py:19-20); `modules()` imports specs inside the function (registry.py:23).
- `root_key`, `state_base`, `engine_dir`, `module_state_path`, `read_module_state` (state.py:124-201); `ModuleState.last_complete_scan_at` (state.py:101); `tick_lock` creates `engine/<key>/tick.lock` on entry (schedule.py:30-53); `is_due` returns `absent` for a missing record (schedule.py:68-69).
- `SweepModule.output` (sweep/module.py:285-348): reasons `REASON_COVERAGE` and `REASON_LATEST` (module.py:42-43), `SPEC.timeout_s = 100.0` (module.py:387); `asks` module `timeout_s = 45.0`, `coord_watch` module `timeout_s = 60.0`.
- `ProjectScope.known` (sweep/scope.py:31), `SweepContext.scope` (sweep/models.py:154), `project_scope` (scope.py:73).
- `_run_module` mapping (worker.py:133-167): `ok` with a reason gives `degraded`; the reason must be a bounded token.

## Dependents

- `run_tick`: called by `tick_command` (cli.py:46) and by tests in tests/engine/test_worker.py and tests/engine/test_quiet_tick.py; the plan does not change its signature.
- `tick_command`: its options are read by tests/engine/test_runbook.py (`command_options`), which also parses the cron blocks of docs/developer-guide/sweep-engine-runbook.md; tests/engine/test_cli.py drives it through `CliRunner` with the `where` and `fake` fixtures.
- `SweepModule.output`: the worker mapping above; `coord_watch` reads `payload["sweep"]`; tests/sweep/test_module_stages.py (`run_module`, uses the `sweep_root` fixture whose root holds an empty `.git` folder, so its scope is known) and tests/sweep/test_quiet_publication.py.
- Every file under src/superclaude/cli/engine/: tests/engine/test_import_boundaries.py globs `engine/*.py` and refuses a top-level import of `superclaude.cli.sweep`, `asks`, `observe` or `issue_watch`, so the two new engine files must not import them.
- tests/engine/test_callsite_inventory.py lists `engine/orca.py` (`orca_runner`, one site) and the asks, ledger and coord_watch callers; it does not scan a new `discover.py`, so the new Orca call is pinned by its own test.

## Pre-check

Checked after the gate passed (Grep, Glob and Read; codegraph rows above were confirmed by Read):

- Files the tasks edit or name exist: src/superclaude/cli/sweep/module.py, src/superclaude/cli/engine/cli.py, orca.py, registry.py, schedule.py, state.py, worker.py, tests/sweep/test_module_stages.py, tests/sweep/test_quiet_publication.py, tests/engine/test_cli.py, test_runbook.py, test_import_boundaries.py, test_callsite_inventory.py, test_callsite_static.py, test_worker.py, fake_modules.py, docs/developer-guide/sweep-engine-runbook.md.
- Files the tasks create do not exist yet: src/superclaude/cli/engine/discover.py, src/superclaude/cli/engine/workspace.py, tests/engine/test_discover.py, tests/engine/test_workspace.py.
- Symbols the tasks reuse resolve: `run_tick`, `TickResult`, `UntrustedCwd`, `orca_runner`, `root_key`, `module_state_path`, `read_module_state`, `write_atomic` (state.py:65), `private_umask`, `state_base`, `tick_lock`, `TICK_BUDGET_S`, `TICK_OVERHEAD_S`, `tick_command`.
- Dependents of the touched symbols that no task edits and that must keep passing: the `--root` tests of tests/engine/test_cli.py, tests/engine/test_runbook.py, the engine tests that call `run_tick`, and the known-scope sweep module tests (all named in the task criteria).
- Not confirmed from code: the shape of the Orca `repo list --json` reply (source text only); Task 3 treats any other shape as an Orca failure.
