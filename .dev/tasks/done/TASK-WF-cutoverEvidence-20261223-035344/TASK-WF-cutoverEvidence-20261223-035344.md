---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-cutoverEvidence-20261223-035344
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Record the cron cutover of the Sweep Engine as live, and correct the text it leaves stale

Source: ./source.md
Goal: The runbook and the engine guide say what runs on the host now, each live fact with where it came from, and the contract sentence about gone rows matches the code.

## Constraints

- Documents and their tests only. No task changes code under `src/superclaude/cli/`, installs or edits a cron line, sends a message, writes to GitHub or restarts a host.
- Pull request 1596 already landed the WC-16 wording, the Liveness supervision wording and the X-006 correction. Do not rewrite them; Task 3 changes one clause of one sentence.
- Write a host fact only when the executor read it (read-only) or the source's notes file reports it, and say which of the two it is. Keep every older dated row as a record of its date; never turn a report into an observation.
- The existing tests of `tests/engine/test_runbook.py` keep passing: each gate has exactly one row; no line says "since 2026-12-15" or "from 2026-12-15"; and no new text says "stage one installed on" or "stage two installed on" a date other than 2026-12-14 and 2026-12-15.
- Never edit an installed or `.claude/` copy of a core file, and never stage or commit `.claude/` contents.

## Phase 1: Say what runs on the host now

## Task 1: Add the live cutover rows to the runbook results table

Edit `docs/developer-guide/sweep-engine-runbook.md`: the results table (the rows start at line 25) and its intro paragraph at line 19. The facts, their source lines and their two limits are in `./source.md`, sections "Live evidence" and "Readings"; the notes file it calls `notes` is named there.

First repeat the source's readings, all read-only, and write what they print with the time to `./artifacts/t1-host-readings.txt`: `crontab -l` (the line that ticks the IronClaude checkout), `superclaude engine status --root` for that checkout with the binary that crontab line names, the `seeded`, `run` and `sources` keys of the watcher's `watch.json`, whether its `events/` folder exists, and the `gh pr list` and `orca inbox` entries of the newest `latest.json`. Re-read the cited lines of the notes file. Where a reading differs from the source, write what you read.

Row changes:
- A new row whose Gate cell is `Cutover live`, marked "Read on the host, read-only" for what was read and "Reported by the coordinator" for what was not: the engine line as read (no `--module` flag), the three modules' health with its time, the watcher seeded, the binary the line runs today and the one it ran before, that the line has run since 2026-12-21 (reported), and that it supersedes the "still running" and "not seeded" statements of the older dated rows as a statement of the present.
- The `LC4` row keeps its text and gains: the first wake was delivered by a hand tick, not by the cron line; later real `[SWEEP-CHANGE]` wakes were handled (the four cited note lines); those came from the installed release, which does not contain pull request 1596's code; and what the `events/` folder shows of a wake from the merged code. On 2026-12-23 at 03:46Z it held event `873423d889fd6e6d` (10 `class_changed` and 101 `row_gone` lines) and `watch.json` held no pending event and no refusal, which shows the send was accepted; write that the coordinator received it only if the notes file or the coordinator says so.
- The `LC8` row keeps its text and gains the session cron id `7fb6a11c` and its deletion date 2026-12-21, with the note line.
- The `Stage-two line form` row replaces "Default of the plan ... not a reading of the host line" with the reading, and keeps its statements about `asks`, `--module coord_watch` and the unrun ask-send check of issue 1399.
- A new row whose Gate cell is `Inbox source`: on this host the source reads `unscanned` with the error text read, so no `inbox_new` wake can be sent; not fixed by this change.
- The `Wake enabled (G3)` row keeps its dated record; its closing clause, that the table does not record the fix as run on the host, becomes a pointer to the `Cutover live` row.
- The intro paragraph names the readings of this date.

Tests in `tests/engine/test_runbook.py`: add `Cutover live` and `Inbox source` to `CUTOVER_GATES`; widen the date pattern of `test_every_cutover_row_says_its_date_its_source_and_its_status` to accept the date of the readings and add "Read on the host" to its status words; add assertions for the new content of the `Cutover live`, `LC4`, `LC8`, `Stage-two line form` and `Inbox source` rows. Line 19 of the runbook and the `Wake enabled (G3)` row are read by the existing tests; keep those passing.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes, and the new assertions fail against the runbook before the edit; `./artifacts/t1-red-green.md` records both runs.
- Every changed or added row says its date, whether it was read or reported, and its source; no row states a wake from the merged code unless the `events/` folder held one at the time of the reading.
- `./artifacts/t1-host-readings.txt` holds the output behind each "read" statement.

## Task 2: Add the later fact beside "had not seeded" in the engine guide

Depends on: Task 1

In `docs/developer-guide/sweep-engine.md`, lines 7, 9, 156, 164 and 170 say the watcher had not seeded on 2026-12-15. Keep each dated statement and add, in the same paragraph or table cell, that it has since seeded and runs, with the date of the reading and a pointer to the runbook's `Cutover live` row. Line 156 also says the coordinator's own rule stays the live one until a wake is recorded in the runbook: add there that the runbook's `LC4` row records one (reported by the coordinator). Change nothing else in the guide.

Add to `tests/engine/test_runbook.py` one test: every line of the guide that says the watcher had not seeded (or was "not seeded that day") also says it "has since seeded" and names the `Cutover live` row.

Acceptance criteria:
- `uv run pytest tests/engine/test_runbook.py -q` passes, and the new test fails against the guide before the edit; `./artifacts/t2-red-green.md` records both runs.
- `rg -n "has to be re-run|has to be run again|(since|from) 2026-12-15" docs/developer-guide/sweep-engine.md` prints no line.

## Phase 2: Make the sentences match the code

## Task 3: Correct what the contract and the runbook say about rows that are gone

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md` line 175 (the "Change watcher (issue 1347)" paragraph), the clause "when a row changed, appeared or is gone from the sweep" is wrong for two sources: a `pr:` or `inbox:` row that leaves its list is dropped without a wake (`src/superclaude/cli/coord_watch/changes.py`, the branch at line 421 inside `detect`; only other rows become `row_gone` at line 434). Replace the clause with: "when a row changed or appeared, or a worker or session row is gone from the sweep (a pull request or inbox message that leaves its list is not announced)". Change nothing else in the paragraph; its engine status sentence stays as it is.

Line 142 of `docs/developer-guide/sweep-engine-runbook.md` (the seed-input record) says the watcher's ticks report the listed baseline rows as `row_gone`. Add in the same paragraph that a `pr:` or `inbox:` row in that list is dropped without a wake. Keep the words "the first seed itself reads no baseline, it only writes one", which a test reads.

Add that clause as a pin in the `change-watcher` entry of `tests/skills/test_worker_contract.py` (the list that starts at line 405). Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and the new pin fails against the contract before the edit; `./artifacts/t3-red-green.md` records both runs.
- `rg -n "appeared or is gone from the sweep" src docs tests` prints no line.
- The seed-input record paragraph of the runbook says that `pr:` and `inbox:` rows are dropped without a wake.
- `uv run pytest tests/engine/test_runbook.py tests/skills/test_worker_contract.py -q`, `make lint` and `make verify-sync` pass.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:175

## Task 4: Stop saying the engine tick is not scheduled

Review finding F1. The sweep interval sentence in `src/superclaude/core/HOW-WE-WORK.md` (line 429) and in `src/superclaude/commands/sweep.md` (line 22) calls the engine tick "not yet scheduled", and the first also says "nothing starts that tick yet". Reword only that interval-and-tick wording so it is true on any install: the engine still sets the interval and `superclaude engine status` shows it; the tick starts on a timer only where a host cron line was installed; no `superclaude` command installs one; and the coordinator's rule stays as WC-16 writes it. Copy `HOW-WE-WORK.md` byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Add to `tests/skills/test_worker_contract.py` one test that fails on "not yet scheduled" or "nothing starts that tick" in any of those three files. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and the new test fails against the three files before the edit; `./artifacts/t4-red-green.md` records both runs.
- `make lint` and `make verify-sync` pass.
- Start state: none, launch path unchanged: src/superclaude/commands/sweep.md:22
