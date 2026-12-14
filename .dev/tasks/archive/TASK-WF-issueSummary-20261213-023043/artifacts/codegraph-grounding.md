# Codegraph grounding for TASK-WF-issueSummary-20261213-023043

## Run state

- index_state: fresh
- checked_at: 2026-12-13T02:30:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324
- access: mcp (codegraph_status answered "0 added, 0 modified, 0 removed"; lookup tools listed)
- tokens: none
- note: issue 1330 is merged (PR 1335, merge commit 02e819582 is this branch's base), so the root rule the source says to wait for is in place. `asks/module.py` still passes `root=Path(".")` and ignores it; `scope.root` of a sweep payload comes from `sweep/commands.py` `_find_root(Path.cwd())`.

## Resolved symbols

All of these were Read at their current line ranges before being named in the plan.

- src/superclaude/cli/asks/relay.py: `coverage_unknown` (77), `own_project_asks` (124), `_scan` (328), `check` (347), `send` (366)
- src/superclaude/cli/asks/store.py: `observe` (104), `pending_relays` (178)
- src/superclaude/cli/asks/commands.py: `CHECK_BUDGET_S` (36), `MIN_SWEEP_S` (37), `_resolve_run` (45), `relay_command` (89), `started = _monotonic()` (98)
- src/superclaude/cli/asks/net.py: `PRECHECK_TIMEOUT_S` (20), `create_args` (31)
- src/superclaude/cli/asks/module.py: `run_check` (65), `SPEC.timeout_s` (103)
- src/superclaude/cli/sweep/probes.py: `CURSOR_RE` (143), `check_orca_argv` (312), `_orca` (352), `_call` (455), `bind_run` (482), paging `except ValueError` (1440)
- src/superclaude/cli/sweep/ledger.py: `_fetch_workers` (233), `record_scan` (466); it already imports `RUN_ID_RE` from `.probes`
- src/superclaude/cli/sweep/module.py: `RUN_LEDGER_ORCA` (223), `REASON_LATEST` (43)
- src/superclaude/cli/engine/allowlist.py: `Policy`, `check`, `ArgvRejected` (an OSError)
- src/superclaude/cli/engine/schedule.py: `RETRY_AFTER` (22), the retry clause of `is_due` (77)
- tests/asks/test_sentinel_pins.py: `harness_orca_argvs` (45), the starred-call skip (62)
- tests/paid/harness.py: `install_real_net` (561), `reply = self.orca.call(*argv)` (582)

## Dependents

Codegraph caller rows are leads; each row below was confirmed by the Read of the named test or source file.

- `store.observe`: called by `relay._scan`; tests in tests/asks/test_asks.py (positional `store.observe(ledger, asks, NOW, True, run_id=...)` form, so a new parameter must be keyword with a default) and tests/paid/test_terminal_asks_real.py (`test_c6_two_asks_crash_and_concurrency`)
- `relay.own_project_asks`: called by `relay._scan` and tests/asks/test_asks.py (`test_only_the_destination_projects_asks_are_kept`)
- `relay.coverage_unknown`: called by `relay._scan`, tests/asks/test_asks.py, tests/sweep/test_report.py (line 837)
- `relay.check`: called by `AsksModule.process` (src/superclaude/cli/asks/module.py), tests/asks/test_asks.py, tests/asks/test_failclosed_sentinels.py (the handler of `check` is pinned to one `try` and five exception classes), tests/sweep/test_relay_contract.py (`MUTATION_CLASS["scope.root"]` is "must-fail" and a test asserts that)
- `probes.bind_run`: called by `asks/commands.py::_resolve_run`, `sweep/commands.py::_build_context`; tests/sweep/test_probes_allowlist.py (lines 905-967), tests/asks/test_run_discovery.py (the real-binding cases), tests/engine/test_zero_invocation.py (patches it)
- `ledger._fetch_workers`: called by `ledger.build_ledger`; tests/engine/test_callsite_inventory.py (line 241, pages with cursor "c1")
- `harness_orca_argvs`: called by tests/asks/test_sentinel_pins.py and tests/engine/test_callsite_inventory.py (`test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy`)
- `commands.CHECK_BUDGET_S`: pinned to 100 in tests/asks/test_module_check.py (line 124); read by tests/asks/test_run_discovery.py (lines 461-497); `asks/module.py::SPEC.timeout_s` is compared with `net.PRECHECK_TIMEOUT_S` in tests/engine/test_registry_modules.py (line 47)
- `run_ledger.last_scan_at` readers: `net.net_status` (via `asks/commands.py`), `sweep/commands.py` (line 561), `sweep/report.py`; docs: docs/developer-guide/orchestration-cli-internals.md (lines 52, 68), docs/user-guide/run-ledger.md (line 18)

## Pre-check

Advisory; read-only on the plan. Files, symbols and dependents were re-checked after the plan passed the gate.

- Files: all 28 paths the eight tasks name exist (`test -e`); none is missing.
- Symbols: every function, constant and test named in the tasks was Read in this run (see Resolved symbols); the test names in tests/asks/test_run_discovery.py and tests/asks/test_module_check.py were copied from the files.
- Dependents named by a task: the `relay.check` handler pin (Task 3), `MUTATION_CLASS["scope.root"]` (Task 1), the `CHECK_BUDGET_S == 100` pin (Task 5), the two harness enumerator callers (Task 6), the `_fetch_workers` call-site test (Task 7).
- Dependents no task edits that should still pass: tests/paid/test_terminal_asks_real.py (calls `store.observe` without the new keyword), tests/engine/test_zero_invocation.py (patches `bind_run`), tests/engine/test_cli.py (a payload with a root), tests/sweep/test_report.py (calls `coverage_unknown`).
- Not verified: the 10 s start-up allowance (Task 5) is an assumption, not a measurement; whether real Orca cursors fit `CURSOR_RE` is not checked live (Task 7). Both are stated in the tasks.
