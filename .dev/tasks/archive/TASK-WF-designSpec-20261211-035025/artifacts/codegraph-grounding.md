# Codegraph grounding: TASK-WF-designSpec-20261211-035025

## Run state

- index_state: fresh
- checked_at: 2026-12-11T03:52:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1210
- projectPath passed on every call: the worktree_root above
- access: mcp (lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is not set)
- status answer: 5457 files indexed, "Changes since index: 0 added, 0 modified, 0 removed"
- Note: the design step of this same session ran its own readiness check at 2026-12-11T03:46:10Z; this is the single check of the workflow run.

## Resolved symbols

Resolved with `codegraph_search`, `codegraph_node` (`symbolsOnly`) and read before citing; line numbers are of the worktree HEAD cfb2db633.

- `src/superclaude/cli/sweep/ledger.py`: `iso_utc` :50, `ORCA_TIMEOUT_SECONDS` :176, `orca_binary_path` :193, `orca_runner` :208, `utc_now` :306, `LOCK_TIMEOUT_SECONDS` :391, `LockTimeout` :394, `locked` :437, `write_atomic` :469, `record_scan` :538, `last_scan` :527.
- `src/superclaude/cli/sweep/probes.py`: `check_orca_argv` :304, `bind_run` :474, `parse_time` :490.
- `src/superclaude/cli/sweep/report.py`: `ASK_SOURCE_PREFIXES` :84 (`("claude project ", "transcript ")`).
- `src/superclaude/cli/sweep/commands.py`: `run` :521 (block `collect` to `echo` at :581-612), `_publish_latest` :375, `LATEST_LOCK_WAIT_S` :53.
- `src/superclaude/cli/asks/relay.py`: `run_sweep` :42, `check` :326 (handler :341), `send` :345, `orca_send` :277, `discover_project_run` :193.
- `src/superclaude/cli/asks/commands.py`: `_resolve_run` :38, `relay_command` :82, `CHECK_BUDGET_S` :29, `MIN_SWEEP_S` :30, `install_net_command` :125, `net_status_command` :133.
- `src/superclaude/cli/asks/net.py`: `TRIGGER` :18, `PRECHECK` :19, `PRECHECK_TIMEOUT_S` :20, `STALE_AFTER_S` :26.
- `src/superclaude/cli/main.py`: `main.add_command(sweep_group, name="sweep")` :587, `main.add_command(asks_group, name="asks")` :595.
- No `engine` package and no `Engine` class exist in `src/superclaude/cli/` (graph search; an empty graph answer is not proof of absence, and `ls` shows no `tests/engine/`).

## Dependents

Caller rows are definition lines (leads), not call-site proofs; tasks name them as dependents, not as confirmed callers.

- `LockTimeout` (7 rows, none truncated): `asks/commands.py`, `asks/relay.py` (imports); `tests/run_ledger/test_cli.py:139` (`busy`), `tests/run_ledger/test_cli.py`, `tests/run_ledger/test_store.py:83`, `tests/run_ledger/test_store.py`; `locked` (:437, raises it).
- `locked` (10 rows): `add_run`, `record_scan`, `ledger_command` in `ledger.py`; `observe`, `begin_relay`, `finish_relay` in `asks/store.py`; `tests/run_ledger/test_store.py` (`_slow_rebuild`, `test_lock_timeout`).
- `write_atomic` (17 rows): `add_run`, `record_scan`, `ledger_command` in `ledger.py`; `observe`, `begin_relay`, `finish_relay` in `asks/store.py`; ten rows in `tests/run_ledger/test_store.py` and `test_cli.py`.
- `iso_utc` (13 rows): `add_run`, `record_scan`, `decide`, `merge_hook_entries`, `build_ledger` in `ledger.py`; `observe`, `begin_relay`, `finish_relay` in `asks/store.py`; tests in `tests/run_ledger/`.
- `utc_now` (1 row): `add_run` in `ledger.py` (also the default clock of `build_ledger`, read in the file outline).
- `parse_time` (21 rows): inside `probes.py` (`parse_worker_show` :566, `_tail_from_bytes` :911, `_kept_receipt` :2075, `_read_kept` :2113); inside `ledger.py` (`_as_dt`, `_recent_non_legacy`, `last_scan`, `merge_hook_entries`, `source_line`, `ledger_command`); `asks/store.py` (`_expired` :70); `tests/paid/timing.py` (`marker_ask`, `selection_ask`, `bash_ask`, `bash_window`, `busy_facts`, `check_scan`); `tests/paid/test_harness.py:2389`.
- `orca_runner` (10 rows): `orca_send` (`relay.py:277`), `discover_project_run` (`relay.py:193`), `install_net_command`, `net_status_command` (`asks/commands.py`), `ledger_command`; `tests/paid/harness.py` (import and `remove_net` :613), `tests/run_ledger/test_build.py:150`.
- `probes.collect` (4 rows): `run` (`sweep/commands.py:521`); `tests/sweep/test_readonly.py:151`, `tests/sweep/test_probes_allowlist.py:316` and `:1396`.
- `sweep/ledger.py` as a whole: used by 14 files (graph file outline), among them `asks/commands.py`, `asks/relay.py`, `asks/store.py`, `sweep/commands.py`, `tests/asks/test_asks.py`, `tests/asks/test_run_discovery.py`, `tests/paid/harness.py`, `tests/run_ledger/test_build.py`.

## Pre-check

Advisory; the plan `TASK-WF-designSpec-20261211-035025.md` was not edited by this step beyond two wording fixes made before this record (Task 18 and Task 19 acceptance bullets).

- Files named by tasks: every path was checked with `test -e` and exists, except the files the tasks create (`src/superclaude/cli/engine/*`, `src/superclaude/cli/sweep/contract.py`, `src/superclaude/cli/sweep/module.py`, `src/superclaude/cli/asks/module.py`, `tests/engine/*`, the new test files, `docs/developer-guide/sweep-engine.md`), which do not exist yet and are listed as created.
- Symbols and lines: every definition line in `## Resolved symbols` came from a graph row of this run. Test lines confirmed by Grep and Read in this step: `tests/asks/test_asks.py:413` (`setattr(relay, "orca_runner", ...)`), `tests/asks/test_run_discovery.py:90-92` (patches `probes.bind_run`, `relay.orca_runner`, `relay.run_sweep`), `tests/run_ledger/test_cli.py:42` and `:143` (patch `ledger.orca_runner` and `ledger.locked`), `tests/skills/test_worker_contract.py:1871-1875` (pins `net.TRIGGER`, `net.PRECHECK`, `net.STALE_AFTER_S`), `src/superclaude/commands/sweep.md:22` and `src/superclaude/core/HOW-WE-WORK.md:376` (the schedule sentences Task 18 edits), `src/superclaude/cli/main.py:587` and `:595` (registrations; Task 14 adds one after `:595`), and the import blocks `asks/relay.py:23-26`, `asks/store.py:27`, `asks/commands.py:13-15` (Task 7).
- Carried from the design source and not re-read here: `tests/sweep/test_cli_registration.py:48-69` (a Grep of the file shows the lazy-import test exists; the exact range was not read), `tests/sweep/test_probes_allowlist.py:420-448` and `:3336`, `tests/run_ledger/test_build.py:150` and `:267`, `tests/paid/harness.py:41` and `:613`, `tests/paid/test_harness.py:2389`.
- Dependents of touched symbols that no task names: `tests/sweep/test_report.py` (imports `asks/relay.py`; `relay`'s public names do not change), `tests/paid/test_terminal_asks_real.py` (imports `asks/relay.py`; skipped unless the paid switches are on), `tests/paid/test_harness.py:2389` (uses `probes.parse_time` through `tests/paid/timing.py`, which Task 4 names), `src/superclaude/cli/contract.py` and `tests/cli/test_contract_keep.py` (named in the design, imports `probes`, `sweep.commands._check_root`, `sweep.models`; Task 9 changes none of those names). All pass unchanged under the whole-tree gate of every task.
- Design inconsistency found and resolved in the plan: section 4.1 of `./source.md` lists Run binding under the sweep gather stage, while section 6.3 moves only lines 581-612 of `sweep/commands.py` `run`. Task 9 follows section 6.3 (binding at lines 543-566 stays in `run`) and records the choice.
- Unverified: whether `make lint` (`ruff check .`) accepts the new package without edits (it was not run), and whether `tests/engine/` needs an `__init__.py` (Task 4 tells the executor to follow the neighbouring test folders).
