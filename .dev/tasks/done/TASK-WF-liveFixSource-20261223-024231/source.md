---
ask_format: 1
---

# Issue 1599 live check: the sweep cannot read a concise worker-show reply

## In plain words

Background: pull requests 1645 (issue 1599) and 1635 (issue 1614) are merged. The coordinator ran the live check of issue 1599 and it fails its first "Done when" item: in the live report 516 of 519 rows are "could not determine" and no running worker is classed.

What each answer does: the plan below needs the coordinator's approval before any file changes. Approve: the worker runs `/sc:implement` on it. Reject: nothing changes.

Risks: an Orca older than the one that introduced the concise reply may refuse the `--full` flag; that behaviour was not observed (see Open items).

## Problem

The installed Orca (observed 1.4.295-aidev02.0e2feed56eb0) answers `orchestration worker-show --dispatch <id> --json` with a concise record: `result.{dispatchId, taskId, runId, state, stage, liveness, activity, lastActivity, terminal, terminalState, workspace}`; `liveness` is a string, `workspace` is `<id>::<absolute path>`. `parse_worker_show` in `src/superclaude/cli/sweep/probes.py` reads the old nested fields (`dispatch.dispatchedAt`, `dispatch.completedAt`, `dispatch.status`, `dispatch.assigneeHandle`, `dispatch.assigneePaneKey`, `projection.liveness.verdict`, `projection.outcome`, `worker.worktreeId`, `terminal.worktreePath`), so for a concise reply the dispatch window, liveness, outcome, status and worktree path are all empty and every Orca row ends in could not determine.

The same call with `--full` still returns the old nested shape. Live captures (read only, in `.dev/issues/1599/live/`):

- `worker-show-1099.json` (406 bytes): the concise reply.
- `worker-show-1099-full.json` (7710 bytes): the `--full` reply; its top-level keys under `result` are `dispatch`, `worker`, `projection`, `handedOnTo`, `terminalResource`, `terminal`, `observation`, `autoReleaseAt`, `coordinatedFrom`.
- `worker-list.json` (32561 bytes, 100 concise worker rows, no `resource` or `projection` object; row keys: agent, attention, dispatchId, host, liveness, outcome, state, taskId, terminal, terminalState, workspace).
- `live-sweep-20261223.md`: the report of the failing live run: 519 sessions, 103 `orca worker-show` source rows (one show per Orca worker, not per session row), collected 02:22:31Z to 02:23:14Z (43 s) with concise shows.

## Findings from reading the code (what the plan rests on)

- The only call that builds the show argv is `_show_call` in `src/superclaude/cli/sweep/probes.py` (`"orchestration", "worker-show", "--dispatch", dispatch, "--json"`); `ALLOWED_ORCA` holds the one allowed template for it (the tuple of 12 templates, NFR-014). `ledger.py` and `module.py` (`RUN_LEDGER_ORCA`) use worker-list only.
- `cli/coord_watch` makes no Orca call; it reads the sweep payload and only the source names `orca worker-show <dispatch>` and `orca worker-list ...` (`observation.py`). Adding `--full` to the argv does not change a source name, so it needs no change.
- Tests that pin the show argv exactly (they need the new argv): `tests/sweep/test_probes_allowlist.py` (template at line 72, helper at 160, fake-Orca match at 437 and 1410), `tests/sweep/test_cli_contract.py` (line 71), `tests/sweep/test_readonly.py` (line 41), `tests/lifecycle/fake_orca.py` (line 43) and `tests/lifecycle/conftest.py` (reply key at line 553). `tests/paid/harness.py` builds its own show argv for evidence files and is a different reader (left unchanged). The existing show fixtures `tests/sweep/fixtures/captured-worker-show-*.json` are the nested (full) shape, which is the shape `--full` returns.
- A sibling reader of the concise worker-list row is blind: `ledger._live_ids` in `src/superclaude/cli/sweep/ledger.py` reads only `resource.worktreeId`, while a concise row carries the path only in the top-level `workspace` string (the worker-list probe `_list_row_path` already falls back to it). Outside `cli/sweep` and `cli/coord_watch`: `src/superclaude/cli/observe/parse.py` (the dashboard reader) reads only nested `resource.*` and `projection.*` keys and is blind to a concise row (this answers the open dashboard check of plan task 11 of the issue-1599 package as "blind"); that is NOT part of this plan (separate follow-up for the coordinator to file).
- The concise worker-list reply also pages differently, and the sweep reads only its first page. The capture `worker-list.json` has `result.{workers, nextCursor, scope, warnings}` with no `page` object; its warning says `Showing 100 of 128 Dispatches, newest first; more are on later pages.` (Run `run_194a4f5c4a71`). `_all_worker_pages` in `src/superclaude/cli/sweep/probes.py` follows a next page only while `page.hasMore` is true and checks `page.total`, and `_fetch_workers` in `src/superclaude/cli/sweep/ledger.py` does the same, so for a concise reply no next page is read, no gap is recorded and the source row `orca worker-list <run>` says `read`: 28 of the 128 Dispatches of that Run are dropped without a trace. (The 1614 fix covers the row's path only.) The dashboard adapter `cli/observe/adapter.py` has its own paging; it is outside this plan.
- Size and speed with `--full`: 7.7 KB per reply against 0.4 KB; about 103 shows in the live run, so about 0.8 MB in all, far under the 8 MiB per-call output limit (`OUTPUT_LIMIT`). The per-call time of `--full` was NOT measured (the worker session may not call Orca). The sweep keeps its limits: 5 show threads, 10 s per call, 90 s in all.

## Requested change

1. Make the sweep ask for the full reply: the one allowed show template and `_show_call` gain `--full` (replace the template, so the tuple stays at 12 templates), and the tests and fakes that pin the argv follow.
2. A test built from the live capture that fails first: a fake Orca that answers `worker-show` with the concise capture (`worker-show-1099.json`) when `--full` is absent and with the full capture (`worker-show-1099-full.json`, ids unchanged) when `--full` is present, run through the real probe and classifier path with the worker-list rows of the concise list capture; the assertion is that the running worker's row is not could not determine (its observation carries a dispatch window, liveness `live`, outcome `in_progress`, and the worktree path). Before the change (no `--full` in the argv) the test fails; after it, it passes. Copy the three small captures into `tests/sweep/fixtures/` (names with `live-` in front; no secret in them; verify).
3. The failure path: a fake Orca that refuses the `--full` flag (nonzero exit, as an unknown option would) leaves every Orca row could not determine, with each `orca worker-show <id>` source row `unscanned` and a reason, and the sweep still exits cleanly (no crash, no first-call "unavailable" verdict).
4. `ledger._live_ids` also reads the `workspace` string of a concise worker-list row; a test from the concise list capture fails first.
5. Follow a concise worker-list reply to its next page: when the reply has no `page` object and `result.nextCursor` is a non-empty string, `_all_worker_pages` (probes) and `_fetch_workers` (ledger) treat it as "more pages", read the next page with that cursor under the same cursor, page-cap and budget rules, and stop when a page carries no `nextCursor`. A reply with a `page` object keeps today's rules unchanged. A test from the concise list capture (two pages built from its rows, the first with the capture's `nextCursor`) fails first: before the change only the first page is read.
6. The coordinator re-runs the live check: the live sweep report classes the running workers (not all could not determine), and no source row says `time budget reached` (the 90 s budget); the source rows of the Run with 128 Dispatches show its second page read. Reading every page raises the number of shows well above the 103 of the failing run, so the 90 s budget is the thing to watch.

## Out of scope

- A retry of the show call without `--full` for an Orca that refuses the flag (not observed; decide after the coordinator reports what such an Orca answers).
- `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/`.
- Any change to the progress rules of pull request 1645.

## Constraints

- The sweep stays read-only: only the allowlisted Orca calls (`ALLOWED_ORCA`), `orca-ide` never bare `orca`.
- No file under `.claude/` is staged.
- The launch-level guard blocks Orca calls in the worker session; every live fact comes from the captures.

## Open items for the coordinator (not decided here)

- What an Orca without `--full` answers (a refusal, or the full shape by default): not observed, it needs one live call on such an Orca.
- Whether `worker-list --json --full` exists and returns the nested rows with a `page` object: not observed. The plan does not depend on it; it reads the concise page cursor instead.
- The time of one `--full` show against one concise show: not measured; read it from the live re-run of step 5.

## Revision 1

- Replaces package: TASK-WF-liveFixSource-20261223-022710 (archived under .dev/tasks/archive/TASK-WF-liveFixSource-20261223-022710/)
- Review report: .dev/reflect/pre-liveFixSource-20261223023246/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
