---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-liveFixSource-20261223-024231
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Make the sweep read the live Orca replies: full worker-show, every page of a concise worker-list, live worktrees from a concise row

Source: ./source.md
Goal: A live sweep classes the running Orca workers instead of putting 516 of 519 rows in "could not determine": each `worker-show` is asked for the full reply, a concise `worker-list` reply is followed to its later pages, and the Run ledger reads the worktree of a concise row. Every change is shown by a test built from the live captures of 2026-12-23 that fails before the change. After merge the coordinator re-runs the live check (source step 6, R1:M-1) and reads that no source row says `time budget reached`; the 90 s budget is the open risk to report.

## Constraints

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

## Phase 1: Read the full worker-show reply

## Task 1: Add the live captures as fixtures and a test of the show call that fails first

Create three fixtures in `tests/sweep/fixtures/` from the captures in `.dev/issues/1599/live/` and list each one in `tests/sweep/fixtures/SOURCES.md` in that file's existing format:
- `live-worker-show-concise.json`: a byte copy of `worker-show-1099.json` (406 bytes, the concise reply of Orca 1.4.295: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`).
- `live-worker-show-full.json`: a copy of `worker-show-1099-full.json` (the `--full` reply, nested `dispatch`, `worker`, `projection`, `terminal` objects). Read it for a secret first; its `terminal.preview` string holds terminal text, so replace that one value with `preview removed` and change nothing else.
- `live-worker-list-concise.json`: a copy of `worker-list.json` that keeps `ok`, `result.scope`, `result.warnings` and `result.nextCursor` as captured and only three `result.workers` rows: the row with `dispatchId` `ctx_ba5b603a7377` and the first two other rows in file order.

Then add tests to `tests/sweep/test_probes_allowlist.py` next to the other show tests, built on its `patch_orca` fixture, its `_collect` and `classify_all` helpers and its `RUN1` constant (the ids inside the captures stay as captured). Test A: reply to the `worker-list` call for `RUN1` with the trimmed concise list without its `nextCursor`, to both `task-list` calls with no tasks, to `worker-show --dispatch ctx_ba5b603a7377 --json` with the concise capture, and to the same argv plus `--full` with the full capture; assert on the observation that `collect` returns for `ctx_ba5b603a7377`: `dispatch_started` is 2026-12-22 20:20:40 UTC, `dispatch_status` is `dispatched`, `liveness_verdict` is `live`, `outcome` is `in_progress` and `worktree_path` is `/home/coder/workspaces/worktrees/IronClaude/issue-1099` (if the project scope drops that row, re-path the `workspace` and `worktreeId` values to a folder under the test's sweep root and assert the re-pathed value), and that after `classify_all` the row's notes do not hold the note for an unobservable Dispatch window. Test B: a fake that answers the `--full` show argv with kind `call_failed` and has no answer for the old argv; assert the show's source row is `unscanned` with a reason, the sweep input is still usable (Orca stays available, no first-call "unavailable"), and the row has no dispatch window.

Run the new tests before Task 2 and record the failing test id and its failing assertion in `./artifacts/t1-fails-without.md`.

Acceptance criteria:
- The three fixtures exist under `tests/sweep/fixtures/`, each is listed in `SOURCES.md`, and none holds a secret (the read for a secret is stated in `./artifacts/t1-fails-without.md`).
- Test A exists and, run against the unchanged `src/superclaude/cli/sweep/probes.py`, fails on the assertion about `dispatch_started` (the concise reply carries no dispatch window); the failure is recorded in `./artifacts/t1-fails-without.md`.
- Test B exists and passes both before and after Task 2 (it pins the failure path and is not a fails-first test; the artifact says so).
- `uv run ruff check tests/sweep` and `uv run ruff format --check tests/sweep` pass.

## Task 2: Ask Orca for the full show reply and update the tests that pin the old argv

Depends on: Task 1

In `src/superclaude/cli/sweep/probes.py` replace the show template of `ALLOWED_ORCA` (line 85) with `("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full")` and add `"--full"` to the argv that `_show_call` builds (line 1946); the old template is removed, so the tuple keeps 12 entries. Change nothing in `parse_worker_show`. Update every place that pins the old show argv: `tests/sweep/test_probes_allowlist.py` (the expected template at line 72, the `ws` helper at line 160 and the fake-Orca matches at lines 437 and 1410), `tests/sweep/test_cli_contract.py` (line 71), `tests/sweep/test_readonly.py` (line 41), `tests/lifecycle/fake_orca.py` (the template at line 43) and `tests/lifecycle/conftest.py` (the reply key at line 553). Leave `tests/paid/harness.py` and the `captured-worker-show-*.json` fixtures as they are (they are the nested shape that `--full` returns).

Acceptance criteria:
- Test A of Task 1 passes now, and Test B still passes.
- `probes.ALLOWED_ORCA` holds the `--full` show template once and no show template without `--full`; `len(probes.ALLOWED_ORCA) == 12`; `check_orca_argv` accepts the `--full` show argv and refuses the old one; `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_allowlist_inbox.py` and `tests/lifecycle/test_fake_orca.py` (it requires the fake's templates to cover `probes.ALLOWED_ORCA`) pass.
- `uv run pytest tests/sweep tests/engine tests/lifecycle tests/coord_watch tests/run_ledger tests/observe tests/asks -q` passes; `cli/coord_watch` needs no edit because it reads only the source names `orca worker-show <dispatch>`, which do not change.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:375

## Phase 2: Read every page of a concise worker-list reply

## Task 3: Follow a concise worker-list reply to its next page in the sweep read

Depends on: Task 2

A concise `worker-list` reply has `result.{workers, nextCursor, scope, warnings}` and no `page` object (capture: `Showing 100 of 128 Dispatches, newest first; more are on later pages.`). `_all_worker_pages` in `src/superclaude/cli/sweep/probes.py` (line 1586) follows a next page only while `page.hasMore` is true, so a concise reply is read as one complete page and the source row says `read`. First add the test to `tests/sweep/test_probes_allowlist.py` and run it: the first page is the trimmed concise list of Task 1 with its captured `nextCursor`; the second page, answered for `worker-list --run RUN1 --json --limit 100 --cursor <that cursor>`, holds two further rows (copies of a captured row with new `dispatchId` and `taskId` values) and no `nextCursor`; assert that `collect` returns observations for all five Dispatches, that the source row `orca worker-list <run> page 2` is `read`, that no worker-list source row is `unscanned`, and that the input is not marked truncated. Record its failure in `./artifacts/t3-fails-without.md`. Then change `_all_worker_pages`: when the reply has no `page` object and `result.nextCursor` is a non-empty string, treat it as "more pages" with that cursor, and read each later page the same way, under the existing rules (cursor shape check, repeated cursor, page cap, budget). A reply that has a `page` object keeps today's rules unchanged. Add a test that a concise page 2 that repeats the first cursor ends in the existing `page cursor repeated` gap.

Acceptance criteria:
- The new paging test fails before the change (only three rows are read) and passes after it; the failure is recorded in `./artifacts/t3-fails-without.md`.
- The repeated-cursor test passes, and every existing paging test in `tests/sweep/test_probes_allowlist.py` (the `page`-shaped replies at lines 363 and 1589) passes unchanged.
- `uv run pytest tests/sweep -q` passes.
- The completion message repeats the open item that the 90 s time budget of the live re-run is not yet measured (R1:M-1).

## Task 4: Follow a concise worker-list reply to its next page in the Run ledger

Depends on: Task 3

`_fetch_workers` in `src/superclaude/cli/sweep/ledger.py` (line 275) pages `worker-list` by `result.page.hasMore` and `result.page.nextCursor`, so it also reads only the first page of a concise reply. First add the test to `tests/run_ledger/test_build.py`, using its paged-reply helper (line 76) extended with a concise form (`{"workers": [...], "nextCursor": "<cursor>"}` and no `page`): page 1 with a `nextCursor`, page 2 without; assert that all rows of both pages reach the ledger build, and record the failure before the change in `./artifacts/t4-fails-without.md`. Then change `_fetch_workers` to treat a missing `page` object with a non-empty string `result.nextCursor` as "more pages", under the existing cursor pattern, repeated-cursor and page-cap rules; a reply with a `page` object keeps today's rules. `ledger.py` must not import anything new from `probes` (`tests/run_ledger/test_imports.py`).

Acceptance criteria:
- The concise paging test fails before the change and passes after it; the failure is recorded in `./artifacts/t4-fails-without.md`.
- The existing `page`-shaped tests of `tests/run_ledger/test_build.py` (including `test_page_cap_fails`), `tests/run_ledger/test_imports.py` and `tests/sweep/test_ledger_input.py` pass unchanged.
- `uv run pytest tests/run_ledger tests/sweep/test_ledger_input.py -q` passes.

## Phase 3: Read the live worktree of a concise row

## Task 5: Read the worktree of a concise worker row in the Run ledger

Depends on: Task 4

`_live_ids` in `src/superclaude/cli/sweep/ledger.py` (line 75, called only by `decide` at line 133) reads a worker's worktree only from `resource.worktreeId`; a concise row carries it only in the top-level `workspace` string (`<id>::<absolute path>`, the same form as a worktree `id` in `worktree list`), so a Run whose worktrees are live never gets the `live_worktree` reason. First add the test to `tests/run_ledger/test_rules.py` next to `test_live_worktree_run_in` (line 50): a worker row `{"dispatchId": ..., "workspace": "<id>::<path>"}` without `resource`, with `<id>::<path>` equal to the `id` of a listed worktree, gives the reasons `["live_worktree"]` and `live_worktree_ids` holding that id; record its failure before the change in `./artifacts/t5-fails-without.md`. Then make `_live_ids` read `resource.worktreeId` first and the `workspace` string when there is no `resource` worktree id, with the rest of the rule unchanged.

Acceptance criteria:
- The new test fails before the change and passes after it; the failure is recorded in `./artifacts/t5-fails-without.md`.
- `tests/run_ledger/test_rules.py` (including `test_live_worktree_run_in` and the last-active test at line 195) and `tests/run_ledger/test_store.py` pass unchanged.
- `uv run pytest tests/run_ledger tests/sweep -q`, `uv run ruff check src tests` and `uv run ruff format --check src tests` pass.
