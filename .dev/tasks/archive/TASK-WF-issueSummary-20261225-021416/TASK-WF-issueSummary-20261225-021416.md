---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-021416
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Detect agent sessions hung in a model request retry, report them, and (only after three owner answers) unstick them with Escape and a resume prompt

Source: ./source.md
Goal: The timed sweep reports every session that fixed evidence shows is hung retrying a model request, with one wake and no repeat for an unchanged incident. A separate sender that presses Escape and types one fixed resume prompt exists only if the owner allows it, ships switched off, and is proven by one supervised live run.

## Constraints

- Three owner decisions gate parts of this plan. Each was sent to the coordinator as an ask on 2026-12-25 and none is assumed. The Escape decision (ask msg_53ffa365d45b): may a program press Escape in a busy session. The person-started decision (ask msg_006d63827b79): are sessions a person started, coordinators included, acted on or only reported. The sender decision (ask msg_cd90e362cfa9): does an engine job or a coordinator session send the Escape and the resume prompt.
- Stop-and-ask rule: the answers are recorded in `./artifacts/owner-decisions.md`, one line per decision, each quoting the reply text, its message id and the date. A task that names a decision as its gate is not started while that line is absent. The executor then ends its message with an ask block for that decision and builds nothing that depends on it. Tasks 1 to 4 depend on none of the three and are built first.
- An answer of no to the Escape decision means Tasks 5 to 8 are not built. Each of them then writes one line `not built: the owner answered no to the Escape decision` to its own `./artifacts/t<N>-not-built.md` and changes no other file.
- Detection is read-only and lives in the existing sweep job. It adds no engine job, no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted text. Detection reads only fixed fields of a record (type, subtype, the retry numbers, the timestamp). The sender types only the fixed resume prompt written in the worker contract, never text taken from a log or a screen.
- The sender is separate code from the detector, is switched off by default, and is switched on only by the owner's go in chat after the supervised live run of Task 8.
- A hung helper (subagent) has no terminal of its own. It is reported on its parent's row and never causes an Escape, because an Escape in the parent would also stop the parent's other helpers. This is the conservative default of this plan, not an owner answer.
- The executor's launch guard may refuse to start a Claude Code process or to type into a terminal. Where a task needs either, the executor does not work around the refusal: it asks the coordinator to run the one named command and records the result it gets back.
- `.dev/tasks/` is always staged. The sweep, engine and contract tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.

## Phase 1: Evidence of a hung retry and of what Escape does to it

## Task 1: Build a hang reproduction harness and keep its captures as fixtures

Add `tests/skills/api_retry_hang_harness.py` and the fixture folder `tests/skills/fixtures/api_retry_hang/` with a `PROVENANCE.md`, following the layout of `tests/skills/fixtures/api_error_halt/PROVENANCE.md`. The harness starts a local scripted gateway with a dummy credential (no model is called and nothing is paid), starts one throwaway interactive Claude Code session in a pseudo-terminal that the harness itself owns, and drives two scripted modes: the gateway answers every request with a retryable server error, and the gateway accepts the request and never answers. For each mode it saves the session log and the raw terminal bytes at four marks: before the request, at least 60 seconds into the hang, after one Escape byte (a second one only when the first leaves the session busy), and after the fixed resume prompt is typed. The session belongs to the harness and to no agent or person, so none of the three owner decisions applies to it.

This is the one small real test the coordinator asked for before the build. If the launch guard refuses to start the process, the executor asks the coordinator to run `uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang` and waits for the captures; Tasks 2, 3, 6, 7 and 8 do not start without them.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the two modes, one session log and the terminal captures of the four marks, and `PROVENANCE.md` names the CLI version, the date, the flags and which file is which.
- `./artifacts/t1-escape-reaction.md` states for each mode, from the captures and not from expectation: which record types and subtypes the log gained during the hang (field names only), whether the screen showed an interrupt indicator, whether Escape returned the session to an empty prompt, how many Escapes that took, and whether the resume prompt was accepted and answered.
- If a mode writes no record during the hang, the file says so in one sentence; Task 2 then treats that mode as not detectable from the log and the report says so.
- If Escape does not return the session to a prompt in either mode, the file says so, Tasks 5 to 8 are not built, and the result is reported to the coordinator as a finding.
- When the harness could not be run by the executor or the coordinator, the file's first line is `not run` with the refusal text, and no task that depends on Task 1 is started.

## Phase 2: Read-only detection inside the sweep

## Task 2: Read retry evidence from session logs and helper logs

Depends on: Task 1

Covers: REQ-1264001, REQ-1264005

In `src/superclaude/cli/sweep/models.py` add a frozen dataclass `RetryEvidence` (time of the first and of the newest retry record of the current run of retries, their count, the newest `retryAttempt`, `maxRetries` and `retryInMs`) and two fields with defaults on `TranscriptTail`: `retry` (None when there is none) and `helper_retry` (a tuple, one entry per helper log that holds a run of retries). In `_tail_from_bytes` (`src/superclaude/cli/sweep/probes.py:1282`) fill `retry` in the same pass that already walks the records: a record counts when `type` is `system` and `subtype` is `api_error` and the three numbers are integers; the run is reset by any later `assistant` record, any human `user` record and any tool result. No error text is read or stored. For helper logs, reuse `_helper_logs` (`probes.py:1408`, already called at `:1485`): read at most the last 64 KiB of each helper log modified in the last 30 minutes, at most 20 per session, inside the sweep's existing Budget, never following a symlink. A helper log that was listed but not read is counted, and the count is published as an unscanned source named `helper logs` through the existing `SourceCoverage` list, so incomplete discovery shows in the report and is never counted as coverage. Sessions with no Orca worker record (person-started sessions and coordinators) are read the same way; this task changes no discovery rule and no allowlist.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` parses the Task 1 capture of the error mode and gets a `RetryEvidence` whose count and times equal the records in the file; the ended-turn log `tests/skills/fixtures/api_error_halt/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl` and the failover log in the same folder both give `retry` None.
- A test shows the run is reset by a later assistant record, by a human user record and by a tool result, and that a record with a non-integer retry number is ignored.
- A test shows a helper log with a run of retries appears in `helper_retry`, that the 21st recent helper log of a session is not read, and that the sweep result then lists the source `helper logs` as unscanned with a reason.
- The single call site of `_tail_from_bytes` (`probes.py:1483`) and every existing construction of `TranscriptTail` still work unchanged; `tests/sweep/test_transcript_backward.py`, `tests/sweep/test_turn_end.py`, `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` pass without edits.
- `ALLOWED_ORCA` and `ALLOWED_GIT` in `probes.py` are byte-identical to their state before this task.

## Task 3: Mark hung-retry rows in the sweep report, with one wake and no repeat

Depends on: Task 2

Covers: REQ-1264001, REQ-1264003, REQ-1264005, REQ-1264006

In `src/superclaude/cli/sweep/classify.py` add a `retry` field with a default to `SessionRow` (in `models.py`, filled at the two row constructions `classify.py:1254` and `:1293`) and one pure function that decides "hung in retry" from fixed rules, with every threshold a named constant. Starting values, which the Task 1 captures may only make stricter: at least 3 retry records since the last reply; the first of them at least 120 seconds before the scan time; no reply, human record or tool result since; the newest record of the log at most 15 minutes old (older is stale evidence and is not marked); no ended turn (the ended-turn error of the contract's API-error continuation is a different state and is never marked); no open ask and no person or permission prompt on the row. A row that matches gets the note `hung in model request retry`, and a parent whose helper matches gets `helper hung in model request retry`. The note text is fixed and holds no counter and no time, so an unchanged incident leaves the sweep's quiet-tick fingerprint (`fingerprint` in `src/superclaude/cli/sweep/contract.py:138`) unchanged. The row keeps its class and rule; no class is added to `CLASSES`. In `src/superclaude/cli/sweep/report.py` add a short report section that lists the marked rows with the evidence numbers, and the sentence that a hang that writes no log record is not detected when Task 1 found such a mode. The change watcher already reads `rows[].notes` (`WATCH_CONSUMED_FIELDS`, `contract.py:50`), so a new note is a watched change and no watcher code is expected to change; if the test below shows the watcher drops the change for a row with no Orca worker record, the fix goes in `src/superclaude/cli/coord_watch/changes.py` in this task.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` has one named case each for: a confirmed hang (marked); retries that ended in a reply (not marked); fewer than 3 records or under 120 seconds (not marked); a failover in flight with no retry record (not marked); an ended turn on an API error (not marked); an open ask or a person or permission prompt (not marked); evidence older than 15 minutes (not marked, and the report names it as stale); a worker row, a person-started row and a coordinator row (all marked on the same evidence); a hung helper (the parent carries the helper note).
- `tests/coord_watch/test_changes.py` gains a case where the note appears on a row in two observations at least `HYSTERESIS_S` apart and exactly one change is produced, and a case where the same note is still present in later observations and no change is produced.
- `tests/sweep/test_quiet_publication.py` gains a case where two scans of an unchanged incident have the same fingerprint, so the second publishes no new report pair.
- `tests/sweep/test_watch_contract.py`, `tests/sweep/test_classify.py` and `tests/sweep/test_report.py` pass; the nine classes are unchanged.
- The sweep job writes only its own report and state files; a test asserts that marking a row starts no process (the fake runner records zero calls beyond those of an unmarked scan).

## Phase 3: Rules and guides for detection

## Task 4: State the report-only detection in the worker contract and the guides

Depends on: Task 3

Covers: REQ-1264004, REQ-1264005

In `src/superclaude/core/WORKER-CONTRACT.md` leave the sentence at line 233 ("The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb") and the whole API-error continuation block unchanged, and add after that block one paragraph headed `**Busy-retry detection.**`: the sweep marks a session whose log shows a run of retry records under the fixed test of Task 3; this is a different state from the ended-turn API error; the mark is a request to look, never a stall proof and never permission to type, interrupt, restart or settle; the coordinator answers it with a read-only probe and a report to the person. Add one row to the state table for this state with that response. In `src/superclaude/commands/sweep.md` add two sentences on the note and its limits, then run `make sync-dev`. In `docs/developer-guide/sweep-engine.md` add the note to the description of what the sweep job publishes. This task allows no Escape and no typed input; the exception itself is Task 5.

Acceptance criteria:
- `tests/skills/test_worker_contract.py` gains a test that the `**Busy-retry detection.**` paragraph exists, says report only, and that the pinned sentence at `tests/skills/test_worker_contract.py:547` and the API-error continuation block are unchanged; every existing test in that file passes without edits.
- `make verify-sync` passes after the `sweep.md` edit.
- No file under `.claude/` is staged.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:233

## Phase 4: The Escape sender, built only on the owner's answers

## Task 5: Write the narrow busy-retry exception into the contract and the coordinator skill

Depends on: Task 4

Covers: REQ-1264004

Gate: the Escape decision, the person-started decision and the sender decision are all recorded in `./artifacts/owner-decisions.md`, and the Escape decision is yes. Otherwise this task stops and asks, or is not built, as the Constraints say.

In `src/superclaude/core/WORKER-CONTRACT.md` add a block headed `**Busy-retry recovery.**` after the detection paragraph of Task 4. It states: eligibility is a conjunction (the fixed test of Task 3, re-read immediately before the send; the terminal handle still paired with the same session id; no person or permission prompt; no open ask; no declared wait; not a helper); who may send, as the sender decision says; which person-started sessions are covered, as the person-started decision says, with the matching one-clause exception added to the never-messaged sentence at line 160 only when that decision covers any; incident identity (the session id plus the time of the first retry record of the run); the cap of one recovery attempt per incident (at most two Escape bytes and one resume prompt); the attempt is recorded before anything is sent and an unknown send result counts as spent; a new incident needs a reply followed by a new run of retries; at the cap the incident is reported to the person and nothing more is sent. It gives the fixed resume prompt as one fenced text line. The Input veto bullet at line 202 gains the words "except under Busy-retry recovery". The API-error continuation block, including its Protected sessions bullet at line 237, stays byte-identical, because it governs the ended-turn state. In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:115` change "Interrupt a worker or answer any of its permission prompts." so that it names the one exception by its contract heading, then run `make sync-dev`.

Acceptance criteria:
- `tests/skills/test_worker_contract.py` gains a test with two parts: the Busy-retry recovery block holds every element listed above, and the API-error continuation block is byte-identical to its text before this plan (compared with a stored hash of the block).
- `tests/skills/test_coordinator_protocol.py` (the pin at line 354) is updated to the new sentence and passes; the sentence still forbids answering permission prompts.
- The block's wording on person-started sessions and on who sends matches the recorded answers word for word in meaning; the task's result quotes both answer lines.
- `make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:202

## Task 6: Add the incident record and the pre-send eligibility recheck

Depends on: Task 5

Covers: REQ-1264002, REQ-1264003

Gate: the Escape decision is yes and the person-started decision is recorded.

Add the package `src/superclaude/cli/unstick/` with `incidents.py` and `eligibility.py`; it sends nothing. `incidents.py` keeps one JSON state file under the engine state home, written with `locked` and `write_atomic` from `src/superclaude/cli/engine/state.py`: per incident its identity, evidence times, send intent, spent allowance and outcome. `eligibility.py` takes a marked row, reads the session log again through the sweep's own reader, reads the tab map through `read_tab_map` (`src/superclaude/cli/sweep/probes.py:1539`) and returns either "eligible" with the terminal handle or one named veto: evidence changed, stale, handle not paired with the same session id, person or permission prompt, open ask, declared wait, helper, person-started session outside the recorded answer, cap spent, state unreadable. `unstick` imports from `sweep` and `engine`; nothing in `sweep`, `observe`, `asks` or `coord_watch` imports `unstick`.

Acceptance criteria:
- `tests/unstick/test_incidents.py` shows: the attempt is written before a send is allowed; a failed write means not eligible; an unknown outcome stays spent after a reload; a corrupted or unknown-version state file means not eligible and is left untouched; a second run of retries after a reply is a new incident and one without a reply is not.
- `tests/unstick/test_eligibility.py` has one named case per veto listed above and one eligible case, and shows the person-started rule follows the recorded answer.
- `tests/engine/test_import_boundaries.py` gains the rule that `sweep`, `observe`, `asks` and `coord_watch` do not import `unstick`, and passes.

## Task 7: Add the sender with its own command list and the entry point the owner chose

Depends on: Task 6

Covers: REQ-1264002, REQ-1264003, REQ-1264006

Gate: all three decisions are recorded and the Escape decision is yes.

Add `src/superclaude/cli/unstick/policy.py` and `sender.py`. The policy allows exactly three Orca shapes and nothing else: `terminal read --terminal <handle> --screen --json`, `terminal send --terminal <handle> --text <the one Escape byte> --json` with no `--enter`, and `terminal send --terminal <handle> --text <the fixed resume prompt> --enter --wait-submit <seconds> --json`; any other text, flag or verb is refused before a process starts. The sender handles one incident per call in this order: check the switch file `unstick.enabled` in the state home (absent means record `would send` and stop); record the attempt (Task 6); recheck eligibility; send one Escape; read the screen; send a second Escape only when the session is still busy; read the screen; type the resume prompt only when the screen shows an empty prompt; record the receipts. It never resends, and a refused, failed or unknown send ends the attempt as spent and reported. The entry point follows the sender decision. Engine job: add `src/superclaude/cli/unstick/module.py` with a `SPEC` that needs `sweep`, add it last in `MODULES` in `src/superclaude/cli/engine/registry.py`, give it a time limit of 20 seconds, and make room by lowering the `coord_watch` limit in `src/superclaude/cli/coord_watch/module.py:150` from 60 to 45 seconds only when the recorded `duration_s` values of `coord_watch` in the engine state on this host are all below 30 seconds; when they are not, stop and ask. Coordinator session: add the command `superclaude unstick send --row <row id>` (registered in `src/superclaude/cli/main.py`) and no engine job; the contract block of Task 5 names it as the only path. Update the policy table and the job table in `docs/developer-guide/sweep-engine.md`, and add the switch-on step, which needs the owner's go in chat, to `docs/developer-guide/sweep-engine-runbook.md`.

Acceptance criteria:
- `tests/engine/test_allowlist_unstick.py` accepts the three shapes and rejects: Escape with `--enter`, any other text with or without `--enter`, `--interrupt`, an `orchestration` verb, and a missing handle; `tests/engine/test_allowlist_isolation.py` shows the sweep, ask and watcher policies are unchanged objects.
- `tests/unstick/test_sender.py`, with a fake runner, shows the order above; nothing is sent when the switch file is absent, when the record write fails, or when the recheck vetoes; no second Escape when the first returned a prompt; no prompt when the screen is not an empty prompt; no resend after an unknown result; the cap report at the second call for the same incident.
- `tests/engine/test_callsite_inventory.py` and `tests/engine/test_zero_invocation.py` cover the new process starts and pass; for the engine-job answer `tests/engine/test_registry.py` and `tests/engine/test_registry_modules.py` pass with the four-job total at or under 240 seconds.
- A later call for an unchanged incident whose allowance is spent starts no process and writes no output (asserted with the fake runner).
- `tests/engine/test_runbook.py` passes with the new runbook step.
- Start state: host cron tick or coordinator session as the sender decision says, fresh, no Run bound; id: terminal handle from the tab map entry of the row's session (src/superclaude/cli/sweep/probes.py:1539); lookups: 1; expected: a handle whose session id differs from the row's is vetoed and nothing is sent; evidence: ./artifacts/t7-start-state.log

## Phase 5: Supervised live proof

## Task 8: Run the shipped sender once, supervised, on a real hung session

Depends on: Task 7

Covers: REQ-1264007

Gate: all three decisions are recorded, the Escape decision is yes, and the owner's go for this one run is quoted in `./artifacts/owner-decisions.md`.

This task changes no file outside `./artifacts/`. The coordinator, not the executor, starts one throwaway Claude Code session in a real Orca terminal against the scripted gateway of Task 1 so that it hangs in retry, creates the switch file for the length of the run, runs the shipped entry point of Task 7 unchanged, and removes the switch file afterwards. The executor asks the coordinator for the run and records what comes back.

Acceptance criteria:
- `./artifacts/t8-live-run.md` holds the exact command, the incident record, the three receipts, the screen before and after, and one sentence saying whether the session accepted a new instruction after the resume prompt.
- The switch file is absent after the run; the file says who removed it and when.
- When the run has not happened, the file's first line is `not run` with `issue: pending coordinator`, the pull request body says this criterion is not delivered, and the sender stays switched off.
- Start state: coordinator session, same, Run bound; id: terminal handle of the throwaway session from the tab map (src/superclaude/cli/sweep/probes.py:1539); lookups: 1; expected: the session returns to an empty prompt and answers the resume prompt; evidence: ./artifacts/t8-live-run.md
