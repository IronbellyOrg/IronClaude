---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryR1-20261224-202257
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Sweep and change watcher leftovers (issue 1699)

Source: ./source.md
Goal: The sweep stays inside its time limit with many old Runs, a stopped worker no longer keeps the change watcher degraded, a worker whose turn ended shows as waiting at once, and the six small leftovers are closed.

## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.

## Phase 1: The sweep and the watcher cope with old and stopped work

## Task 1: Date the Runs for which Orca sends no time

The 7-day cutoff (`entry_recent`, `src/superclaude/cli/sweep/ledger.py`) never fires today: Orca's Run and Task rows carry no time, so the ledger writes no `last_active_at` and old Runs stay forever. Fix it where the ledger is built (`build_ledger`, same file). The cutoff itself does not change.

For a Run that `decide` keeps and that got no `last_active_at` from Orca's times:

- Fetch its worker rows (`_fetch_workers`) if the build has not fetched them already. `decide` still receives only the rows it receives today, so no Run gains or loses a reason.
- Store `state`, a fingerprint of its Task ids and statuses and its Dispatch ids, states and outcomes (liveness is left out, it flips on its own).
- Liveness and outcome are top-level `liveness` and `outcome` on a concise worker row, `projection.liveness.verdict` and `projection.outcome` on a full row; a row without an outcome is not running (R2:R2).
- A worker that is live (liveness `live` and outcome `in_progress`): `last_active_at` is the build time. The entry records `live_workers: true` when a worker is running: outcome `in_progress` and liveness not `exited` (R2:B4).
- The next two rules use a previous entry only when it has a `state` and a readable `last_active_at`; without them it is first sight (R2:B3).
- Else the previous ledger entry has the same `state`: keep its `last_active_at`.
- Else the previous entry has a different `state`: the build time, because something changed.
- Else the previous ledger was built with this rule and has no entry for the Run: the build time. Every build writes a top-level `dating: 1` to mark this (R2:B2).
- Else (first sight): one `worker-show --json --full` of the newest Dispatch (the first row) and the later of `dispatchedAt` and `completedAt`, whichever exists. With no Dispatch, a failed call or no readable time, use the build time.

A failed `worker-list` among those this task adds does not abort the build: the Run keeps Orca's date, else the previous entry's `last_active_at` and `state`, else gets the build time (R2:R3).

Also check a Run that `decide` keeps whose Orca time is older than the cutoff: fetch its worker rows too, without passing them to `decide`, and apply only the rule above for live and running workers (R2:Q1).

Add that `worker-show` form to `RUN_LEDGER_ORCA` (`src/superclaude/cli/sweep/module.py`), with a `<dispatch>` placeholder that matches `DISPATCH_ID_RE`; keep the two-name import limit of `ledger.py` on `probes`. Only the two times of that reply are kept.

Acceptance criteria:
- Tests in `tests/run_ledger/` with a fake Orca that sends no times cover: first sight of a Run whose newest Dispatch is 10 days old (dated 10 days back, left out by `entry_recent`); a second build with no change (same date, no `worker-show`); a changed Task or worker (dated now); a live worker in an old Run (dated now, R2:B4); a failed `worker-show` (kept); a newest Dispatch with `dispatchedAt` only; a Run missing from a marked previous ledger, dated now (R2:B2); a previous ledger without `state`, dated as first sight (R2:B3); a live worker read from `tests/sweep/fixtures/live-worker-list-concise.json` (R2:R2); a failed added `worker-list`, build succeeds (R2:R3); an old Orca time with a live worker, dated now (R2:Q1). The first case fails before the change.
- `test_workers_not_fetched_for_runs_already_in` is updated to the Runs now fetched (R2:Q1); it and the other tests of `tests/run_ledger/` and `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_callsite_static.py`, `tests/engine/test_callsite_inventory.py` pass.
- `docs/user-guide/run-ledger.md` says how a Run without Orca times is dated, and that a Run left out this way drops its open blocked questions and frozen-plan marks from the report and that sessions in still existing worktrees can return as rows built from their logs. `docs/developer-guide/sweep-engine.md` names the dating rule where it describes the cutoff.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/ledger.py:660

## Task 2: Read the Runs that matter first and keep time for the transcripts

Depends on: Task 1

In `src/superclaude/cli/sweep/commands.py` (`_build_context`), keep every in-scope Run whose objective starts with `COORD-` even when the cutoff would leave it out (R2:R4), and order the ledger Runs: the coordinator Run first (objective `COORD-<main checkout folder name>`, matched so that a longer name does not count), then entries with `live_workers`, then by `last_active_at` newest first, an entry without one counting as newest. In `src/superclaude/cli/sweep/probes.py`, start the `worker-show` calls of running workers (as Task 1 defines them, R2:B4) first (the returned row order does not change), and give `Budget` a `reserve_s` (default 0, the sweep command uses 25) below which no further `worker-show` of a worker that is not running is started, so the transcript and worktree reads keep time. Below it the command also starts no further `worker-list` or `task-list` call for a ledger Run that is not the coordinator Run and has no `live_workers` (`_build_context` passes the exempt Run ids on `SweepContext`, in a field with a default); a Run not yet tied to the project stays unnamed (R2:P2). A call the reserve skips gets an `unscanned` row with the reason from `budget.budget_reason()` (R2:R1).

Acceptance criteria:
- A test in `tests/sweep/` builds a ledger with 15 Runs dated 10 days ago, the coordinator Run and one old Run with a running worker, with a fake clock on which each Orca call and each git call (R2:P2) costs time: the sweep stays inside the `Budget` total, the coordinator Run is read first, the transcripts are read and the running worker is listed. A second case with 15 recent Runs shows the transcripts are still read because of the reserve. It fails before the change. Skipped calls show as `unscanned` with the budget reason (R2:R1), and a `COORD-` Run under another name is still kept (R2:R4).
- A `Budget` built without `reserve_s` behaves as before; `--run`, a bound Run and the engine module (`src/superclaude/cli/sweep/module.py`) keep working; `tests/sweep/test_ledger_input.py` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/commands.py:558

## Task 3: Count a stopped Dispatch as ended

In `src/superclaude/cli/sweep/classify.py`, make `_settled` also accept the Orca outcome `stopped`, keep `_SETTLED_OUTCOMES` for contract `worker_status` words, and make `_kept_conflict` return False for a stopped row.

Acceptance criteria:
- A row with outcome `stopped`, liveness `exited` and unreadable fenced evidence has lifecycle `settled`, and `observe` (`src/superclaude/cli/coord_watch/observation.py`) reads that payload as complete. The test fails before the change.
- A row whose exit is only claimed (liveness `exited`, outcome `in_progress`) stays `running` and unread as today.
- A stopped row with a kept `blocked` contract copy stays `waiting on a person`.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:138

## Phase 2: A finished turn is seen at once

## Task 4: Record from the session log that a turn ended with nothing pending

In `src/superclaude/cli/sweep/probes.py` (`_tail_from_bytes`, `_transcript`), set a new `TranscriptTail.turn_ended_ts` (`src/superclaude/cli/sweep/models.py`) to the time of the last assistant record only when all of this holds:

- the last non-sidechain `user` or `assistant` record is an assistant record with `stop_reason` `end_turn`;
- no later `turn_duration` record has `pendingBackgroundAgentCount` above 0;
- every job that was started has ended. Started: a tool result with `backgroundTaskId`; with status `async_launched` or `teammate_spawned`; with `resumedAgentId`; any `Monitor` task. Ended: a task notification that carries a `status`, or the monitor-expired notice, read from a `user` record, a `queue-operation` record or a `queued_command` attachment; or a `TaskStop` call whose result is a success or an error saying the task is not running (R2:Q2). A resume makes the id pending again;
- the log holds no `ScheduleWakeup` or `CronCreate` call, no `scheduled_task_fire` record and no shell call that runs `worker-start`.

When the read was cut and the rest qualifies and the turn ended less than 45 minutes ago, read the skipped part line by line for the same start and end markers, and for the wakeup, cron, fired scheduled task and `worker-start` records of the last bullet (R2:P1); if the time budget ends first or the file cannot be read, the value is None. A `shortcut:` comment names the limit that a team-member helper sends no end notice, so such a session is never shown early.

Acceptance criteria:
- Tests in `tests/sweep/` cover: an ended turn; a turn in a tool call; a later user record; a pending and then finished shell job; a pending background agent; a resumed agent; a persistent and a non-persistent monitor, with an ordinary monitor event not ending it; a stopped job; each of the three notification record forms; a scheduled wakeup; a fired scheduled task; a `worker-start` call; a positive `pendingBackgroundAgentCount`; a job started before the cut of a cut read; a rejected `TaskStop` (R2:Q2); a cron and a `worker-start` before the cut (R2:P1).
- Existing `TranscriptTail` users keep working (the field has a default).
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1079

## Task 5: Show a live worker whose turn ended as live but silent at once

Depends on: Task 4

In `src/superclaude/cli/sweep/classify.py`, carry the value to `SessionRow` (`models.py`) and let `_rule_silent` match without the 45 minute wait when the turn ended, no helper log is newer than that time, and the row is either a live worker whose Dispatch is not settled, or meets the existing `resumed` condition unchanged (reply more than 60 seconds after the close and inside the window). The evidence says the turn ended and when. The class stays `live but silent`, so the change watcher announces it after its usual confirmation.

Covers: REQ-1699001

Acceptance criteria:
- Tests in `tests/sweep/test_classify.py`: a live `in_progress` worker that replied a minute ago and ended its turn is `live but silent`; with a newer helper log or no ended turn it stays `working`; a settled worker whose turn ended 5 seconds after the close is classed as before; a row with no Orca row is classed as before. The first case fails before the change.
- `test_which_settled_rows_are_silent` passes unchanged: a quiet worker with a live terminal and a settled Dispatch is told apart from an old finished session in the report.
- `progress_of` gives `quiet` for the row. `docs/user-guide/orchestrator-mode.md`, `docs/user-guide/commands.md` and `src/superclaude/commands/sweep.md` state the new rule beside the 45 minute rule, and `make sync-dev` has been run.
- The closing note of the pull request says that a settled worker with no reply after the close stays `could not determine`.
- Start state: none, launch path unchanged: src/superclaude/commands/sweep.md:16

## Phase 3: Ages and watcher records

## Task 6: Measure report ages from the end of the scan

In `src/superclaude/cli/sweep/report.py`, `_wait_age_s` and `_open_asks` subtract from `max(ctx.now, result.collected_end)`, as `classify_all` does.

Covers: REQ-1699002

Acceptance criteria:
- A test in `tests/sweep/test_report.py` with a waiting row and an open question stamped after the scan started and before it ended shows an age of 0 or more for both, not unknown. It fails before the change and passes after it.
- Callers of the two functions (`_waiting_a`, `_asks`, `to_json`) pass the needed value.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/report.py:206

## Task 7: Keep silently recorded rows when an older event is accepted

In `src/superclaude/cli/coord_watch/pending.py` (`_accept` with `carry=True`), a row in both the slot's snapshot and the live baseline that the slot's changes do not name takes the live baseline record, but an unmarked snapshot record (no hold or join) is never replaced by a held or joined one (B1); every other row keeps the existing rule.

Covers: REQ-1699003

Acceptance criteria:
- A test in `tests/coord_watch/test_pending.py` reproduces the loss first: a silent worker, an unsent event about another row, the worker replies and is recorded without a wake, the older event is accepted, the worker goes silent again and is announced again. If it cannot be reproduced, no code changes and the closing note says why.
- The existing tests of `tests/coord_watch/test_pending.py` and `tests/coord_watch/test_changes.py` (B1) pass (holds, late joins, removals and kept results).
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/pending.py:254

## Phase 4: Test, comment and design document

## Task 8: Accept a busy lock from the writer in the half-rewritten file test

In `tests/observe/test_sweepfile.py`, `test_readers_never_accept_a_half_rewritten_file`, accept the writer reason `latest.json is locked` (`src/superclaude/cli/sweep/commands.py`), keep failing on every other reason and require at least one write to succeed.

Covers: REQ-1699005

Acceptance criteria:
- The writer side allows only that one reason and asserts that at least one write returned no reason; the reader assertions are unchanged.
- The test passes when run repeatedly.

## Task 9: Correct the inbox comments of the watcher

In `src/superclaude/cli/coord_watch/changes.py`, the module docstring and the comment in `detect` say a message missing from the inbox was read; say it was read or dropped past the newest 200 rows (`src/superclaude/cli/sweep/inbox_source.py`).

Acceptance criteria:
- Both places name both causes; no code line changes.

## Task 10: Mark the orchestrator design document as historical

At the top of `docs/designs/orchestrator-mode.md`, say it is the Phase 1 design of 2026-11-08 kept as history, and point to `docs/user-guide/orchestrator-mode.md` for the current classes and rules.

Covers: REQ-1699004

Acceptance criteria:
- The note is above the first section of the document and names it historical; nothing else in the document changes.
