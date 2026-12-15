# Codegraph grounding for TASK-WF-designSpec-20261212-234656 (carried from TASK-WF-designSpec-20261212-232055)

This package replaces `TASK-WF-designSpec-20261212-222654` (regenerate route after a review with 4 blocking findings). The symbols and dependents below are the ones read for the first plan; the readiness check was run again for this run and the sources under `src/`, `tests/` and `docs/` are unchanged since (`git status` shows no change under them).

## Run state

- index_state: fresh (`codegraph_status`: 5642 files, 77172 nodes, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-12T23:21:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1330
- access: mcp (lookup tools listed)
- switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset
- tokens: none

## Resolved symbols

Outlines read with `codegraph_node {file, symbolsOnly:true}` for the first plan; every line below was then read from the file, and the lines the review cited were re-read on 2026-12-12 (worker.py 328-330 and 483, scope.py 113-134, test_ledger_input.py 83-103, module.py 100-130).

| Source names | Resolved to | Read |
|---|---|---|
| `run_tick`, `worker_argv`, `_worker_env`, `_inside`, `_clean_loader_vars`, `WORKER_PATH_VAR`, `plan_tick`, `run_attempt`, `main` | `src/superclaude/cli/engine/worker.py:443`, `:260`, `:328`, `:424`, `:385`, `:61`, `:299`, `:109`, `:179` | yes |
| `engine_dir`, `module_state_path`, `root_key` | `src/superclaude/cli/engine/state.py:129`, `:136`, `:124` | yes |
| `tick_lock` | `src/superclaude/cli/engine/schedule.py:30` | yes |
| `tick_command`, `_status`, `status_command` | `src/superclaude/cli/engine/cli.py:45`, `:84`, `:117` | yes |
| `ModuleContext` | `src/superclaude/cli/engine/contract.py:51-59` (docstring at 53) | yes |
| `_build_context` | `src/superclaude/cli/sweep/commands.py:515` (try at 529, `bind_run` call at 538, except at 540) | yes |
| `SweepModule.gather` | `src/superclaude/cli/sweep/module.py:159` (the `_build_context` call at 173; publish and trim at 107-128) | yes |
| `ledger_entry_in_scope`, `path_of_ident`, `ProjectScope.contains` | `src/superclaude/cli/sweep/scope.py:123`, `:113`, `:45` | yes |
| `bind_run` | `src/superclaude/cli/sweep/probes.py:482` | yes |
| test helpers `where`, `tick`, `tick_with`, `ran_ok`, `tools_seen`, `HERE`, `ENV` | `tests/engine/test_worker.py:49`, `:84`, `:355`, `:366`, `:437`, `:32`, `:33` | yes |
| the 13 tests named `test_worker_env_*` | `tests/engine/test_worker.py:506`, `:530`, `:549`, `:576`, `:588`, `:634`, `:678`, `:706`, `:713`, `:732`, `:747`, `:758`, `:764` | yes |
| `Fake`, `BEHAVIORS`, `spec_for`, the `where` and `tools` behaviors | `tests/engine/fake_modules.py:45`, `:26`, `:117`, `:84`, `:74` | yes |
| `FILES`, `collect`, `problems` | `tests/engine/test_callsite_inventory.py:43`, `:87`, `:91` | yes |
| sweep test fixtures `sweep_root`, `patch_orca`, `patch_git`, `fixed_now`, `sweep_home`; the `no_subprocess` autouse guard | `tests/sweep/conftest.py:358`, `:160`, `:112`, `:170`, `:182`, `:23` | yes |
| sweep module tests `world`, `module_context`, `run_module`, `RUN`; ledger helper `put_ledger` | `tests/sweep/test_module_stages.py:27`, `:167`, `:177`, `:23`; `tests/sweep/test_ledger_input.py:83` | yes |

## Dependents

Caller rows from `codegraph_callers` and `codegraph_impact` are def-line leads; a call site is named only where it was read.

| Symbol changed | Dependents (resolution) |
|---|---|
| `run_tick` (signature unchanged, behavior changes) | `tick_command` calls it at `engine/cli.py:56` (call-site-verified); `tests/engine/test_worker.py` `tick` (call at 85), `tick_with` (call at 357), `tools_seen` (call at 450) (call-site-verified) |
| `engine_dir` (body changes to call `state_base`) | `tick_lock` at `engine/schedule.py:41` and `module_state_path` at `engine/state.py:139` (call-site-verified); impact reaches 28 symbols, mostly tests: `tests/engine/test_schedule.py`, `test_state_record.py`, `test_cli.py`, `test_worker.py` (def-line) |
| `module_state_path` (unchanged) | `engine/cli.py:96`, `worker.py:129`, `:317`, `:492` (read) |
| `_worker_env` (new loop) | `run_tick` at `worker.py:483` (call-site-verified, two arguments); the 13 `test_worker_env_*` tests (def-line) and 26 textual calls in `tests/engine/test_worker.py` |
| `_build_context` (new keyword-only parameter) | `SweepModule.gather` at `sweep/module.py:173` (call-site-verified); `run` in `sweep/commands.py` near line 606 (def-line only; the default `True` keeps it unchanged) |
| `state.py` (a new function is added; no existing name changes) | imported by 15 files, among them `asks/commands.py`, `asks/relay.py`, `asks/store.py`, `sweep/ledger.py`, `tests/engine/test_cli.py`, `tests/engine/test_schedule.py` (def-line) |
| `tests/engine/test_cli.py:129` (assertion changes) | `fake_modules.py` behavior `where` (read at 84-86) |

## Pre-check

Advisory; it edits no plan text. Run after the gate checks of the regenerated plan passed; no second readiness check.

- Files named by the 17 tasks: all exist (the first plan's check of 22 files stands; this plan names the same files, and the sources are unchanged); `.dev/brainstorms/20261211-020327-sweep-engine/merged-requirements.md` is named only as a file that is not edited, and it is absent from this checkout (it lives in the issue-1210 worktree).
- Anchors named by tasks, read from disk: as in the first plan, plus `worker.py` 328-330 and 369-371, `scope.py` 113-134, `tests/sweep/test_ledger_input.py` 83-103, `sweep/module.py` 107-128.
- Dependents of touched symbols that no task names: none found.
- Not checked: the test suites and the installed Orca CLI were not run; `sweep/commands.py` `run` was not read at its `_build_context` call site (def-line only; the default `guess_terminal=True` leaves it unchanged).
- tokens: none
