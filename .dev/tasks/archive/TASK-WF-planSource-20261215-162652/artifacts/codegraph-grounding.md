# Codegraph grounding (workflow run for issue 1399)

## Run state

- index_state: fresh
- checked_at: 2026-12-15T16:30:00Z (tool `codegraph_status`: 5852 files, 81752 nodes, "Changes since index: 0 added, 0 modified, 0 removed")
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1399
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1399
- access mode: MCP tools (`codegraph_status`, `codegraph_node`, `codegraph_callers`, `codegraph_files`, `codegraph_search`)
- graph tokens: none (no fallback was needed; Grep, Glob and Read were used beside codegraph to read ranges before citing)

## Resolved symbols

- `src/superclaude/cli/asks/net.py`: `create_args` (:31, `"--fresh-session"` at :44), `list_automations` (:57), `find_net` (:73), `install_net` (:77), `net_status` (:102), constants `NET_NAME`, `TRIGGER`, `PRECHECK`.
- `src/superclaude/cli/asks/commands.py`: `asks_group` (:72), `install_net_command` (:142, option `--workspace`, `--dry-run`), `net_status_command` (:149), `control_runner` (:24).
- `src/superclaude/cli/asks/policy.py`: `ASK_CONTROL` built from `net.create_args("<workspace>")` (:29).
- `src/superclaude/cli/main.py`: deferred registration blocks, `asks_group` registered at :593-595; `estimate_group` last at :610-612.
- `src/superclaude/cli/engine/state.py`: `locked(path, lock_name, timeout)` (:33, flock on `path.parent / lock_name`, `LockTimeout`), `write_atomic(path, data)` (:65), `private_umask` (:109).
- `src/superclaude/cli/sweep/probes.py`: `bind_run(budget) -> str` (:482, Run id from `orchestration run-current`, else `BindingError`).
- `src/superclaude/cli/asks/relay.py`: `discover_project_run` (:244), `origin_repo_name` (:200), `read_runner` (:36).
- `src/superclaude/cli/sweep/ledger.py`: `_fetch_workers` (:275, `orchestration worker-list --run <id> --json`, worker rows carry `resource.worktreeId`, see `_live_ids` :75).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:697-723`: an `orca terminal list --worktree path:<p> --json` reply is `{"ok": true, "result": {"terminals": [...]}}` and each row has `handle` and `agentIdentity` (partial confirmation of the handle field name; `tests/sweep/fixtures/captured-worker-show-running.json:171-177` shows `title`, `connected`, `agentIdentity` on a terminal object).
- `src/superclaude/core/WORKER-CONTRACT.md`: `### Run rule` (:97, bullets :101-107), ask net bullets (:154-159), `### Issue pipeline duties` (:438), closure clause (:463), run rule (:464).
- `tests/skills/test_worker_contract.py`: `CONTRACT_PATH` (:19), `RULE_PHRASES` (:25), `_check_rule` (:1358), safety-net test (:2010).
- `tests/cli/test_cli_registration.py`: `EXPECTED_TOP_LEVEL_COMMANDS` (:34, 20 names, asserted equal).

## Dependents

- `install_net` callers (codegraph, 6): `install_net_command` (`src/superclaude/cli/asks/commands.py:142`), `test_install_creates_the_job_once_and_is_a_no_op_when_it_exists` (`tests/asks/test_asks.py:560`), `test_a_deleted_job_is_defined_again_for_the_next_run` (:577), `test_dry_run_creates_nothing_and_a_failed_list_never_creates` (:587), `test_a_disabled_job_is_reported_not_switched_on` (:594), `test_the_net_calls_fit_the_control_policy` (`tests/engine/test_callsite_inventory.py:336`).
- `net.py` is used by 10 files (codegraph file view): `asks/commands.py`, `asks/policy.py`, `tests/asks/test_asks.py`, `tests/asks/test_module_check.py`, `tests/asks/test_sentinel_pins.py`, `tests/engine/test_allowlist_asks.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, plus two more not shown.
- `--fresh-session` appears only at `src/superclaude/cli/asks/net.py:44` and `tests/asks/test_asks.py:573` (Grep over the repo outside `.dev/`).
- `tests/engine/test_callsite_inventory.py` scans `src/superclaude/cli/asks/*.py`, `sweep/ledger.py`, `engine/orca.py` and `coord_watch/*.py`; its `CALLS` table (:62-73) pins each `runner` call site in `net.py` by function and count, so a new runner call in `net.py` needs a table row.
- Contract text dependents: `tests/skills/test_worker_contract.py` parametrizes over every `RULE_PHRASES` entry (:1514, :1812), so new rule phrases are checked by those tests too.

## Pre-check

Run after the plan passed the gate (read-only; the plan was not changed by it).

- Files named by tasks that exist: 17 of 17 existing files (net.py, asks/commands.py, asks/policy.py, asks/relay.py, sweep/probes.py, sweep/ledger.py, engine/state.py, main.py, WORKER-CONTRACT.md, the sc-issue-protocol `orca_worktree.py`, the `ccsession` script of the `ccsession-tag` skill, `tests/asks/test_asks.py`, `tests/asks/test_sentinel_pins.py`, `tests/engine/test_allowlist_asks.py`, `tests/engine/test_callsite_inventory.py`, `tests/cli/test_cli_registration.py`, `tests/skills/test_worker_contract.py`, `tests/paid/harness.py`, `docs/developer-guide/`). New paths the plan creates and that are absent today, as intended: `src/superclaude/cli/coord_standing/` (all files), `docs/developer-guide/coordinator-standing-interface.md`, and the new `tests/cli/test_coordinator_standing_*.py` files.
- Symbols that resolve: `create_args`, `install_net`, `install_net_command`, `ASK_CONTROL`, `checked_runner`, `locked`, `write_atomic`, `private_umask`, `bind_run`, `discover_project_run`, `EXPECTED_TOP_LEVEL_COMMANDS`, `RULE_PHRASES`, `CALLS` (callsite table).
- Dependents named in tasks: `install_net` callers (4 tests plus `install_net_command` plus the callsite test), the `ASK_CONTROL` policy and `CALLS` table (Task 12), the roster test (Task 9), `RULE_PHRASES` parametrized tests (Task 13).
- Dependents of touched symbols that no task names: `tests/asks/test_module_check.py` and `tests/engine/test_allowlist_isolation.py` import `net.py`; Task 11 runs all of `tests/asks/` and `tests/engine/`, which covers both. `docs/developer-guide/lifecycle-matrix.md:24` uses "fresh session" in another sense (launch path), unrelated to the flag.
- Open lookups left to the implementer, as the plan says: the real field names of the Orca terminal-list reply (handle and name), and which Orca verb edits or removes an automation (`orca automations --help` could not be read in this session; the paid harness uses `automations remove`, five `automations` mentions in `tests/paid/harness.py`).
