---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-034636
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Detect agent sessions hung in a model request retry and report them; build the Escape sender only after the owner's three answers

Source: ./source.md
Goal: The timed sweep marks every session that fixed log evidence shows is hung in a model request retry, the coordinator is woken once per incident, for every row the change watcher reads in full (M-03), and not again while it is unchanged, and nothing is typed or interrupted. The rule change, the sender that presses Escape and types one fixed resume prompt, and the supervised live proof are written here in full but are built only after the owner's three answers arrive.

## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-021416`, which failed its first review. The section "Review of the first plan" in `./source.md` lists what had to be fixed.
- Three owner decisions gate Phase 3 and Phase 4. Each was sent to the coordinator as an ask on 2026-12-25 and none is assumed. The Escape decision (ask msg_53ffa365d45b): may a program press Escape in a busy session. The person-started decision (ask msg_006d63827b79): are sessions a person started, coordinators included, acted on or only reported. The sender decision (ask msg_cd90e362cfa9): does an engine job or a coordinator session send the Escape and the resume prompt. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Stop-and-ask rule: the owner's answers are recorded in `./artifacts/owner-decisions.md`, one line per decision, each quoting the owner's reply word for word with its message id and date. A recommendation of the Decide tool or of the coordinator is not an answer and is never written there. A task whose `Gate:` line names a decision is not started while that line is absent: the executor ends its message with an ask block for that decision, builds nothing that depends on it and edits no file that task names. Tasks 1 to 4 have no gate and are built first.
- An answer of no to the Escape decision means Tasks 5 to 9 are not built. Each of them then writes the one line `not built: the owner answered no to the Escape decision` to its own `./artifacts/t<N>-not-built.md` and changes no other file.
- Until the owner answers, sessions a person started, coordinators, and hung helpers (subagents) are report only. Tasks 1 to 4 never type, never interrupt, and change no line of `src/superclaude/core/WORKER-CONTRACT.md`, of `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or of `src/superclaude/commands/coordinator.md`.
- Detection is read-only and lives in the existing sweep job. It adds no engine job, no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs and terminal text are untrusted. Detection reads only fixed fields of a record (`type`, `subtype`, `timestamp`, `retryAttempt`, `maxRetries`, `retryInMs`, and `message.model` of an assistant record). The sender types only the fixed resume prompt written in the worker contract, never text taken from a log or a terminal.
- Words used below. A retry record is a log record with `type` `system`, `subtype` `api_error` and integer `retryAttempt`, `maxRetries` and `retryInMs`. A run of retries is the retry records after the newest record that ends a run. A record ends a run when its `type` is `assistant` or `user`, whatever it holds: a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge. A reply is an assistant record whose `message.model` is not `<synthetic>`. An incident is the stretch of one session, from one reply to the next, in which a run of retries was marked; for the attempt limit it is named by the session id, and a new incident begins only after a reply newer than the last attempt (M-05).
- The executor's launch guard may refuse to start a Claude Code process or to type into a terminal. Where a task needs either, the executor does not work around the refusal: it asks the coordinator to run the one named command and records the result it gets back.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.

## Phase 1: Evidence of a hung retry

## Task 1: Build a hang reproduction harness and keep its captures as fixtures

Add `tests/skills/api_retry_hang_harness.py` and the fixture folder `tests/skills/fixtures/api_retry_hang/` with a `PROVENANCE.md`, following the layout of `tests/skills/fixtures/api_error_halt/PROVENANCE.md`. The harness starts a local scripted gateway with a dummy credential (no model is called and nothing is paid) and one throwaway interactive Claude Code session in a pseudo-terminal that the harness itself owns. The session belongs to the harness and to no agent or person, so none of the three owner decisions applies to it.

The gateway has three behaviours and a control file that switches between them while it runs: `error` (every request gets a retryable server error), `silent` (the request is accepted and never answered) and `answer` (every request gets one short fixed valid answer). A fourth, `tool_request`, returns one fixed valid answer holding one tool call: a shell command that needs permission, or the question tool, as a word in the control file chooses (M-10). The harness runs two hang scenarios, one starting in `error` and one starting in `silent`. In each it saves the session log and the raw terminal bytes at these marks: before the request; during the hang; after one Escape byte (a second one only when the first leaves the session busy, sent after the settle time below); after the control file is switched to `answer` and the fixed resume prompt is typed. The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all, and the harness writes down how many seconds each attempt stayed silent and the type and subtype of the record that ended the silence. It calls a number a request timeout only when that record is a retry record (M-01). A further gateway behaviour `slow` (a valid answer sent in small pieces over 20 minutes) is run in a third scenario, one `error` answer and then `slow` (M-01). The harness also writes down how long after an Escape the terminal bytes stop changing (the settle time used by Task 8).

This is the one small real test the coordinator asked for before the build. If the launch guard refuses to start the process, the executor asks the coordinator to run `uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang` and waits for the captures; Tasks 2 and 3 do not start without them.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the two hang scenarios, one session log and the terminal captures of the four marks, and `PROVENANCE.md` names the CLI version, the date, the flags and which file is which.
- `./artifacts/t1-escape-reaction.md` states for each scenario, from the captures and not from expectation: which record types and subtypes the log gained during the hang (field names only), the seconds each attempt stayed silent or the words `no retry record`, for the `slow` scenario the longest stretch without an assistant or user record during the healthy reply (when that is 900 seconds or more the mark cannot tell a slow healthy reply from a hang, the file and the sweep report section say so, and Tasks 5 to 9 are not built) (M-01), whether the capture reaches the mark under the test of Task 3 (M-02), whether Escape returned the session to an empty prompt, how many Escapes that took, the settle time, and whether the session answered the resume prompt after the switch to `answer`.
- A unit test of the gateway shows the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, and that `tool_request` returns each of the two tool calls (M-10).
- If a scenario writes no record during the hang, the file says so in one sentence; Task 3 then treats that kind of hang as not detectable from the log and the sweep report says so.
- If Escape does not return the session to a prompt in either scenario, the file says so, the result is reported to the coordinator as a finding, and Tasks 5 to 9 are not built whatever the owner answers.
- When neither the executor nor the coordinator could run the harness, the file's first line is `not run` with the refusal text, and no later task is started.

## Phase 2: Read-only detection inside the sweep

## Task 2: Read retry evidence from session logs and helper logs

Depends on: Task 1

Covers: REQ-1264001, REQ-1264005

In `src/superclaude/cli/sweep/models.py` add a frozen dataclass `RetryEvidence` (timestamp of the first and of the newest retry record of the current run, the count, and the newest record's `retryAttempt`, `maxRetries` and `retryInMs`) and two fields with defaults on `TranscriptTail`: `retry` (None when the log's current run is empty) and `helper_retry` (a tuple, one `RetryEvidence` per helper log whose current run is not empty), plus `last_real_reply_at` (timestamp of the newest reply, None when the tail holds none) (M-05). In `_tail_from_bytes` (`src/superclaude/cli/sweep/probes.py:1282`) fill `retry` in the pass that already walks the records, with the run rule of the Constraints: any later record of type `assistant` or `user` empties the run. This is a rule of its own and does not call `_is_human_reply` of `src/superclaude/cli/sweep/asks.py`, which ignores interrupt notices and nudges. No error text is read or stored.

For helper logs, only helper logs modified inside the sweep's own window (the `window` value the sweep report already prints) are candidates; older ones are outside the scan and are neither read nor counted. Candidates are the `agent-*.jsonl` files directly in `subagents/` and in each folder `subagents/workflows/<name>/` (one fixed level, never following a symlink), listed by a new function beside `_helper_logs` (`probes.py:1408`), whose existing callers stay unchanged; a listing that fails (returns None) lists `helper logs` as unscanned with the reason `listing failed` (M-16). Of the candidates, the 20 most recently modified are read (ties broken by file name, ascending), each at most its last 64 KiB, inside the sweep's existing Budget, never following a symlink. Candidates beyond the 20, and candidates the Budget did not reach, are counted, and when the count is above zero the sweep result lists the source `helper logs` as unscanned with the count through the existing `SourceCoverage` list, so incomplete discovery shows in the report and is never counted as coverage. Sessions with no Orca worker record (sessions a person started and coordinators) are read the same way; this task changes no discovery rule and no allowlist.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` parses the Task 1 capture of the `error` scenario taken during the hang and gets a `RetryEvidence` whose count, timestamps and three numbers equal the records in the file; the ended-turn log `tests/skills/fixtures/api_error_halt/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl` (whose last record is the `<synthetic>` assistant notice) and the failover log in the same folder both give `retry` None.
- One named test each shows the run is emptied by: a reply, a `<synthetic>` assistant notice, a tool result, an interrupt notice, a typed `continue`; and that a record with a non-integer retry number is not a retry record. A test shows `last_real_reply_at` skips a `<synthetic>` notice and is None without a reply (M-05).
- A test with 21 candidate helper logs shows which 20 are read (the newest by modification time), that the result lists `helper logs` as unscanned with count 1, and that a helper log older than the window is neither read nor counted. One test each covers a log in a workflow folder and a failed listing (M-16).
- The single call site of `_tail_from_bytes` (`probes.py:1483`) and every existing construction of `TranscriptTail` still work unchanged; `tests/sweep/test_transcript_backward.py`, `tests/sweep/test_turn_end.py`, `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` pass without edits.
- `ALLOWED_ORCA` and `ALLOWED_GIT` in `probes.py` are byte-identical to their state before this task.

## Task 3: Mark hung-retry rows, publish the mark as a compared field, and wake once

Depends on: Task 2

Covers: REQ-1264001, REQ-1264003, REQ-1264005, REQ-1264006

In `src/superclaude/cli/sweep/classify.py` add one pure function that decides the retry state of a row from fixed rules, with every threshold a named constant, and a field `retry` with default `none` on `SessionRow` (`src/superclaude/cli/sweep/models.py`, filled at the two row constructions `classify.py:1254` and `:1293`). The values are `none`, `hung` and `helper_hung`.

A log is hung in retry at scan time when all of these hold. Its current run of retries is not empty. The scan time minus the timestamp of the run's first retry record is at least `RETRY_RUN_AGE_S` (900 seconds), whether or not further retry records arrived (M-01). Two limits: a hang with no retry record before it is not detected, and a healthy reply that writes no record for 15 minutes after a retry would be marked; sending to real sessions stays off (the switch file never holds `all`) while the upper bound of a healthy request is unknown (M-01). The row has no open ask and no person or permission prompt (`waiting_kind` is None), and its lifecycle is not settled. A row whose own log is hung gets `hung`; otherwise a row with at least one hung helper log gets `helper_hung`. A helper log counts only when the parent's own log holds no record newer than that helper's newest retry record; a parent that wrote since has moved on (M-17). Two limits (M-17): a background helper that hangs while its parent keeps working is not marked, and a second hung helper under a row already `helper_hung` causes no second wake; the report section lists every hung helper log by file name. An ended turn is never marked, because its assistant notice empties the run.

The row keeps its class and rule; no class is added to `CLASSES` and no note is added. In `src/superclaude/cli/sweep/report.py` publish the value as `rows[].detail.dimensions.retry` beside `progress`, and add a short report section that lists the marked rows with the evidence numbers and the age of the newest retry record, plus the sentence that a hang that writes no log record is not detected when Task 1 found such a scenario. The age is printed in the report text only, never in the JSON, so an unchanged incident leaves the value unchanged from scan to scan. Add the path `rows[].detail.dimensions.retry` to `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py:50`; `QUIET_FINGERPRINT_FIELDS` follows from it.

The change watcher compares a fixed field list that holds no notes, so the mark must be one of its fields. In `src/superclaude/cli/coord_watch/observation.py` add `retry: str = "none"` to `Row`, read it where `progress` is read, add `"retry"` to `FINGERPRINT_FIELDS` (line 106) and to `Row.fields()` (line 157), and make `_stored` (line 514) return `none` for a stored record that has no `retry` key, the same way it treats `progress`. A baseline written before this change therefore differs from no unmarked row. `src/superclaude/cli/coord_watch/changes.py` is not edited. A row with a note the watcher lists as unread (today every row whose `person_started` is True carries the "origin not proved" note, `src/superclaude/cli/sweep/classify.py:1084-1085`) is shown in the report section only and wakes nobody; the section prints how many marked rows are in that state (M-03).

Acceptance criteria:
- `tests/sweep/test_api_retry.py` has one named case each for: a confirmed hang (`hung`); run age under 900 seconds (`none`); run age of 900 seconds or more with retry records still arriving (`hung`); the same age with no further record (`hung`); at least one `hung` case that parses a Task 1 capture, not made-up timestamps (M-01); retries that ended in a reply (`none`); an ended turn on an API error (`none`); a failover in flight with no retry record (`none`); a run emptied by an interrupt notice or a typed `continue` (`none`); an open ask, or a person or permission prompt (`none`); a settled row (`none`); a worker row, a person-started row and a row whose `person_started` is unknown (all `hung` on the same evidence); a hung helper under a healthy parent (`helper_hung`); a dead helper under a parent that moved on (`none`) and two hung helpers, both listed in the report section (M-17); unrelated bookkeeping records after the newest retry record (still `hung`, they do not end the run).
- `tests/coord_watch/test_observation.py` gains cases showing `retry` is read from the sweep payload, is in `fields()`, and that `diff_fields` of a stored record without a `retry` key against a row with `retry` `none` is empty.
- `tests/coord_watch/test_changes.py` gains a case where `retry` goes from `none` to `hung` on a row in two observations at least `HYSTERESIS_S` apart and exactly one change is produced, a case where it stays `hung` in later observations and no change is produced, and one case whose payload comes from `classify_all` and `report.to_json`: a worker row that becomes `hung` gives exactly one change, and a row with `person_started` True that becomes `hung` appears in the report section and gives no change (M-03).
- `tests/sweep/test_quiet_publication.py` gains a case where two scans of an unchanged incident, taken minutes apart, have the same fingerprint, so the second publishes no new report pair; `tests/sweep/test_watch_contract.py` pins the new path against `report.to_json`.
- `tests/sweep/test_classify.py` and `tests/sweep/test_report.py` pass; the nine classes are unchanged.
- A test asserts that a scan with a marked row starts no process beyond those of the same scan unmarked (the fake runner records the same calls), and writes only the sweep's own report and state files.
- `./artifacts/t3-sweep-duration.md` records the sweep job's `duration_s` values found in the engine state on this host before the change (or the words `no engine state on this host`), and the result of a test that scans a fixture of 30 sessions with 20 helper logs each inside the sweep's existing time limit.

## Task 4: Describe the report-only mark in the sweep command and the engine guide

Depends on: Task 3

Covers: REQ-1264005

In `src/superclaude/commands/sweep.md` add two sentences: what the value `hung` or `helper_hung` of a row's retry state means, and that it is a request to look, never proof of a stall and never permission to type, interrupt, restart or settle. Run `make sync-dev`. In `docs/developer-guide/sweep-engine.md` add the retry state to the description of what the sweep job publishes and of what the change watcher compares. This task edits no rule file: the worker contract, the coordinator skill and the coordinator command stay byte-identical.

Acceptance criteria:
- `make verify-sync` passes after the `sweep.md` edit, and no file under `.claude/` is staged.
- `git diff --stat` for this task lists none of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md`.
- Every existing test in `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/commands/test_coordinator_command.py` passes without edits.
- Start state: none, reads no runtime id at start: src/superclaude/commands/sweep.md:1

## Phase 3: The rule change and the sender, built only on the owner's answers

## Task 5: Write busy-retry detection and the narrow recovery exception into the rules

Depends on: Task 4

Covers: REQ-1264004

Gate: the Escape decision, the person-started decision and the sender decision are all recorded in `./artifacts/owner-decisions.md`, and the Escape decision is yes. Otherwise this task stops and asks, or is not built, as the Constraints say.

In `src/superclaude/core/WORKER-CONTRACT.md` leave the sentence at line 233 ("The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb") and the whole API-error continuation block, including its Protected sessions bullet at line 237, byte-identical: they govern the ended-turn state. After that block add a paragraph headed `**Busy-retry detection.**` (the sweep marks a session under the fixed test of Task 3; this is a different state from the ended-turn API error; the mark is a request to look) and a block headed `**Busy-retry recovery.**` that states every item below. Add one row for the busy-retry state to the state table directly above the S12 row at line 192, so that S13 stays the last row and directly after S12. The Input veto bullet at line 202 gains the words "except under Busy-retry recovery".

The recovery block states: eligibility is a conjunction, checked again immediately before anything is sent, without the log conditions after the first Escape (M-07) (the fixed test of Task 3 on a fresh read of the log; the newest retry record at most 2 hours old; the terminal handle still paired with the same session id; the terminal shows the Claude Code interface and not a shell; no person or permission prompt; no open ask; no text in the input box; not a helper; no helper of the session with a log modified in the last 10 minutes; the plan is not frozen, no declared wait and no sleeping worker, each refused when unknown (M-06)); which sessions are covered, as the person-started decision says, where a session whose `person_started` value is unknown is treated as person-started, with the matching one-clause exception added to the never-messaged sentence at line 160 only when that decision covers any; one exception (M-08): a session whose id is listed in the switch file is covered whatever the person-started answer is, and only that session; who may send, as the sender decision says; incident identity as in the Constraints; the cap of one recovery attempt per incident (at most two Escape bytes and one resume prompt); the cap is checked and the attempt recorded under one lock before anything is sent, and an unknown send result counts as spent; a new incident needs a reply followed by a new run of retries; a spent incident still hung is reported through the sweep report and the change watcher and nothing more is sent (M-04). It gives the fixed resume prompt as one fenced text line that starts with `[coordinator`, so the sweep does not count it as a person's reply.

The coordinator's rule "Interrupt a worker or answer any of its permission prompts." exists twice and a test requires both lists to match. Change it in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:115` and in `src/superclaude/commands/coordinator.md:52` to the same new sentence, which names the one exception by its contract heading and still forbids answering permission prompts, then run `make sync-dev`.

Acceptance criteria:
- `tests/skills/test_worker_contract.py` gains a test with three parts: the detection paragraph and the recovery block hold every item listed above; the API-error continuation block is byte-identical to its text before this plan (compared with a stored hash of the block); the pinned sentence at `tests/skills/test_worker_contract.py:547` is unchanged. The existing S13 placement check (`_check_s13_placement`) passes without edits.
- `tests/skills/test_coordinator_protocol.py` (the pin at line 354) is updated to the new sentence and passes; `tests/commands/test_coordinator_command.py` passes, which proves the skill's and the command's lists still match.
- The block's wording on person-started sessions and on who sends matches the recorded answers; the task's result quotes both answer lines word for word.
- `make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:202

## Task 6: Capture real terminal read samples and write the rule for reading them

Depends on: Task 5

Covers: REQ-1264003

Gate: the Escape decision is yes.

The sender will decide from the output of `orca terminal read --terminal <handle> --screen --json`, which Task 1 cannot capture because its session is not in an Orca terminal. This task changes no source file outside `tests/unstick/fixtures/terminal_read/` and `src/superclaude/cli/unstick/screen.py`. The executor asks the coordinator to start one throwaway Claude Code session in a real Orca terminal against the Task 1 gateway and to save the read output, with no key sent, in these states: busy in a retry; at an empty prompt; with text in the input box; at a permission prompt; at a question dialog; after the session program was exited, showing the shell. The session for the permission prompt and question dialog samples runs without any permission bypass, with the gateway in `tool_request` (M-10). The saved files and a `PROVENANCE.md` go to `tests/unstick/fixtures/terminal_read/`.

Add `src/superclaude/cli/unstick/screen.py` with one pure function that maps a read output to exactly one of `busy`, `empty_prompt`, `input_present`, `prompt_or_dialog`, `not_claude`, `unknown`, by fixed text rules written from the samples. Typed text wins: a busy screen with text in the input box is `input_present` (M-09); a seventh sample shows that state (busy in a retry with text typed and not submitted) (M-09). Anything the rules do not match is `unknown`, and `unknown` never allows a key.

Acceptance criteria:
- `tests/unstick/test_screen.py` maps each of the seven saved samples (M-09) to its expected value, maps an empty output and a truncated output to `unknown`, and shows that text inside the conversation area that imitates a prompt does not produce `empty_prompt`.
- `PROVENANCE.md` names the Orca version, the Claude Code version, the date and which file is which state.
- When the coordinator has not supplied the samples, `./artifacts/t6-samples.md` has the first line `not run` with `issue: pending coordinator`, `screen.py` is not written, and Tasks 7 to 9 are not started.

## Task 7: Add the incident record and the eligibility check

Depends on: Task 6

Covers: REQ-1264002, REQ-1264003

Gate: the Escape decision is yes and the person-started decision is recorded.

Add `incidents.py` and `eligibility.py` to the package `src/superclaude/cli/unstick/`; they send nothing. `incidents.py` keeps one JSON state file `unstick/incidents.json`, keyed by session id, under the engine state home of the checkout (the per-checkout home that `root_key` in `src/superclaude/cli/engine/state.py:127` already separates), written with `locked` and `write_atomic` from that module: per incident its identity, evidence timestamps, whether the attempt is spent, `spent_at` (M-04), and the outcome. It offers one call that, under one lock, starts an attempt only when the session has no stored attempt or `last_real_reply_at` is later than the stored `spent_at` (None never renews) (M-05), marks it spent, and returns whether it did; this is the only way an attempt starts. `eligibility.py` takes a marked row and a `stage` and returns either `eligible` with the terminal handle or one named refusal. It reads the session log again through the sweep's own reader, reads the tab map through `read_tab_map` (`src/superclaude/cli/sweep/probes.py:1539`), and takes the terminal state as a value of `screen.py` that the caller read. It also takes the ids listed in the switch file and skips the person-started refusal for a listed id only (M-08). The refusals are: evidence changed; newest retry record older than 2 hours; handle not paired with the same session id; terminal state other than `busy` at the first stage, `empty_prompt` included (M-09); open ask; helper row or `helper_hung`; a helper log of the session modified in the last 10 minutes; session outside the recorded person-started answer (a `person_started` value of unknown counts as person-started); incident already spent; state file unreadable; frozen plan (the row's `policy` is `frozen`, `POLICY_FROZEN` at `src/superclaude/cli/sweep/classify.py:114`); declared wait or sleeping worker `active`; declared wait or sleeping worker `unknown` (M-06). No program can read a declared wait or a sleeping worker today (the declared window is in the coordinator's own heartbeat record, `src/superclaude/core/WORKER-CONTRACT.md:150-152`), so both come from one caller-supplied value `declared_wait` of `none`, `active` or `unknown` (M-06). The eligibility check never marks the incident spent. Stage `first` (before the first Escape) checks everything; stage `after_escape` (before the second Escape and before the resume prompt) checks everything except the hung test on the log, the "evidence changed", "older than 2 hours" and "already spent" refusals, because the sender's own Escape changes them, and it wants the terminal state `busy` for a second Escape and `empty_prompt` for the prompt (M-07).

`unstick` imports from `sweep` and `engine`; nothing in `sweep`, `observe`, `asks` or `coord_watch` imports `unstick`. So that the report at the cap has a channel, `src/superclaude/cli/sweep/probes.py` gains one small read-only function that reads `unstick/incidents.json` by path (bounded size, never following a symlink, any malformed content read as "no incidents") and `classify.py` gives a row the retry state `hung_attempt_spent` in place of `hung` when it meets the hung test and the file holds, for its session id, an attempt whose `spent_at` is later than the session's newest reply, or the tail holds no reply (M-04). That covers both failed outcomes (M-04): after an Escape that did nothing the row changes to `hung_attempt_spent` at the next scan; after an Escape that ended the run and a new hang it goes to `none` and comes back as `hung_attempt_spent`. The change watcher then wakes the coordinator with no later sender call; its reader in `src/superclaude/cli/coord_watch/observation.py` passes any non-empty string of `retry` through unchanged and maps only a missing value to `none` (M-04).

Acceptance criteria:
- `tests/unstick/test_incidents.py` shows: two concurrent calls for one incident start one attempt; a failed write means no attempt; an unknown outcome stays spent after a reload; a corrupted or unknown-version state file means no attempt and is left untouched; a new run of retries after a reply is a new incident; a new run after a `<synthetic>` assistant notice, an interrupt notice or a typed nudge with no reply in between is the same incident for the cap.
- `tests/unstick/test_eligibility.py` has one named case per refusal listed above and one eligible case, shows that the person-started rule follows the recorded answer and that an unknown `person_started` value is refused when the answer is report only, and shows that a failed eligibility check leaves the incident unspent. It shows a listed id with unknown `person_started` is eligible and an unlisted one is refused (M-08).
- `tests/sweep/test_api_retry.py` gains cases for `hung_attempt_spent` (set only with a `spent_at` later than the newest reply) and for a malformed incident file (state stays `hung`), `tests/coord_watch/test_observation.py` shows the reader keeps `hung_attempt_spent` (M-04), and `tests/coord_watch/test_changes.py` gains the case that `hung` to `hung_attempt_spent` produces exactly one change.
- `tests/engine/test_import_boundaries.py` gains the rule that `sweep`, `observe`, `asks` and `coord_watch` do not import `unstick`, and passes; `tests/sweep/test_readonly.py` passes.

## Task 8: Add the sender with its own command list and the entry point the owner chose

Depends on: Task 7

Covers: REQ-1264002, REQ-1264003, REQ-1264006

Gate: all three decisions are recorded and the Escape decision is yes.

Add `src/superclaude/cli/unstick/policy.py` and `sender.py`. The policy allows exactly three Orca shapes and nothing else: `terminal read --terminal <handle> --screen --json`, `terminal send --terminal <handle> --text <the one Escape byte> --json` with no `--enter`, and `terminal send --terminal <handle> --text <the fixed resume prompt> --enter --wait-submit <seconds> --json`; any other text, flag or verb is refused before a process starts.

The switch file `unstick.enabled` in the state home decides which sessions the sender may act on. Absent: none, the sender only records `would send`. Holding session ids, one per line: only those sessions, for a supervised run. Holding the single word `all`: every eligible session; this is written only on the owner's go in chat to turn the sender on, never by a task of this plan.

The sender handles one incident per call, in this order, and stops at the first step that fails. Pick the marked row: the one named on the command line, or for a timed job the eligible row with the oldest first retry record, skipping refused rows so one refused row never starves the others. Check the switch file. Read the terminal and run the eligibility check of Task 7. Start the attempt through the one locked call of `incidents.py`. Send one Escape. Wait the settle time measured in Task 1, then read the terminal. Send a second Escape only when the state is still `busy`, wait and read again. Type the resume prompt only when the state is `empty_prompt`. Run the eligibility check before each of the three sends (M-07). Record the receipts and the outcome. It never resends, and a refused, failed or unknown send ends the attempt as spent. A call for a spent incident starts no process and writes nothing; the report at the cap is the retry state of Task 7 (M-04).

The entry point follows the sender decision. Engine job: add `src/superclaude/cli/unstick/module.py` with a `SPEC` that needs `sweep`, add it last in `MODULES` in `src/superclaude/cli/engine/registry.py`, and update the job list pinned in `tests/engine/test_cli.py` (lines 186 and 649). Its time limit is the longest sender call measured with the Task 1 settle time, rounded up to 5 seconds. Room in the 240 second tick is made by lowering the `coord_watch` limit in `src/superclaude/cli/coord_watch/module.py:150` only when the `duration_s` values of all three existing jobs recorded in the engine state on this host leave that room with a margin of 15 seconds; the measured values go to `./artifacts/t8-job-durations.md`, and when they leave no room the executor stops and asks. Coordinator session: add the command `superclaude unstick send --row <row id>` (registered in `src/superclaude/cli/main.py`) and no engine job; the contract block of Task 5 names it as the only path. The command has a required option `--declared-wait none|active` that the coordinator fills from its heartbeat record; the engine job has no source and passes `unknown` for worker rows, so it only records `would send` for them, and under the engine-job answer the executor reports this to the coordinator as an open point before this task is built (M-06). Update the policy table and the job table in `docs/developer-guide/sweep-engine.md`, and add the switch-on step, which needs the owner's go in chat, to `docs/developer-guide/sweep-engine-runbook.md`.

Acceptance criteria:
- `tests/engine/test_allowlist_unstick.py` accepts the three shapes and rejects: Escape with `--enter`, any other text with or without `--enter`, a resume prompt that does not start with `[coordinator`, `--interrupt`, an `orchestration` verb, and a missing handle; `tests/engine/test_allowlist_isolation.py` shows the sweep, ask and watcher policies are unchanged objects.
- `tests/unstick/test_sender.py`, with a fake runner, shows the order above and that nothing is sent: when the switch file is absent; when it lists other session ids; when the first terminal read is anything but `busy`, `empty_prompt` included (M-09); when eligibility refuses; when the locked call does not start the attempt. It shows the terminal is read before the first Escape, no second Escape when the first returned `empty_prompt`, no prompt when the state is not `empty_prompt`, and no resend after an unknown result. A test changes the handle pairing, declared wait, frozen policy, open ask, helper activity, person-started answer and terminal state, one at a time between two sends, and nothing further is sent (M-07).
- The same file shows the cap sequence for one incident that stays hung: first call sends; the next sweep of the still failing session gives `hung_attempt_spent`; a second call starts no process and writes nothing (M-04). With two marked rows where the older is refused, the newer is handled.
- `tests/engine/test_callsite_inventory.py` and `tests/engine/test_zero_invocation.py` cover the new process starts and pass; for the engine-job answer `tests/engine/test_registry.py`, `tests/engine/test_registry_modules.py` and `tests/engine/test_cli.py` pass with the four-job total at or under 240 seconds.
- `tests/engine/test_runbook.py` passes with the new runbook step.
- Start state: host cron tick or coordinator session as the sender decision says, fresh, no Run bound; id: terminal handle from the tab map entry of the row's session (src/superclaude/cli/sweep/probes.py:1539); lookups: 1; expected: a handle whose session id differs from the row's is refused and nothing is sent; evidence: ./artifacts/t8-start-state.log

## Phase 4: Supervised live proof

## Task 9: Run the shipped sender once, supervised, on a real hung session

Depends on: Task 8

Covers: REQ-1264007

Gate: all three decisions are recorded, the Escape decision is yes, and the owner's go for this one run is quoted in `./artifacts/owner-decisions.md` and says the listed session may be acted on; without those words this task is `not run` (M-08).

This task changes no file outside `./artifacts/`. The coordinator, not the executor, starts one throwaway Claude Code session in a real Orca terminal against the Task 1 gateway so that it hangs in retry, and writes that session's id, and nothing else, into the switch file. Listing the id is the person's explicit choice of this one session, so the sender acts on it whatever the person-started answer is, and on no other session. For the engine-job answer the timed job is left as shipped: with only this id listed it can act on no other session. The gateway behaviour is not `error` by default but the one `./artifacts/t1-escape-reaction.md` names as reaching the mark; when no scenario reached it, this task is `not run` with that reason (M-02). Once the sweep marks the row, the coordinator runs the shipped entry point of Task 8 unchanged, switches the gateway's control file to `answer` after the Escape, and removes the switch file afterwards. The executor asks the coordinator for the run and records what comes back.

Acceptance criteria:
- `./artifacts/t9-live-run.md` holds the exact command, the incident record, the receipts, the terminal state before and after, and one sentence saying whether the session accepted a new instruction after the resume prompt.
- The switch file held only the one session id during the run and is absent after it; the file says who removed it and when.
- When the run has not happened, the file's first line is `not run` with `issue: pending coordinator`, the pull request body says this criterion is not delivered, and the sender stays switched off.
- Start state: coordinator session, same, Run bound; id: terminal handle of the throwaway session from the tab map (src/superclaude/cli/sweep/probes.py:1539); lookups: 1; expected: the session returns to an empty prompt and, with the gateway switched to `answer`, answers the resume prompt; evidence: ./artifacts/t9-live-run.md
