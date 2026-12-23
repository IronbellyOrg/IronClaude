---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-liveFix2Source-20261223-063236
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Judge a worker by its session log, and report a silent live worker

Source: ./source.md
Goal: A session whose log advances reads `working` whatever its Dispatch says, a live one silent past the limit reads `live but silent`, and a progress value reaches those rows.

## Constraints

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

## Phase 1: Pin the live behaviour

## Task 1: Build the fixture from the live rows and write the failing tests

Build `tests/sweep/fixtures/live-20261223/` and `tests/sweep/test_live_fixture.py`. The fields `parse_worker_show` (`src/superclaude/cli/sweep/probes.py`) reads come from the coordinator's `worker-show --json --full` replies in `.dev/issues/1599/live/rows/`, one file per Dispatch named in requirement R7 of `./source.md`. The replies are taken later than the saved sweep, so restore the sweep-time state from `.dev/issues/1599/live/sweep-20261223-053238.json`: `liveness.verdict`, `outcome` and dispatch `status` take the row's values, `agentWait` is null, and a row unsettled at sweep time loses any close time. Record times come from `.dev/issues/1599/live/session-times-20261223-053238.json`, which also holds the pane-moved and coordinator transcript rows. Scrub by the rules of `tests/sweep/fixtures/SOURCES.md` and add the fixture to its file table. The test writes small transcript files with those times, then runs the real parsing, transcript reading, join and `classify_all` with the saved `observed_at` and a collection end 46 seconds later. It makes no Orca call.

Acceptance criteria:
- If any of the ten reply files is missing, the task stops and reports blocked; no reply is written by hand.
- The fixture holds no task text, message text, account name or real home path.
- Both tests assert a literal expected class and progress for every one of the twelve rows, none left out.
- First test: `working` and `advancing` for every row whose Dispatch is unsettled, or has a close time more than 60 seconds before its last reply, and for the two transcript rows. A row meeting neither is asserted as `could not determine` and `unknown`, and listed with both times in `./artifacts/t1-rows.md`.
- Second test, every reply one hour earlier: `live but silent` and `quiet` exactly for an Orca row that is unsettled and `live`, or settled with its last reply more than 60 seconds after the close and that reply inside the window (F-02), or settled, `live` and without a contract. Every other row, both transcript rows included, is `could not determine` and `unknown`.
- Both tests fail on the base commit on class or progress, not on a missing file or import; the failing output is saved to `./artifacts/t1-red.log`.

## Phase 2: Give the classifier correct inputs

## Task 2: Compare record times with the end of collection

Depends on: Task 1

In `classify_all` (`src/superclaude/cli/sweep/classify.py`), compare every record time with the later of `ctx.now` and `inp.collected_end`: the context passed to `classify`, `progress_of` and the transcript-row age fields. `SweepResult.context`, the window and the printed `observed_at` keep `ctx.now`. Both callers (`commands.py` and `sweep/module.py`) go through `classify_all`.

Acceptance criteria:
- A record stamped between collection start and end adds no `timestamp in the future` note and gives a running row a progress value.
- A record stamped after the collection end still adds the note.
- `observed_at` and `window_start` in the JSON report are unchanged; the existing future-time tests in `tests/sweep/` still pass.

## Task 3: Read the last reply time and the helper log times

Add `last_reply_ts` and `helper_ts`, both defaulting to None, to `TranscriptTail` (`src/superclaude/cli/sweep/models.py`). In `probes.py`, `_tail_from_bytes` sets the first from the last record of type `assistant` that has a timestamp and a session id (`src/superclaude/core/WORKER-CONTRACT.md:96`: user, queue and system records do not count). `_transcript` sets the second to the newest modification time of `<project folder>/<session id>/subagents/*.jsonl`, by `stat` only, never following a symlink out of the allowed root and never opening a file. `SessionRow` gets `last_reply`, the later of the two, filled in both row-building branches of `classify_all`. A cut tail (`tail_complete` False) with no such record gives `last_reply` None whatever the helper logs say, so `silent` (Task 5) falls back to the Dispatch start (F-01).

Acceptance criteria:
- A transcript ending in user, queue or system records keeps the earlier assistant time as `last_reply_ts`; one with no assistant record gives None. A test shows a cut tail with none beside a newer helper log gives `last_reply` None (F-01).
- A newer helper log makes `last_reply` newer; a missing, unreadable or symlinked helper folder gives None and no failure.
- `last_activity`, `_exit_contradicted`, the idle and person rules and the ask detection behave as before, and `read_transcript_tail` keeps its signature.

## Phase 3: Classify from the log

## Task 4: Class a replying session as working

Depends on: Task 2
Depends on: Task 3

Widen `_rule_working` in `classify.py` with a second way to match, keeping the rule name `working` and its place before `finished`, so no rule name changes when Orca's verdict flips and the blocked-contract, exit-proof, fenced, waiting-signal and terminal-ask rules keep priority. The new way matches a readable joined transcript whose `last_reply` is at most `QUIET_AFTER_S` old and not later than the comparison time, whatever the Orca outcome and liveness verdict, except: a settled Orca row needs a known `dispatch_ended` and a reply more than `EXIT_CONTRADICTION_MARGIN` after it, and a row with no Orca row needs `person_started` not True. Its evidence names the reply time and the Orca values it did not use, never an age.

In `classify_all`, a row classed by its replies is not forced to `could not determine` by an unreadable contract source, by a transcript that changed while being read but has a usable tail, or by a kept-copy conflict; the notes stay on the row. A doubtful join, a duplicated Dispatch and an unreadable transcript still force it. `progress_of` gives `advancing` for a `working` row with a fresh reply, settled and transcript rows included, and measures the existing unsettled-row path from `last_reply`.

Acceptance criteria:
- Settled rows reading `live`, `exited` and `unverifiable` with a fresh reply after the close read `working` and `advancing`; a reply within 60 seconds of the close, a settled row with no close time and a reply stamped after the collection end do not.
- A replying row with an unreadable contract, a changed-during-read transcript or a kept-copy conflict reads `working` with progress; one with a doubtful join, a duplicated Dispatch or an unreadable transcript reads `could not determine`.
- A session waiting on a person stays waiting; a person's own session stays `person session (active)`; a finished row with no later reply stays `finished`.
- `tests/sweep/test_classify.py` (the exited-but-writing case, the progress cases) is updated to these outcomes.
- The first test of Task 1 passes.

## Task 5: Add the class "live but silent"

Depends on: Task 4

Append `live but silent` last to `CLASSES` (`models.py`) and unpack a ninth name in `classify.py` (lines 50-59; `report.py` picks classes by position, so nothing is inserted earlier). Add rule `silent` after `terminal_ask` and before `working`. It matches an Orca row with a readable joined transcript whose last reply, or the Dispatch start when there is no reply, is older than `QUIET_AFTER_S`, when the Dispatch is unsettled and Orca says `live`, or it is settled and the session replied more than `EXIT_CONTRADICTION_MARGIN` after a known close, with that reply inside the window (F-02), or it is settled, Orca says `live` and the `finished` rule does not match. The same forcing exceptions as in Task 4 apply to its rows. `progress_of` gives `quiet` for them, and its docstring no longer says progress never goes with a class change. In `report.py` add its `NEXT_INSPECTION` entry (no stop, retry, release, merge or remove wording), include these rows in the shift brief and name the class in that section's heading line.

Acceptance criteria:
- A running live worker silent for 46 minutes reads `live but silent` and `quiet`, not `working`; at 44 minutes it reads `working` and `advancing`.
- A settled row whose session kept replying after the close and then went silent reads `live but silent`, also when the close is older than the window and that reply is inside it (F-02); one that stopped replying within 60 seconds and that Orca does not call live does not.
- A finished row proved by its contract with no later reply stays `finished`.
- The class appears in the summary counts, the sessions table and the shift brief, and its evidence holds no age.
- The rule name list and the quiet-versus-fresh case in `tests/sweep/test_classify.py`, `tests/sweep/test_report.py` and the "eight classes" comment in `tests/sweep/test_cli_contract.py` are updated.
- Both tests of Task 1 pass, and `uv run pytest tests/sweep` passes.

## Phase 4: Wake and publish

## Task 6: Make the watcher wake on silence and not on its own session

Depends on: Task 5

In `src/superclaude/cli/coord_watch/changes.py` add `live but silent` to `WAKE_NOW_CLASSES` and update its comment. In `observation.py` give `Row` a `settled` flag that is stored in the baseline and snapshot records but is not a compared field, and correct the comment there that a live worker has no settled outcome. A confirmed change is written to the baseline and snapshot without a wake only when the changed fields are within class, rule and progress, and either the class moves between `working` and `could not determine` on a `transcript:` row or on a row that was settled in the stored record and is settled now, or the class moves from `live but silent` back to `working`.

Acceptance criteria:
- A worker first seen `live but silent` wakes at once; a `working` row that becomes `live but silent` wakes after confirmation.
- A transcript row going working, could not determine, working produces no change; so does an already-settled row.
- A running worker that ends with no readable result in one scan wakes, and so does a running row going `working` to `could not determine`; a change that also moves result, policy, waiting kind or person_started wakes.
- A stored state file written before this change loads, treats its rows as not settled, and produces no change for an unchanged row.
- `uv run pytest tests/coord_watch` passes with a case for each line above.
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
Depends on: Task 7

Change the class count to nine and describe `working` from the log and `live but silent` in `docs/user-guide/orchestrator-mode.md` (lines 65 and 74), `docs/user-guide/commands.md` (lines 910 and 918), `docs/user-guide/flags.md` (line 308) and `src/superclaude/commands/sweep.md` (line 14). In `src/superclaude/core/WORKER-CONTRACT.md` (line 155) say that a wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict. Refresh the local dev copies with `make sync-dev`. Write the limits for the pull request body to `./artifacts/t8-pr-limits.md`.

Acceptance criteria:
- `grep -rnE "(8|eight) classes" docs src/superclaude plugins` prints nothing about the sweep.
- `./artifacts/t8-pr-limits.md` states every limit: a silent session with no Orca row, a doubtful join, or an unsettled row Orca does not call live is not reported silent; a command longer than the limit reads `live but silent`; a follow-up Dispatch in a reused terminal shows on the earlier row; the first scan may announce several silent rows; a silent row that leaves the window wakes once more; a known row (not held) that is unread sends no wake for its change, including a `live but silent` row with an unreadable contract or a transcript changed during the read (F-03); `make check-plugin-mirror` does not exist and was not run.
- The guides state the first of those limits.
- `make verify-sync`, `make lint` and `uv run pytest tests/sweep tests/coord_watch tests/observe` pass, and no `.claude/` file is staged.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:155
