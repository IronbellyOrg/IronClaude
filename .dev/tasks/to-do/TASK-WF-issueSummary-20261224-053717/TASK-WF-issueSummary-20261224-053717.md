---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-053717
version: "1"
priority: High
created_date: "2026-12-24"
---

# Read every page of the Orca Run list and warn on a long degraded state (issue 1735)

Source: ./source.md
Goal: The worker-question check, change watcher, sweep inbox read, `asks relay`, `coordinator-standing owned` and `sweep ledger` see every Orca Run, not only the first page, and `superclaude engine status` prints one warning line for a module degraded an hour or more ago with no success since (F3).

## Constraints

- Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.

## Phase 1: One shared paged read

## Task 1: Add the shared paged `run-list` reader and its exact allowlist

In `src/superclaude/cli/engine/allowlist.py` add a `Policy` named `RUN_LIST` with exactly two templates: `orchestration run-list --json --limit 100` and the same followed by `--cursor <cursor>`. It imports `RUN_CURSOR_RE` and `RUN_PAGE_LIMIT` from `engine/orca.py` (F1).

In `src/superclaude/cli/engine/orca.py`, which never contains the word "allowlist" (F1), add `RUN_CURSOR_RE` (the same pattern as `CURSOR_RE` in `src/superclaude/cli/sweep/probes.py`; the engine may not import the sweep package), `RUN_PAGE_LIMIT = 100`, `MAX_RUN_PAGES = 20`, `NO_TIME = "not enough time left"`, the exception `RunListError` and `read_run_list(runner, ready=...)`. It builds the argv as a list literal (with the cursor added by `+=`), calls `runner` once per page, follows `result.nextCursor` until it is absent or null (R2:F4), and returns all rows of `result.runs`. A row whose string `id` was already returned by an earlier page is dropped. It raises `RunListError`, never returning a part list, when a reply has a non-zero exit, is not JSON, has no `ok` true or no `result.runs` list, when a cursor is a non-string other than null (R2:F4), repeats or does not match `RUN_CURSOR_RE`, when more than `MAX_RUN_PAGES` pages are needed, or when `ready()` is false before a second or later page. The error texts for a bad reply are the ones `project_run_from_reply` in `src/superclaude/cli/asks/relay.py` uses today. Errors raised by `runner` itself pass through unchanged.

Acceptance criteria:
- New `tests/engine/test_run_list.py`: one page, two pages (the second argv ends `--cursor <value>`), each bad-reply case on the first and on the second page, a repeated cursor, a cursor starting with `-`, a non-string cursor, a null `nextCursor` that ends the read (R2:F4), the page bound, `ready` false before page two, and a duplicate id across pages.
- The same file checks that every argv the reader sends passes `check(RUN_LIST, argv)`, that `--limit 200`, the bare `orchestration run-list --json` and an extra token are rejected, and that `RUN_CURSOR_RE == probes.CURSOR_RE`.
- `tests/engine/test_callsite_inventory.py` lists the new `runner` call in `engine/orca.py` under a `run_list` policy entry, and `uv run pytest tests/engine` passes.

## Phase 2: Every lookup reads all pages

## Task 2: Use the shared read in the coordinator Run lookups

Depends on: Task 1

Covers: REQ-1735001, REQ-1735002, REQ-1735003, REQ-1735004

In `src/superclaude/cli/asks/relay.py`, `discover_project_run` reads with `read_run_list(read_runner, ready=...)` and turns `RunListError` into `unreadable`; its `ready` lets a second or later page start only while the pages so far took under `RUN_PAGES_WINDOW_S = 10`, a new constant in `relay.py`, so the worst-case lookup grows by 10 s (F2). Replace `project_run_from_reply(code, out, name)` with `project_run_from_rows(rows, name)`, which keeps the matching rules (legacy-row skip, malformed row or id is `unreadable`, zero is `missing`, two or more is `ambiguous`). In `src/superclaude/cli/coord_watch/target.py`, `find_coordinator_run` uses the same two functions and passes `ready` so that no further page starts with less than the Orca timeout left; `NO_TIME` comes from `engine/orca.py` and stays importable from `target`, because `src/superclaude/cli/sweep/inbox_source.py` compares it.

Allow exactly the new argv: `ASK_READ_ORCA` in `src/superclaude/cli/asks/policy.py` and `WATCH_READ_ORCA` in `src/superclaude/cli/coord_watch/policy.py` take the templates and placeholders of `RUN_LIST`. The combined policies `WATCH_ORCA` (same file) and `ASK_ORCA` in `src/superclaude/cli/asks/module.py` must merge the `<cursor>` placeholder into their placeholders, or the second page is refused.

Dependents that must keep working: `asks/commands.py` (`_resolve_run`), `coord_standing/owned.py` (`discover_project_run`), `asks/module.py` and `coord_watch/module.py` (`find_coordinator_run`), `sweep/inbox_source.py` (`_coordinator_run`), all under `src/superclaude/cli/`.

Acceptance criteria:
- With the coordinator Run on the second page: `discover_project_run`, `find_coordinator_run` and `AsksRelayModule.process` all return that Run id, so missed worker questions are passed on to it (tests in `tests/asks/test_run_discovery.py`, `tests/coord_watch/test_target.py`, `tests/asks/test_module_relay.py`).
- A second page that cannot be read gives `unreadable`, never `missing`, in both lookups; two matching Runs on different pages give `ambiguous`; running out of time before page two gives `unreadable` with `NO_TIME`.
- In `tests/asks/test_run_discovery.py`, a slow first page (10 s or more) with a `nextCursor` gives `unreadable` with no second call, and `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` adds `relay.RUN_PAGES_WINDOW_S` to its worst case (F2).
- `WATCH_ORCA` and `ASK_ORCA` accept the argv with a cursor, and all four policies reject the old bare `run-list --json` argv.
- The tests that spell the old argv or the removed function are updated and pass: `tests/engine` (`test_allowlist_asks.py`, `test_allowlist_watch.py`, `test_allowlist_isolation.py`, `test_zero_invocation.py`, `test_callsite_inventory.py`, `test_callsite_static.py`, `test_cli.py`), `tests/coord_watch`, `tests/sweep/test_inbox_source.py`, `tests/asks/test_run_discovery.py` and `tests/lifecycle/fake_orca.py`.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:102

## Task 3: Use the shared read in the Run ledger

Depends on: Task 2

Covers: REQ-1735002, REQ-1735003

In `src/superclaude/cli/sweep/ledger.py`, `build_ledger` reads Runs with `read_run_list(runner)` and turns `RunListError`, a missing Orca binary and a timeout into `OrcaFailure` with the same `orca-failure:` wording `_call` uses. In `src/superclaude/cli/sweep/module.py`, replace the bare `run-list` template of `RUN_LEDGER_ORCA` with the two templates of `RUN_LIST`. The only other dependent of `build_ledger` is `ledger_command` in the same file.

Acceptance criteria:
- `build_ledger` over a two-page fake lists the Runs of both pages (`orca.runs_listed` counts them), and a second page that cannot be read raises `OrcaFailure` so the old ledger file is kept (`tests/run_ledger/test_build.py`).
- `RUN_LEDGER_ORCA` accepts exactly the two new `run-list` argv and rejects the bare one (`tests/engine/test_allowlist_sweep.py`); `test_callsite_inventory.py` and `test_callsite_static.py` are updated for the call that left `ledger.py`.
- `uv run pytest tests/run_ledger tests/engine tests/sweep` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/ledger.py:642

## Phase 3: A long degraded state is visible

## Task 4: Print one warning line in `engine status` after an hour degraded (F3)

Covers: REQ-1735005

In `src/superclaude/cli/engine/state.py` give `ModuleState` an optional `degraded_since: str | None = None` (no schema version change, so older records still read). `finish_attempt` sets it only when an attempt ends `degraded` and none is set, and clears it on `success`; a `failed` attempt, `start_attempt` and `interrupt_leftover` keep an existing value and never start one (F3). A failed attempt continues the stretch because the module still has not worked, and clearing on failure would hide a long degraded stretch (R1:N1). `_problem` refuses a value that is neither null nor a time. In `src/superclaude/cli/engine/cli.py`, `_status` adds `warning` to a tick module's row when `degraded_since` is 3600 seconds old or more, and `_echo_rows` prints it as one line of its own that starts `WARNING:` and names the module, the time it started, `no successful run since` that time (R1:N1), the whole minutes and the reason code (`reason_code=none recorded` when the record holds none, R2:F6). The threshold is a constant. No new job, model, setting or message is added.

Dependents that must keep working: `engine/worker.py` (calls `start_attempt`, `finish_attempt`, `interrupt_leftover`) and `_workspace_status` in `engine/cli.py`, which prints through `_echo_rows`.

Acceptance criteria:
- A module degraded for 3600 seconds or more gets exactly one `WARNING:` line per `engine status` run, in the text output and as `warning` in `--json`; at 3599 seconds there is none; after one success there is none and a later degraded stretch counts from its own start (`tests/engine/test_cli.py`, `tests/engine/test_state_record.py`).
- A change of reason code between two degraded attempts keeps the start time; a record without `degraded_since` reads as before; failed, interrupted and running attempts keep an existing value and start none (F3).
- `uv run pytest tests/engine tests/asks tests/coord_watch` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:257

## Phase 4: Documents match the code

## Task 5: Update the engine and Run ledger documents

Depends on: Task 3, Task 4

In `docs/developer-guide/sweep-engine.md`, update the argv rows for the ask module, change watcher and `sweep ledger` (paged `run-list --json --limit 100 [--cursor <c>]`, at most 20 pages, an unreadable page is `unreadable`), and add `degraded_since` and the `WARNING:` line where the state record and `engine status` are described. In `docs/user-guide/run-ledger.md`, say that the build reads every page of `run-list`, so it now makes one `task-list` call for every Run on the host. In `docs/developer-guide/sweep-engine-runbook.md`, change the stage-two check (near line 103) to `run-list --json --limit 100`, following `nextCursor` (R2:F5).

Acceptance criteria:
- No line of the three documents (R2:F5) still shows the bare `run-list --json` argv as what these readers send or what a person runs.
- `make lint` and `make verify-sync` pass.
