# U3 gate reading (design section 5.6), run of 2026-12-08

Attempt folder read: `./artifacts/paid-run/` (attempt 1). C4 ran to completion there (`C4.json`, PASS), so its capture files exist (whether they are complete evidence is read below). Attempt 2 reran only C5 and C6 and holds no title or sweep captures. Files read: `./titles/at-ask-worker-show-ctx_8b4d753b337f.json`, `./titles/at-end-worker-show-ctx_8b4d753b337f.json`, `./titles/at-ask-worker-list.json`, `./titles/at-end-worker-list.json`, `./sweeps/default/result.json`, `./sweeps/run/result.json`, and the two sweep reports they name (`.dev/sweeps/paid-run-default/20261208-193424-sweep.json`, `.dev/sweeps/paid-run-run/20261208-193524-sweep.json`; these folders are gitignored and outside the package, so they are cited here by path and copied nowhere).

## Gate outcome: deferred

The U3 gate does not open on this evidence, and "not reproduced in this capture" cannot be claimed either, because the captures are incomplete and were taken too early:

- Coverage. Both sweep commands exited 0, but both reports say `ask_coverage.complete: false` (many `unknown_rows` transcripts) and list sources with `coverage` other than `read` (default sweep: `contract ctx_...` entries `unscanned`; run sweep: `claude project ...` folders read as file counts, and the remote-hosts source `unknown`). Files: `.dev/sweeps/paid-run-default/20261208-193424-sweep.json`, `.dev/sweeps/paid-run-run/20261208-193524-sweep.json`.
- Timing. The C4 ask was first seen at 2026-12-08T19:35:12Z (`./C4.json`, `relay_message` line "First seen"). The default sweep is stamped 19:34:24Z, 48 seconds before the ask existed. The run sweep is stamped 19:35:24Z, 12 seconds after, and the ask's transcript id (`3718873a-a4e7-4db5-a9de-57d698764917`) does not appear in either report. The `at-ask` title file shows the worker's last output at about 19:34:23Z with its preview still "Incubating" (`./titles/at-ask-worker-show-ctx_8b4d753b337f.json`).
- So the rows read below ("working", no asks) describe the Run before or just as the ask appeared, and say nothing about whether a paid-test row is shown to a person once the ask exists. The gate needs a capture taken after the ask is visible in a complete sweep.

## V1: does the title prefix survive?

Yes, in both moments. `terminal.title` of dispatch `ctx_8b4d753b337f` is `paid-test:run_3f058860fb55:c4-worker` in `./titles/at-ask-worker-show-ctx_8b4d753b337f.json` and in `./titles/at-end-worker-show-ctx_8b4d753b337f.json`. The `worker-list` files carry no `title` key at all, as the design says: the title comes from `worker-show` only. This covers the C4 worker only: the coordinator terminal is created before the Run exists and carries `paid-test:pending:coordinator` by design, and the C5 automation sessions carry no title (not captured).

## Capture (a), the default sweep

`sweeps/default/result.json`: exit code 0, scope lists 11 Runs including `run_3f058860fb55`. The Dispatch row `orca:ctx_8b4d753b337f` is class `working` with no `waiting_kind`, no notes; `waiting` is `{"a": [], "b": []}` and `asks` is empty. None of `waiting_signal.agent_wait`, `waiting_signal.ready_task` or `terminal_ask` appears for it. Summary counts show 661 rows of `could not determine`, 1 `working`, 1 `finished`, 0 `waiting on a person` (from `summary.counts`; these are other sessions on the machine and are not claimed to be paid-test rows: no title containing `paid-test` is present in the report).

## Capture (b), `sweep run --run run_3f058860fb55`

`sweeps/run/result.json`: exit code 0, scope is that one Run. The Dispatch row `orca:ctx_8b4d753b337f` is again class `working`, no `waiting_kind`, `waiting` empty, `asks` empty.

## Also observed

At both moments the Orca `worker-list` and `worker-show` projections carry `attention.categories: ["input"]` and `requiresAction: true` for the dispatch (`./titles/at-ask-worker-list.json`, `./titles/at-ask-worker-show-ctx_8b4d753b337f.json`), while the sweep classes the same row as `working`. The capture (b) report counts 135 rows of `could not determine` next to 1 `working` row, so the scoped sweep is not a one-row picture either.

## V4 and V7

- V4 (where the issue comment's fake paid-test asks were seen): not answered (deferred, as the gate). Neither sweep shows a paid-test ask. The C5 automation's real-HOME sessions were not captured (not captured), so this capture does not say whether those produce fake asks.
- V7 (does an unscoped sweep list another Run's Dispatch rows): the default sweep's `scope.runs` includes the suite's Run `run_3f058860fb55` and its Dispatch row appears, so an unscoped sweep does see the suite's Run in this capture.

## What is not decided here

This file does not open U3 and does not post any decision: the coordinator posts it. `src/superclaude/cli/sweep/testsession.py` was not created and nothing under `src/superclaude/cli/sweep/` was changed.
