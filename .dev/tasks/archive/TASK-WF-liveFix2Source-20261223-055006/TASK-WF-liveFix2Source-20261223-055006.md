---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-liveFix2Source-20261223-055006
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Judge a worker by its session log, and report a silent live worker

Source: ./source.md
Goal: A session whose log advances reads `working` whatever its Dispatch says, a live one silent past the limit reads `live but silent`, and a progress value reaches those rows.

## Constraints

- Run only `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`. Never run the whole test suite locally; CI runs it.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

## Phase 1: Pin the live behaviour

## Task 1: Build the fixture from the live rows and write the failing tests

Build `tests/sweep/fixtures/live-20261223/` and `tests/sweep/test_live_fixture.py`. The fields `parse_worker_show` (`src/superclaude/cli/sweep/probes.py`) reads come from the coordinator's `worker-show --json --full` replies in `.dev/issues/1599/live/rows/`, one file per Dispatch named in requirement R7 of `./source.md`. Their `liveness.verdict`, `outcome` and dispatch `status` are replaced by the values each row had in `.dev/issues/1599/live/sweep-20261223-053238.json`, because the replies were taken later. Record times come from `.dev/issues/1599/live/session-times-20261223-053238.json`, which also holds the pane-moved and coordinator transcript rows. Scrub by the rules of `tests/sweep/fixtures/SOURCES.md` and add the fixture to its file table. The test writes small transcript files with those times, then runs the real parsing, transcript reading, join and `classify_all` with the saved `observed_at` and a collection end 46 seconds later. It makes no Orca call.

Acceptance criteria:
- If any of the ten reply files is missing, the task stops and reports blocked; no reply is written by hand.
- The fixture holds no task text, message text, account name or real home path.
- The first test asserts `working` with progress `advancing` for every row whose Dispatch is unsettled or whose last reply is more than 60 seconds after the Dispatch close, plus the two transcript rows; any row that fails this condition is listed with both times in `./artifacts/t1-rows.md`.
- The second test moves every reply one hour earlier and asserts `live but silent` with progress `quiet` for rows that are unsettled and live, or settled and either live or replying after the close.
- Both tests fail on the base commit on class or progress, not on a missing file or import; the failing output is saved to `./artifacts/t1-red.log`.

## Phase 2: Give the classifier correct inputs

## Task 2: Compare record times with the end of collection

Depends on: Task 1

In `classify_all` (`src/superclaude/cli/sweep/classify.py`), compare every record time with the later of `ctx.now` and `inp.collected_end`: the context passed to `classify`, `progress_of` and the transcript-row age fields. `SweepResult.context`, the window and the printed `observed_at` keep `ctx.now`. Both callers (`commands.py` and `sweep/module.py`) go through `classify_all`.

Acceptance criteria:
- A record stamped between collection start and end adds no `timestamp in the future` note and gives a running row a progress value.
- A record stamped after the collection end still adds the note.
- `observed_at` and `window_start` in the JSON report are unchanged; the existing tests in `tests/sweep/` for future times still pass.

## Task 3: Read the last reply time and the helper log times

Add `last_reply_ts` and `helper_ts`, both defaulting to None, to `TranscriptTail` (`src/superclaude/cli/sweep/models.py`). In `probes.py`, `_tail_from_bytes` sets the first from the last record of type `assistant` that has a timestamp and a session id (`src/superclaude/core/WORKER-CONTRACT.md:96`: user, queue and system records do not count). `_transcript` sets the second to the newest modification time of `<project folder>/<session id>/subagents/*.jsonl`, by `stat` only, never following a symlink out of the allowed root and never opening a file. `SessionRow` gets `last_reply`, the later of the two, filled in both row-building branches of `classify_all`.

Acceptance criteria:
- A transcript ending in user, queue or system records keeps the earlier assistant time as `last_reply_ts`; one with no assistant record gives None.
- A newer helper log makes `last_reply` newer; a missing, unreadable or symlinked helper folder gives None and no failure.
- `last_activity`, `_exit_contradicted`, the idle and person rules and the ask detection behave as before, and `read_transcript_tail` keeps its signature.

## Phase 3: Classify from the log

## Task 4: Class a replying session as working

Depends on: Task 2
Depends on: Task 3

Add rule `working_log` to `RULES` in `classify.py`, after `working` and before `finished`, so the blocked-contract, exit-proof, fenced, waiting-signal and terminal-ask rules keep priority. It matches a readable joined transcript whose `last_reply` is at most `QUIET_AFTER_S` old, whatever the Orca outcome and liveness verdict, except: a settled Orca row needs a reply more than `EXIT_CONTRADICTION_MARGIN` after `dispatch_ended` when that time is known, and a row with no Orca row needs `person_started` not True. A kept-copy conflict no longer forces a `working_log` row to `could not determine`; forced join doubts still do. The evidence names the reply time and the Orca values it did not use, never an age. `progress_of` gives `advancing` for a `working` row with a fresh reply, settled and transcript rows included, and measures the existing running-row path from `last_reply`. Add the `working_log` entry to `NEXT_INSPECTION` in `report.py` (no stop, retry, release, merge or remove wording).

Acceptance criteria:
- Settled rows reading `live`, `exited` and `unverifiable` with a fresh reply after the close read `working` and `advancing`; a reply within 60 seconds of the close does not.
- A session waiting on a person stays waiting; a person's own session stays `person session (active)`; a finished row with no later reply stays `finished`.
- `tests/sweep/test_classify.py` (the rule name list, the exited-but-writing case, the progress cases) and `tests/sweep/test_report.py` are updated to these outcomes.
- The first test of Task 1 passes.

## Task 5: Add the class "live but silent"

Depends on: Task 4

Append `live but silent` last to `CLASSES` (`models.py`) and unpack a ninth name in `classify.py` (lines 50-59; `report.py` picks classes by position, so nothing is inserted earlier). Add rule `silent` after `terminal_ask` and before `working`. It matches an Orca row with a readable joined transcript whose last reply, or the Dispatch start when there is no reply, is older than `QUIET_AFTER_S`, when the Dispatch is unsettled and Orca says `live`, or it is settled and the session replied more than `EXIT_CONTRADICTION_MARGIN` after the close inside the window, or it is settled, Orca says `live` and the `finished` rule does not match. Its rows are not forced back by a kept-copy conflict. `progress_of` gives `quiet` for them. In `report.py` add its `NEXT_INSPECTION` entry and include these rows in the shift brief list.

Acceptance criteria:
- A running live worker silent for 46 minutes reads `live but silent` and `quiet`, not `working`; at 44 minutes it reads `working` and `advancing`.
- A settled row whose session kept replying after the close and then went silent reads `live but silent`; one that stopped replying within 60 seconds and that Orca does not call live does not.
- A finished row proved by its contract with no later reply stays `finished`.
- The class appears in the summary counts, the sessions table and the shift brief of the report, and its evidence holds no age.
- Both tests of Task 1 pass, and `uv run pytest tests/sweep` passes.

## Phase 4: Wake and publish

## Task 6: Make the watcher wake on silence and not on its own session

Depends on: Task 5

In `src/superclaude/cli/coord_watch/changes.py` add `live but silent` to `WAKE_NOW_CLASSES` and update its comment. A confirmed change is written to the baseline and snapshot without a wake when the row is a `transcript:` row or a settled row and its class moves only between `working` and `could not determine`, or when any row goes from `live but silent` back to `working`. Give `Row` in `observation.py` a `settled` flag that is not in `fields()`, and correct the comment there that a live worker has no settled outcome.

Acceptance criteria:
- A worker first seen `live but silent` wakes at once; a `working` row that becomes `live but silent` wakes after confirmation.
- A transcript row going working, could not determine, working produces no change; a running Orca row going `working` to `could not determine` still wakes; `finished` and waiting changes wake as before.
- A stored state file written before this change loads and produces no change for an unchanged row.
- `uv run pytest tests/coord_watch` passes with new cases for each line above.
- Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/changes.py:77

## Task 7: Publish a report when only progress changes

Depends on: Task 5

Add `rows[].detail.dimensions.progress` to `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`, so the quiet-tick fingerprint sees it.

Acceptance criteria:
- Two scans that differ only in one row's progress are not a quiet tick; two identical scans still are.
- `tests/sweep/test_watch_contract.py` and `tests/sweep/test_quiet_publication.py` pass with that path pinned.

## Phase 5: Say what the classes mean

## Task 8: Update the guides, the command text and the worker contract

Depends on: Task 6

Change "eight classes" to nine and describe `working` from the log and `live but silent` in `docs/user-guide/orchestrator-mode.md` (lines 65 and 74), `docs/user-guide/commands.md` (lines 910 and 918) and `src/superclaude/commands/sweep.md` (line 14). In `src/superclaude/core/WORKER-CONTRACT.md` (line 155) say that a wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict. Refresh the local dev copies with `make sync-dev`.

Acceptance criteria:
- `grep -rn "eight classes" docs src/superclaude plugins` prints nothing.
- `make verify-sync` passes, and no `.claude/` file is staged.
- The text states the limits: a silent session with no Orca row, a doubtful join, and an unsettled row Orca does not call live are not reported silent.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:155
