# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-14T02:53:36Z)
- checked_at: 2026-12-14T02:57Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
- access mode: MCP tools (codegraph_status, codegraph_callers, codegraph_impact)
- graph tokens: none

## Resolved symbols

Each was Read in full before a task names it.

- `ModuleSpec`, `ModuleContext`, `ModuleOutput`, `Module`, `remaining_s`, `call_timeout`: src/superclaude/cli/engine/contract.py
- `MODULES`, `modules`, `validate`, `TICK_BUDGET_S`, `TICK_OVERHEAD_S`: src/superclaude/cli/engine/registry.py
- `is_due`, `tick_lock`, `TickBusy`: src/superclaude/cli/engine/schedule.py
- `run_tick`, `plan_tick`, `run_attempt`, `run_stages`, `main`, `worker_argv`: src/superclaude/cli/engine/worker.py
- `tick_command`, `status_command`, `_health`, `_status`: src/superclaude/cli/engine/cli.py
- `Policy`, `check`, `ArgvRejected`: src/superclaude/cli/engine/allowlist.py
- `SweepModule`, `output_step`, `publish_report`, `SPEC`, `MODULE`: src/superclaude/cli/sweep/module.py
- `AsksModule`, `run_check`, `SPEC`: src/superclaude/cli/asks/module.py
- `ASK_SEND`, `checked_runner`: src/superclaude/cli/asks/policy.py
- `orca_send`, `send_runner`, `run_sweep`: src/superclaude/cli/asks/relay.py
- `report_path` readers: src/superclaude/cli/asks/relay.py (line 102), src/superclaude/cli/observe/sweepfile.py (line 301), src/superclaude/cli/sweep/probes.py (line 862), src/superclaude/cli/sweep/module.py (line 210), `CONSUMED_FIELDS` in src/superclaude/cli/sweep/contract.py
- Contract text: src/superclaude/core/WORKER-CONTRACT.md (`### Run rule` line 97, `### Liveness supervision` line 124, `### WC-16. Coordinator loop` line 371); docs/designs/orchestrator-mode.md (`### WC-16. Coordinator loop` line 684)

## Dependents

- `ModuleContext` (codegraph_impact, depth 1, 10 symbols): engine/contract.py; asks/module.py (`run_check`); engine/worker.py (`run_attempt`); sweep/module.py; tests/engine/fake_modules.py; tests/sweep/test_module_stages.py (`module_context`, `module_context_without_runs`).
- `ModuleOutput` (9 symbols): engine/contract.py; asks/module.py (`output`); engine/worker.py; sweep/module.py (`output`); tests/engine/fake_modules.py (`output`); tests/engine/test_worker.py (`output`).
- `run_attempt` callers (4): `main` in engine/worker.py; tests/engine/test_worker.py (`attempt`, `test_the_failure_count_follows_the_n1_rule`); tests/engine/test_cli.py (`test_a_module_that_always_degrades_gets_at_most_two_attempts_per_cycle`).
- `registry.modules` callers (6): `tick_command` and `_status` in engine/cli.py; `run_tick` in engine/worker.py; tests/engine/test_registry_modules.py (three tests that pin two specs, the registry order and the budget).
- Tests that name `MODULES`, `plan_tick` or `is_due`: tests/engine/test_callsite_inventory.py, test_cli.py, test_registry_modules.py, test_registry.py, test_schedule.py, test_worker.py.
- Host facts (read-only, observed 2026-12-14): the crontab holds only managed lines ("managed: rewritten on every boot"), no engine line; `/usr/local/bin/superclaude` (uv tool at /opt/uv/tools/superclaude) answers "No such command 'engine'"; `$XDG_STATE_HOME/superclaude/engine` does not exist.

## Pre-check

Run after the plan was gated (codegraph fresh; Grep and Read for the rest). Advisory: the plan was not edited.

- 14 tasks, 5 phases. Every file named by a task exists (34 paths checked, 0 missing), except the files the plan creates (docs/developer-guide/sweep-engine-runbook.md, tests/engine/test_runbook.py, tests/engine/test_quiet_tick.py, src/superclaude/cli/coord_watch/, tests/coord_watch/, tests/sweep/test_watch_contract.py, tests/sweep/test_quiet_publication.py), which do not exist yet (checked: no `coord_watch` folder or test folder).
- Symbols resolved: `to_json`, `_ask_coverage` (sweep/report.py); `SweepModule` (sweep/module.py); `_publish`, `_publish_latest`, `_trim_history`, `HISTORY_RETENTION_SECONDS` (sweep/commands.py); the `NOTE_*` constants (sweep/classify.py); `SHOW_CAP_REASON` (sweep/models.py, imported by classify.py); `write_atomic`, `root_key` (engine/state.py); `CONSUMED_FIELDS` (sweep/contract.py).
- Correction for the executor of Task 5: `probes.py` line 862 reads `report_path` from a worker's dispatch contract (`ContractRecord`), not from the sweep report, so it is not a reader of the sweep `report_path`. Task 5 tells the executor to read it and record what it parses; this note gives the answer in advance. The real readers are asks/relay.py line 102 and observe/sweepfile.py line 301.
- Dependents of touched symbols that no task names: none found beyond those listed under Dependents. `tests/sweep/test_cli_contract.py` and `tests/sweep/test_readonly.py` pin `sweep run` publication (swap, history trim); Task 5 leaves `sweep run` unchanged, so they should pass untouched, and Task 5's last criterion runs `tests/sweep`.
- The chain map has 17 lines that mention 757 (118 to 121, 140, 141, 144 to 146, 171, 185, 189, 339, 348, 356, 370, 385), the same set Task 14 lists. No test under tests/ reads the chain map.
- The test pin at tests/skills/test_worker_contract.py line 314 (the S14 exception sentence) exists, as Task 12 says.
