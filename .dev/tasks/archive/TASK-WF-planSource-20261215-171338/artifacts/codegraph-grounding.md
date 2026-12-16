# Codegraph grounding (workflow run for issue 1399, second package)

This package replaces TASK-WF-planSource-20261215-162652 (built before the owner's restart-the-agents answer and blocked by three review findings); the source of this run adds the owner's answer and the findings F1 to F10.

## Run state

- index_state: fresh
- checked_at: 2026-12-15T17:13:50Z (tool `codegraph_status`: 5861 files, 81789 nodes, "Changes since index: 0 added, 0 modified, 0 removed")
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1399
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1399
- access mode: MCP tools (`codegraph_status`); the symbols of the first run are reused, and Grep, Glob and Read were used to read each range before a task cites it
- graph tokens: none (no fallback was needed)

## Resolved symbols

- `src/superclaude/cli/asks/net.py`: `create_args(workspace)` (:31; `"--fresh-session"` at :44, `"--enabled"` at :52), `list_automations` (:57), `find_net` (:73), `install_net` (:77, existing job returns `{"status": "exists", "enabled": ...}` at :88), `net_status` (:102).
- `src/superclaude/cli/asks/commands.py`: `asks_group` (:72), `install_net_command` (:142), `net_status_command` (:149), `control_runner` (:24).
- `src/superclaude/cli/asks/policy.py`: `ASK_CONTROL` built from `net.create_args("<workspace>")` (:29), `checked_runner` (:57).
- `src/superclaude/cli/main.py`: `asks_group` registered at :593-595.
- `src/superclaude/cli/engine/state.py`: `locked` (:33), `write_atomic` (:65), `private_umask` (:109).
- `src/superclaude/cli/sweep/probes.py`: `bind_run` (:482). `src/superclaude/cli/asks/relay.py`: `discover_project_run` (:244). `src/superclaude/cli/sweep/ledger.py`: worker rows carry `resource.worktreeId` (:75).
- `src/superclaude/cli/install_commands.py`: `list_available_commands` (:163).
- `src/superclaude/commands/explain.md`: frontmatter keys `name`, `description`, `category`, `complexity`, `mcp-servers` (lines 2-6).
- `src/superclaude/core/WORKER-CONTRACT.md`: `### Run rule` (:97, bullets :101-107), brief duties (:111-120), ask net bullets (:154-159), worker-start with an existing worktree (:447), count step H4 (:453), step H10 (:459), closure clause (:463).
- `tests/skills/test_worker_contract.py`: `RULE_PHRASES` (:25). `tests/cli/test_cli_registration.py`: `EXPECTED_TOP_LEVEL_COMMANDS` (:34).
- `tests/recommend/test_routing_refresh.py`: `_POST_REFRESH_ADDITIONS` (:37), assertion at :662. `tests/skills/test_release_testing_coverage.py`: `coverage_problems` (:174). `docs/testing/release/G11-code-quality-audit.md`: `covers:` line 3, "The five commands" line 13.

## Dependents

- Pins on the create argv (Grep over `tests/` and `src/`): `tests/asks/test_asks.py:573` (`--fresh-session` and `--enabled`), `tests/asks/test_sentinel_pins.py:155` (`--enabled`), `tests/engine/test_allowlist_asks.py:106-108` (one create template) and `:119-122`, `:123` (the removal argv is refused today). `--fresh-session` appears only at `net.py:44` and `tests/asks/test_asks.py:573`.
- `install_net` whole-dict assertions: `tests/asks/test_asks.py:562-565` (created, then `exists` with `enabled: True`) and `:596` (`exists`, `enabled: False`); `install_net` callers: `install_net_command`, four tests in `tests/asks/test_asks.py`, `tests/engine/test_callsite_inventory.py:342`.
- `tests/engine/test_callsite_inventory.py` `CALLS` table (:62) and `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` (:484); `tests/paid/harness.py` builds its argv from `create_args` and uses `automations remove`.
- `RULE_PHRASES` parametrized tests in `tests/skills/test_worker_contract.py` (:1514, :1812).
- A new shipped command is read by `list_available_commands()`: `tests/skills/test_release_testing_coverage.py`, `tests/recommend/test_routing_refresh.py`, `tests/commands/test_frontmatter_delimiters.py` and `tests/unit/test_cli_install.py`.

## Pre-check

Run after the plan passed the gate (read-only; the plan was not changed by it).

- Files named by tasks that exist: all 25 existing files named by the tasks exist (the `ccsession` script of the `ccsession-tag` skill and the `orca_worktree.py` file of the `sc-issue-protocol` skill were confirmed with Glob). New paths the plan creates and that are absent today, as intended: `src/superclaude/cli/coord_standing/` (all files), `src/superclaude/commands/handoff.md`, `tests/commands/test_handoff_command.py`, `docs/developer-guide/coordinator-standing-interface.md`, and the new `tests/cli/test_coordinator_standing_*.py` files.
- Symbols that resolve: `create_args`, `install_net`, `install_net_command`, `ASK_CONTROL`, `checked_runner`, `locked`, `write_atomic`, `private_umask`, `bind_run`, `discover_project_run`, `list_available_commands`, `EXPECTED_TOP_LEVEL_COMMANDS`, `RULE_PHRASES`, `_POST_REFRESH_ADDITIONS`, `coverage_problems`, the `CALLS` table.
- Dependents named in tasks: the create-argv pins (Task 11), the `install_net` assertions, the policy and inventory pins (Task 12), the roster test (Task 9), the two tests a new command breaks (Task 14), the `RULE_PHRASES` tests (Task 15).
- Dependents that no task names: `tests/asks/test_module_check.py` and `tests/engine/test_allowlist_isolation.py` import `net.py`; Task 11 runs all of `tests/asks/` and `tests/engine/`, which covers both.
- Open lookups left to the implementer, as the plan says: the real field names of the Orca terminal-list reply (handle and name), which Orca verb removes an automation and which option creates one disabled, and whether a real `automations list` reply carries `reuseSession`.
