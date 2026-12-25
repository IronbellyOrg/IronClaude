---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planInput2-20261225-063203
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Detect agent sessions stuck in a loop of repeated model requests and report them, read-only

Source: ./source.md
Goal: The timed sweep marks every session whose log shows a loop of repeated model requests with no reply between them, the coordinator is woken once per incident for every row the change watcher reads in full and not again while it is unchanged, and nothing is typed, interrupted or changed in any rule file. No sender is built.

## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements recorded in `./source.md`: attempts of a never-answered request are 305 to 341 seconds apart; over 1277 session logs of this machine the rule below gave 9 marks and 0 false marks, and the same rule without the 420 second conditions gave 34 false marks.
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.

## Phase 1: Evidence of a hung request loop

## Task 1: Carry over the hang test program, its captures and the findings, and check them against the files on disk

The replaced plan already built these files and they are in the working tree: `tests/skills/api_retry_hang_harness.py` (a local scripted gateway with a dummy credential and one throwaway Claude Code session in a pseudo-terminal the program owns), `tests/skills/test_api_retry_hang_harness.py`, and the captures in `tests/skills/fixtures/api_retry_hang/` with `PROVENANCE.md`. The captures are from the second run of that program (2026-12-25, 05:41 to 06:21 UTC, Claude Code 2.1.358, started by the coordinator because the executor's launch guard refuses to start the process). This task does not start that program again and starts no Claude Code process.

In the replaced plan this work was reviewed twice and never passed. The second review, `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/retries/T1/review-2.md`, has six blocking findings (F2.1 to F2.6). The findings file, the program, its test and `PROVENANCE.md` were changed after that review to answer the six, and those changes have not been reviewed. This task therefore claims no earlier pass: its acceptance criteria repeat all six, and the reviewer of this task is given that review file.

Copy three things from the replaced package's archived folder `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/` into `./artifacts/` of this package: `t1-escape-reaction.md` (the findings), `false-mark-count.py` (the read-only count script) and its two outputs `false-mark-count-30d.txt` and `false-mark-count-helpers-3d.txt`. Then check every number and statement of the copied findings file against the capture and result files and the count outputs, and correct the findings file, `PROVENANCE.md`, the program or its test where they disagree with the files on disk. In the copied findings file, replace each mention of a task of the replaced plan by a plain description, so the file reads on its own.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the scenarios `error` and `silent`, the session log at the hang mark, the log after Escape, the final log, the result file and the terminal captures of the four marks, and for `slow` its session log, result file and two terminal captures; `PROVENANCE.md` names the CLI version, the date, the flags, which file is which, and that the captures are from the second run.
- `./artifacts/t1-escape-reaction.md` states for each scenario, with numbers equal to the capture and result files: the record kinds the log gained, the spacing of the request records, whether and after how long the client ended the turn itself, whether Escape returned the session to a prompt and what that prompt held, how many Escapes that took, the settle time, and whether the resume prompt was answered; for `slow` the count of request records and the longest stretch without an assistant or user record.
- The same file states the read-only count with numbers equal to `./artifacts/false-mark-count-30d.txt` and `./artifacts/false-mark-count-helpers-3d.txt`: logs and request records read, marks and false marks under the plain rule, marks under the rule with the 420 second conditions, and what became of each marked loop; and it names the messages in which the findings were reported to the coordinator.
- `uv run pytest tests/skills/test_api_retry_hang_harness.py` passes; its cases show that the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, that `tool_request` returns each of its two tool calls, that the wait for a quiet terminal counts from the call, and that the busy test reads the newest status line of the kept captures.
- Finding F2.1 of the second review: the findings file says that one Escape ended the busy state of the `silent` session, and supports it by the order of the bytes in `silent-3-after-escape.pty` (the redraw after the first Escape no longer offers `esc to interrupt`) and by the two Escape entries of `silent-result.json`; it nowhere says that two were needed.
- Finding F2.2: the program stops sending Escape as soon as the newest status line of the terminal no longer offers `esc to interrupt`, without waiting for a log record (Escape writes none), and a test pins that rule on the kept captures; `PROVENANCE.md` keeps the note that the kept captures were made with the older rule, which always sent a second Escape.
- Finding F2.3: the findings file gives the settle time after Escape for the `error` scenario, equal to `error-result.json`.
- Finding F2.4: the findings file gives 33 gateway requests for `error` before the switch, equal to `error-result.json`, and says how that relates to the 11 logged attempts.
- Finding F2.5: the findings file says the gateway received two requests for every one of the eight logged attempts of `silent` (16 in all), equal to `silent-result.json`.
- Finding F2.6: the findings file's sentence on how long the 34 false marks of the plain rule lasted is equal to `./artifacts/false-mark-count-30d.txt` (32 of 34 lasted 30 minutes or more, 2 less).
- No third hang run is made and no capture file is replaced.
- `./artifacts/false-mark-count.py` opens session logs for reading only and writes to standard output only.
- `./artifacts/t1-capture-scan.md` records the command and result of a search of the fixture folder for credentials and home folder paths (none found, or each hit and what was done), and the line count of each capture file; no capture file has more than 1000 lines.
- The program refuses to start when the given Claude Code path is a launcher script; a test or a recorded run of that refusal is cited.

## Phase 2: Read the evidence inside the sweep

## Task 2: Read the current run of request records from session logs and helper logs

Depends on: Task 1

Covers: REQ-1264001, REQ-1264005

In `src/superclaude/cli/sweep/models.py` add a frozen dataclass `RequestRun` (the log's file name, the timestamp of the first and of the newest request record of the current run, and the count) and two fields with defaults on `TranscriptTail` (`models.py:285`): `request_run` (None when the current run is empty) and `helper_request_runs` (a tuple, one `RequestRun` per helper log whose current run is not empty). In `_tail_from_bytes` (`src/superclaude/cli/sweep/probes.py:1282`) fill `request_run` in the pass that already walks the records, with the run rule of the Constraints. This is a rule of its own and does not call `has_human_reply` or the ask detection, which ignore interrupt notices and nudges. Only the fixed fields named in the Constraints are read. One limit, stated in the report section of Task 3: a run whose first record lies before the bytes the sweep read (a log above `TRANSCRIPT_TAIL`, 4 MiB, is read from its end) looks younger than it is.

For helper logs, only helper logs modified inside the sweep's own window (the `window` value the sweep report already prints) are candidates; older ones are outside the scan and are neither read nor counted. Candidates are the `agent-*.jsonl` files directly in `subagents/` and in each folder `subagents/workflows/<name>/` (one fixed level, never following a symlink), listed by a new function beside `_helper_logs` (`probes.py:1408`), whose existing caller (`probes.py:1485`) stays unchanged; a listing that fails (returns None) lists `helper logs` as unscanned with the reason `listing failed`. Of the candidates, the 20 most recently modified are read (ties broken by file name, ascending), each at most its last 64 KiB, inside the sweep's existing `Budget` (`probes.py:204`), never following a symlink. Candidates beyond the 20, and candidates the Budget did not reach, are counted, and when the count is above zero the sweep result lists the source `helper logs` as unscanned with the count through the existing `SourceCoverage` list (`models.py:433`), so incomplete discovery shows in the report and is never counted as coverage. Sessions with no Orca worker record (sessions a person started and coordinators) are read the same way; this task changes no discovery rule and no allowlist.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` parses `tests/skills/fixtures/api_retry_hang/silent-session.jsonl` and gets a `RequestRun` whose count is 8 and whose first and newest timestamps equal the first and last `api-request` record of the file; `error-session.jsonl` and `slow-session.jsonl` of the same folder both give `request_run` None, because an assistant record follows their last request record.
- One named test each shows the run is emptied by: a reply, a `<synthetic>` assistant notice, a tool result (a `user` record), an interrupt notice, a typed `continue`; that a record with `isSidechain` true does not empty it in a session log; that a request record more than 420 seconds after the one before starts the run anew with count 1; that records of other types between two request records leave the run unchanged; and that a request record without a parseable timestamp is not counted.
- A test with 21 candidate helper logs shows which 20 are read (the newest by modification time), that the result lists `helper logs` as unscanned with count 1, and that a helper log older than the window is neither read nor counted. One test each covers a log in a workflow folder and a failed listing.
- The single call site of `_tail_from_bytes` (`probes.py:1483`) and every existing construction of `TranscriptTail` still work unchanged; `tests/sweep/test_transcript_backward.py`, `tests/sweep/test_turn_end.py`, `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` pass without edits.
- `ALLOWED_ORCA` and `ALLOWED_GIT` in `probes.py` are byte-identical to their state before this task.

## Phase 3: Mark, publish and wake once

## Task 3: Mark rows stuck in a request loop, publish the mark as a compared field, and wake once

Depends on: Task 2

Covers: REQ-1264001, REQ-1264003, REQ-1264005, REQ-1264006

In `src/superclaude/cli/sweep/classify.py` add one pure function that decides the retry state of a row from fixed rules, with every threshold a named constant, and a field `retry` with default `none` on `SessionRow` (`src/superclaude/cli/sweep/models.py:333`, filled at the two row constructions `classify.py:1246` and `:1285`). The values are `none`, `hung` and `helper_hung`.

A log is hung at scan time when all of these hold. Its current run holds at least `REQUEST_RUN_MIN` (2) request records. The scan time minus the timestamp of the run's first record is at least `REQUEST_RUN_AGE_S` (900 seconds). The scan time minus the timestamp of the run's newest record is at most `REQUEST_GAP_MAX_S` (420 seconds), so a session that sat idle after an interrupted request is not marked. The row has no open ask and no person or permission prompt (`waiting_kind` is None), and its lifecycle is not settled. A row whose own log is hung gets `hung`; otherwise a row with at least one hung helper log gets `helper_hung`. A helper log counts only when the parent's own log holds no record newer than that helper's newest request record; a parent that wrote since has moved on. Limits, each printed in the report section: a hang that writes no second request record is not detected (one request that never ends and is never retried); a loop shorter than 900 seconds is never marked; a session that died inside a loop can stay marked for up to 420 seconds after its last record; a background helper that hangs while its parent keeps working is not marked; a second hung helper under a row already `helper_hung` causes no second wake. A turn the client ended itself is never marked, because its assistant notice empties the run. A slow healthy reply is never marked, because it writes one request record.

The row keeps its class and rule; no class is added to `CLASSES` (`models.py:135`) and no note is added. In `src/superclaude/cli/sweep/report.py` publish the value as `rows[].detail.dimensions.retry` beside `progress` (`report.py:941-946`; the rows built at `:981` and `:1015` publish `none`), and add a short report section that lists the marked rows with the count of request records, the age of the first and of the newest one, every hung helper log by file name, the limits above, and this sentence in plain words: on this machine 4 of 9 such loops got a reply by themselves within 24 minutes, so a mark is a request to look and not proof that the session needs help. The ages and the count are printed in the report text only, never in the JSON, so an unchanged incident leaves the published value unchanged from scan to scan. Add the path `rows[].detail.dimensions.retry` to `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py:50`; `QUIET_FINGERPRINT_FIELDS` follows from it.

The change watcher compares a fixed field list that holds no notes, so the mark must be one of its fields. In `src/superclaude/cli/coord_watch/observation.py` add `retry: str = "none"` to `Row`, read it where `progress` is read (`_progress_of`, line 212, and its use at line 236), add `"retry"` to `FINGERPRINT_FIELDS` (line 106) and to `Row.fields()` (line 157), and make `_stored` (line 514) return `none` for a stored record that has no `retry` key, the same way it treats `progress`. A baseline written before this change therefore differs from no unmarked row. `src/superclaude/cli/coord_watch/changes.py` is not edited. A row with a note the watcher lists as unread (today every row whose `person_started` is True carries the "origin not proved" note, `src/superclaude/cli/sweep/classify.py:1084-1085`) is shown in the report section only and wakes nobody; the section prints how many marked rows are in that state.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` has one named case each for: a confirmed loop (`hung`); the `silent` capture of Task 1 scanned 900 seconds or more after its first request record and at most 420 seconds after its newest (`hung`), scanned under 900 seconds after its first (`none`), and scanned more than 420 seconds after its newest (`none`); the `error` and `slow` captures (`none`); two request records hours apart with nothing between them, the false-mark shape of the count (`none`); a single request record of any age (`none`); a loop that ended in a reply and one that ended in the `<synthetic>` notice (`none`); a run emptied by an interrupt notice or a typed `continue` (`none`); an open ask, or a person or permission prompt (`none`); a settled row (`none`); a worker row, a person-started row and a row whose `person_started` is unknown (all `hung` on the same evidence); a hung helper under a silent parent (`helper_hung`); a hung helper under a parent that wrote since (`none`); two hung helpers, both listed in the report section; unrelated bookkeeping records between the request records (still `hung`).
- `tests/coord_watch/test_observation.py` gains cases showing `retry` is read from the sweep payload, is in `fields()`, and that `diff_fields` of a stored record without a `retry` key against a row with `retry` `none` is empty.
- `tests/coord_watch/test_changes.py` gains a case where `retry` goes from `none` to `hung` on a row in two observations at least `HYSTERESIS_S` apart and exactly one change is produced, a case where it stays `hung` in later observations and no change is produced, and one case whose payload comes from `classify_all` and `report.to_json`: a worker row that becomes `hung` gives exactly one change, and a row with `person_started` True that becomes `hung` appears in the report section and gives no change.
- `tests/sweep/test_quiet_publication.py` gains a case where two scans of an unchanged incident, taken minutes apart, have the same fingerprint, so the second publishes no new report pair; `tests/sweep/test_watch_contract.py` pins the new path against `report.to_json`.
- `tests/sweep/test_classify.py` and `tests/sweep/test_report.py` pass; the nine classes are unchanged, and the exact-key pins of the published row in `tests/sweep/test_cli_contract.py` and `tests/sweep/test_report.py` are updated for the one new key `retry` and nothing else.
- A test asserts that a scan with a marked row starts no process beyond those of the same scan unmarked (the fake runner records the same calls), and writes only the sweep's own report and state files.
- `./artifacts/t3-sweep-duration.md` records the sweep job's `duration_s` values found in the engine state on this host before the change (or the words `no engine state on this host`), and the result of a test that scans a fixture of 30 sessions with 20 helper logs each inside the sweep's existing time limit.

## Phase 4: Describe the mark and record what is not built

## Task 4: Describe the report-only mark in the sweep command and the engine guide

Depends on: Task 3

Covers: REQ-1264005

In `src/superclaude/commands/sweep.md` add two sentences: what the value `hung` or `helper_hung` of a row's retry state means (a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log or in a helper's), and that it is a request to look, never proof of a stall and never permission to type, interrupt, restart or settle. Run `make sync-dev`. In `docs/developer-guide/sweep-engine.md` add the retry state to the description of what the sweep job publishes and of what the change watcher compares, with the rule's three numbers (2 records, 900 seconds, 420 seconds) and the note that a change is produced once when the mark appears and once when it clears. This task edits no rule file: the worker contract, the coordinator skill and the coordinator command stay byte-identical.

Acceptance criteria:
- `make verify-sync` passes after the `sweep.md` edit, and no file under `.claude/` is staged.
- `git diff --stat` for this task lists none of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md`.
- Every existing test in `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/commands/test_coordinator_command.py` passes without edits.
- Start state: none, reads no runtime id at start: src/superclaude/commands/sweep.md:1

## Task 5: Record that the sender, the rule exception and the supervised live run are not built

Depends on: Task 4

Covers: REQ-1264002, REQ-1264004, REQ-1264007

This plan delivers none of these three criteria; this task only records that, so that nothing reads as delivered. Write `./artifacts/t5-not-built.md` with one short paragraph for each: pressing Escape and sending a resume prompt with a limit per incident; the narrow exception in the worker contract with its regression test; the supervised live run and the owner's go for switching a sender on. Each paragraph says in its own words what the criterion asks, that nothing of it was built, and the reason: the three owner questions named in the Constraints are unanswered, and the coordinator's order quoted there forbids a sender and a rule change until they are answered. Add what Task 1 found that a later sender plan needs, copied from `./artifacts/t1-escape-reaction.md` with its file references: what one Escape did to the session stuck on a never-answered request, that it wrote no log record, what the input box held afterwards, and what happened to the resume prompt typed after it. This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t5-not-built.md` holds the three paragraphs, each with the words `not built` and the reason, and the Escape facts with the capture file each one was read from.
- The file states that the pull request for this plan refers to the issue and does not close it, because these three criteria are open.
- `git status --short` after this task shows no change outside this package's `./artifacts/` folder that this task made.
