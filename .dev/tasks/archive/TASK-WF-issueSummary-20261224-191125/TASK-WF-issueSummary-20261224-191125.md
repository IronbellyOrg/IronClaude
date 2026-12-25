---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-191125
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Sweep and change watcher leftovers (issue 1699)

Source: ./source.md
Goal: The sweep stays inside its time limit with many old Runs, a stopped worker no longer keeps the change watcher degraded, a worker whose turn ended shows as waiting at once, and the six small leftovers are closed.

## Constraints

- Do item 7 (Task 1) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.

## Phase 1: The sweep and the watcher cope with old and stopped work

## Task 1: Read only the live workers of an idle ledger Run

In `src/superclaude/cli/sweep/probes.py` (`_orca_reads`, `_read_shows`, `collect`), for a Run that came from the Run ledger and is neither bound nor kept:

- A Run is idle when the newest Dispatch of its worker list (the first row) has a `dispatchedAt` and `completedAt` whose later value is more than `RUN_IDLE_DAYS` (2) days before the sweep's start. Read it with one `worker-show`, only when the Run holds at least one row inside the project that is not live. A failed read or no readable time means not idle. The concise Orca rows of `run-list` and `task-list` carry no time, so task changes cannot be used.
- A row is live when its list row says liveness `live`, or outcome `in_progress` with a liveness other than `exited` (concise rows use top-level `liveness` and `outcome`; full rows `projection.liveness.verdict` and `projection.outcome`).
- An idle Run keeps only its live rows. With none it is left out like an untied ledger Run (no task reads, no rows), and one information source row `orca idle Runs` says how many were left out.
- `worker-show` calls of live rows are started before the others; the order of the returned rows does not change.

In `src/superclaude/cli/sweep/commands.py` (`build_context`), put ledger entries whose `objective` starts with `COORD-` first, and pass their ids, plus those of hook entries added within `RUN_IDLE_DAYS`, in a new `SweepContext.kept_runs` field (`src/superclaude/cli/sweep/models.py`) that is never treated as idle.

Acceptance criteria:
- A test in `tests/sweep/` builds a fake Orca with 15 idle Runs that hold dead workers, one coordinator Run and one idle Run with a live worker, with a fake clock on which each Orca call costs time: the sweep stays inside the `Budget` total, the coordinator Run is read, the transcripts are read and the live worker of the idle Run is listed. The test fails before the change.
- The same test shows that an idle Run with no live worker gets no `task-list` call and no row, and that `orca idle Runs` counts it.
- Bound Runs, `--run` Runs and kept Runs are read as before. `collect` and `_orca_reads` callers (`src/superclaude/cli/sweep/module.py`, `run` in `commands.py`, `src/superclaude/cli/asks/commands.py`) keep working.
- `docs/user-guide/run-ledger.md` states the idle rule next to the 7-day cutoff, including that the rows of dead workers of an idle Run are no longer listed.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/commands.py:567

## Task 2: Count a stopped Dispatch as ended

In `src/superclaude/cli/sweep/classify.py`, make `_settled` also accept the Orca outcome `stopped`. Keep `_SETTLED_OUTCOMES` for contract `worker_status` words, which have no `stopped`.

Acceptance criteria:
- A row with outcome `stopped`, liveness `exited` and unreadable fenced evidence has lifecycle `settled`, and `observe` (`src/superclaude/cli/coord_watch/observation.py`) reads that payload as complete, so it is not counted as unread. A test in `tests/coord_watch/test_observation.py` or `tests/sweep/` shows this and fails before the change.
- A row whose exit is only claimed (liveness `exited`, outcome `in_progress`) stays `running` and unread as today.
- Callers of `_settled` (`_rule_blocked_contract`, `_replying`, `_rule_silent`, `_rule_finished`, `_kept_conflict`, `_rule_fallback`, `_lifecycle`) keep their tests passing.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:138

## Phase 2: A finished turn is seen at once

## Task 3: Record from the session log that a turn ended with nothing pending

In `src/superclaude/cli/sweep/probes.py` (`_tail_from_bytes`), set a new `TranscriptTail.turn_ended_ts` (`src/superclaude/cli/sweep/models.py`) to the time of the last assistant record when all of this holds in the records read:

- the last non-sidechain `user` or `assistant` record is an assistant record with `stop_reason` `end_turn`;
- no later `turn_duration` record has `pendingBackgroundAgentCount` above 0;
- every background job started (tool result with `backgroundTaskId`, with status `async_launched` or `teammate_spawned`, or a persistent `Monitor` task) has a task notification with a `status`, or a `TaskStop`;
- no `ScheduleWakeup` or `CronCreate` call was made.

Otherwise it is None. Known limit, to be written as a `shortcut:` comment: on a cut tail, a job started before the cut is not seen (over half of worker transcripts are larger than 4 MiB, so requiring a whole read would make the rule useless for them).

Acceptance criteria:
- Tests in `tests/sweep/` cover: an ended turn; a turn in a tool call; a later user record; a pending and then finished background shell job; a pending background agent; a pending monitor; a stopped job; a scheduled wakeup; a positive `pendingBackgroundAgentCount`.
- The existing `TranscriptTail` users keep working (the field has a default).
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1079

## Task 4: Show a live worker whose turn ended as live but silent at once

Depends on: Task 3

In `src/superclaude/cli/sweep/classify.py`, carry the field to `SessionRow` (`models.py`) and let `_rule_silent` match without the 45 minute wait when the turn ended, no helper log is newer than that time, and the row is either a live worker whose Dispatch is not settled, or a session that replied after its Dispatch closed. A settled worker with no reply after the close is unchanged. The evidence says the turn ended and at what time. The row keeps the existing class `live but silent`, so the change watcher announces it after its usual confirmation.

Covers: REQ-1699001

Acceptance criteria:
- Tests in `tests/sweep/test_classify.py`: a live `in_progress` worker that replied a minute ago and ended its turn is `live but silent`; the same worker with a pending background job or a newer helper log stays `working`; a settled worker is classed as before; a row with no Orca row is classed as before. The first case fails before the change.
- The existing `test_which_settled_rows_are_silent` passes unchanged: a quiet worker with a live terminal and a settled Dispatch is told apart from an old finished session in the report.
- `progress_of` gives `quiet` for the row, and `docs/user-guide/orchestrator-mode.md` says that an ended turn with nothing pending gives `live but silent` at once.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:417

## Phase 3: Ages and watcher records

## Task 5: Measure report ages from the end of the scan

In `src/superclaude/cli/sweep/report.py`, `_wait_age_s` and `_open_asks` subtract from `max(ctx.now, result.collected_end)`, as `classify_all` does.

Covers: REQ-1699002

Acceptance criteria:
- A test in `tests/sweep/test_report.py` with a waiting row and an open question stamped after the scan started and before it ended shows an age of 0 or more for both, not unknown. It fails before the change and passes after it.
- Callers of the two functions (`_waiting_a`, `_asks`, `to_json`) pass the needed value.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/report.py:206

## Task 6: Keep silently recorded rows when an older event is accepted

In `src/superclaude/cli/coord_watch/pending.py` (`_accept` with `carry=True`), a row that the slot's changes do not name takes the live baseline record; a row that a change names keeps the existing rule.

Covers: REQ-1699003

Acceptance criteria:
- A test in `tests/coord_watch/test_pending.py` reproduces the loss first: a silent worker, an unsent event about another row, the worker replies and is recorded without a wake, the older event is accepted, the worker goes silent again and is announced again. If it cannot be reproduced, no code changes and the closing note says why.
- The existing tests of `tests/coord_watch/test_pending.py` pass (holds, late joins, removals and kept results).
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/pending.py:254

## Phase 4: Test, comment and design document

## Task 7: Accept a busy lock from the writer in the half-rewritten file test

In `tests/observe/test_sweepfile.py`, `test_readers_never_accept_a_half_rewritten_file`, accept the writer reason `latest.json is locked` (`src/superclaude/cli/sweep/commands.py`), keep failing on every other reason and require at least one write to succeed.

Covers: REQ-1699005

Acceptance criteria:
- The writer side allows only that one reason and asserts that at least one write returned no reason; the reader assertions are unchanged.
- The test passes when run repeatedly.

## Task 8: Correct the inbox comments of the watcher

In `src/superclaude/cli/coord_watch/changes.py`, the module docstring and the comment in `detect` say a message missing from the inbox was read; say it was read or dropped past the newest 200 rows (`src/superclaude/cli/sweep/inbox_source.py`).

Acceptance criteria:
- Both places name both causes; no code line changes.

## Task 9: Mark the orchestrator design document as historical

At the top of `docs/designs/orchestrator-mode.md`, say it is the Phase 1 design of 2026-11-08 kept as history, and point to `docs/user-guide/orchestrator-mode.md` for the current classes and rules.

Covers: REQ-1699004

Acceptance criteria:
- The note is above the first section of the document and names it historical; nothing else in the document changes.
