# Codegraph grounding: TASK-WF-designSpec-20261211-142604

## Run state

- index_state: fresh
- checked_at: 2026-12-11T14:28:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1271
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1271
- access: mcp (`codegraph_status`: 5486 files indexed, 0 added, 0 modified, 0 removed since index)
- degraded tokens: none
- Rule applied: graph rows only locate code; every `file:line` a task cites was re-read with Read or Grep in this run or in the `/sc:design` run whose output is the source.

## Resolved symbols

Existing code the plan's tasks read, run, or mutate on scratch copies (this plan changes none of it). "graph" = located with codegraph in this wave; "read" = read in full range with Read.

| Symbol or file | Location | How resolved |
|---|---|---|
| `PRECHECK`, `PROMPT`, `create_args` | `src/superclaude/cli/asks/net.py:19`, `22`, `31` | read |
| `_resolve_run`, `relay_command` | `src/superclaude/cli/asks/commands.py:38`, `82` | graph + read |
| `discover_project_run`, `single_run`, `own_project_asks`, `run_sweep`, `check`, `send`, `orca_send` | `src/superclaude/cli/asks/relay.py:193`, `135`, `104`, `42`, `326`, `345`, `277` | graph + read |
| `needs_relay`, `pending_relays`, `begin_relay`, `finish_relay`, `observe` | `src/superclaude/cli/asks/store.py:75`, `150`, `163`, `185`, `85` | read |
| `ALLOWED_ORCA`, `check_orca_argv`, `orca_binary`, `bind_run` | `src/superclaude/cli/sweep/probes.py:62`, `308`, `296`, `478` | graph + read |
| `compute_counts`, `orca_binary_path`, `orca_runner`, `LEGACY_RUN_ID` | `src/superclaude/cli/sweep/ledger.py:153`, `193`, `208`, `30` | graph + read |
| `project_scope`, `ledger_entry_in_scope` | `src/superclaude/cli/sweep/scope.py:73`, `123` | graph + read |
| `run` (sweep command), `_find_root`, `_has_git` | `src/superclaude/cli/sweep/commands.py:521`, `91`, `82` | read |
| `_ask_coverage` | `src/superclaude/cli/sweep/report.py:899` | read |
| `orca_row`, `LEGACY_ROW` | `tests/asks/test_run_discovery.py:319`, `334` | graph + read |
| `an_ask`, `payload_of` | `tests/asks/test_asks.py:23`, `44` | read |
| pinned Orca allowlist | `tests/sweep/test_probes_allowlist.py:420`, `429` | graph |
| captured fixtures | `tests/sweep/fixtures/captured-*.json` (20 files, listed in `SOURCES.md`) | `git ls-files` |
| new files (do not exist yet) | `tests/lifecycle/`, `docs/developer-guide/lifecycle-matrix.md`, `.dev/issues/1271/eval.md` | `test -e` printed nothing |

## Dependents

The plan changes no existing symbol, so there is no blast radius to order tasks by; the table lists who consumes the code the new tests drive or the eval mutates on scratch copies, so the tasks name them as "must keep working". `resolution`: `call-site-verified` = the call line was read in this run; `def-line` = only the caller's definition line is known from the graph (named as a dependent, not as "calls").

| Symbol | Dependents (graph) | resolution | Named by |
|---|---|---|---|
| `relay.discover_project_run` (`relay.py:193`) | `_resolve_run` (`asks/commands.py:38`; call at `:53`), `tests/asks/test_run_discovery.py:370` | call-site-verified for `_resolve_run`; def-line for the test | Tasks 4, 6, 9 |
| `_resolve_run` (`asks/commands.py:38`) | `relay_command` (`asks/commands.py:82`; call at `:92`) | call-site-verified | Tasks 6, 7 |
| `relay.own_project_asks` (`relay.py:104`) | `relay._scan` (`relay.py:308`; call at `:318`), `tests/asks/test_asks.py:59` | call-site-verified for `_scan`; def-line for the test | Tasks 7, 8, 13 |
| `relay.run_sweep` (`relay.py:42`) | `relay_command` via `functools.partial` (`asks/commands.py:100`, `:104`, callback registration), `tests/asks/test_asks.py:567`, `:581` (the second `run_sweep` at `issue_watch/dispatch.py:350` is a different symbol) | call-site-verified for `relay_command`; def-line for the tests | Tasks 3, 6, 10 |
| `store.finish_relay` (`store.py:185`) | `relay.send` (`relay.py:345`; call at `:383`), `tests/asks/test_asks.py:199`, `tests/paid/test_terminal_asks_real.py:671` | call-site-verified for `send`; def-line for the tests (the paid one is skipped without the two paid switches) | Task 7 (mutant M2) |
| `store.pending_relays` (`store.py:150`) | `relay.check` (`relay.py:326`; call at `:339`), `relay.send` (`relay.py:345`; call at `:368`), `tests/asks/test_asks.py:173`, `:190`, `:199`, `:222`, `:672` | call-site-verified for `check` and `send`; def-line for the tests | Tasks 7, 8 (mutant M4) |
| `probes.ALLOWED_ORCA` (`probes.py:62`) | `probes.check_orca_argv` (`probes.py:308`), `tests/sweep/test_probes_allowlist.py:420`, `:429` | def-line | Task 2 |
| `ledger.compute_counts` (`ledger.py:153`) | imported by `tests/sweep/test_ledger_input.py:16`, `tests/sweep/test_project_scope.py:23`, `tests/run_ledger/test_store.py:15` | import lines (graph) | Task 5 |
| `scope.ledger_entry_in_scope` (`scope.py:123`) | imported at `sweep/commands.py:37`, `tests/sweep/test_scope.py:179` | import lines (graph) | Tasks 5, 11 |
| `orca_row`, `LEGACY_ROW` (`tests/asks/test_run_discovery.py:319`, `:334`) | the new `tests/lifecycle/conftest.py` imports exactly these two names | planned | Tasks 1, 5, 12 |

Dependents no task changes but that stay green because nothing under `src/`, `tests/asks/`, `tests/sweep/` or `tests/paid/` is edited: the in-process tests listed above, `tests/run_ledger/test_store.py`, and the paid case `tests/paid/test_terminal_asks_real.py` (skipped unless both paid switches are set). Task 11 and Task 13 run `tests/asks`, `tests/sweep` and `tests/paid` and compare skip counts to prove it.

## Pre-check

Run after the plan passed the gate and before the reflect call; read-only; no new readiness check. Result: 15 tasks checked.

- Files named exist: every `src/`, `tests/` and `docs/` path a task cites resolves (`src/superclaude/cli/asks/{net,commands,relay,store}.py`, `src/superclaude/cli/sweep/{probes,ledger,scope,commands,report,models}.py`, `tests/asks/{test_asks,test_run_discovery}.py`, `tests/sweep/{test_ledger_input,test_probes_allowlist}.py`, `tests/sweep/fixtures/captured-*.json`, `tests/paid/test_harness.py`, `docs/developer-guide/{README,documentation-index,orchestration-cli-internals}.md`, `.github/workflows/test.yml`, `pyproject.toml`).
- Files the tasks create do not exist yet: `tests/lifecycle/`, `docs/developer-guide/lifecycle-matrix.md`, `.dev/issues/1271/eval.md`, `.dev/issues/1271/eval/` (checked with `test -e` and by the earlier directory listing).
- Symbols resolve: all symbols of "Resolved symbols" and the four mutant anchors of Task 7, each found exactly once (`relay.py:128`, `store.py:158`, `store.py:194`, `commands.py:53-54`).
- Listed dependents are real: see the Dependents table; call sites marked call-site-verified were re-read.
- Dependents of touched symbols that no task names: none (no existing symbol is touched). Tests in `tests/asks` that exercise `pending_relays` and `finish_relay` are named collectively by the A0 arm in Task 13.
- Notes: Task 13 builds the ALT-f copy without the `files` fixture (a fixture import breaks `pytest --fixtures`, `tests/sweep/test_ledger_input.py:58-59`); the plan adds `tests/lifecycle/test_jobs.py`, one small file the design did not list.
