---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-followupSummary-20261130-212220
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Issue 901 follow-up: simulated coordinator run for API-error detection and recovery

Source: ./source.md
Goal: Show, with observed test output, that a simulated coordinator detects a worker halted on an API error within minutes, sends the contract's retry message once, and the worker resumes, while a busy or failing-over worker gets no input.

## Constraints

- Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.

## Phase 1: Detection run on retained evidence

## Task 1: Add the retained halt and failover evidence as test fixtures

Copy these files byte for byte from `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/` into the new folder `tests/skills/fixtures/api_error_halt/`: `halt-before.pty`, `halt-after.pty`, `failover-inflight.pty`, `halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl` and `failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl`. Add `tests/skills/fixtures/api_error_halt/PROVENANCE.md` stating where they came from (the 28 Nov 2026 fake-gateway comparison, CLI 2.1.332, scripted gateway, dummy credentials), that the halt transcript's error record is line 11 (`isApiErrorMessage: true`, `apiErrorStatus: 500`, stop reason `stop_sequence`), and that CLI wording may vary.

Acceptance criteria:
- The five files exist under `tests/skills/fixtures/api_error_halt/` and `sha256sum` of each equals the sha256 of its source under `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/`.
- `tests/skills/fixtures/api_error_halt/PROVENANCE.md` exists and names the source folder, the CLI version and the error-record line.
- The fixtures total under 100 KiB.

## Task 2: Write the simulated coordinator helper

Depends on: Task 1

Create `tests/skills/api_error_coordinator_sim.py`, a test-side helper (not under `src/`). It holds: a `Constants` loader that reads the numbers and the retry message from `src/superclaude/core/WORKER-CONTRACT.md` through a module-level path that defaults to `src/superclaude/core/WORKER-CONTRACT.md` and can be pointed at a tmp copy, the same convention as `CONTRACT_PATH` in `tests/skills/test_worker_contract.py`: deadline W floor of 10 minutes, the sweep spacing of at most 5 minutes, the transcript age of 5 minutes, the 15-minute no-progress report deadline, the L2 allowance (1 per incident, 2 per lineage) and the fenced retry message under `**API-error continuation.**`. It also holds `classify(screen_text, transcript_lines, now, last_semantic_progress, ask_pending, worker_done_in_final_turn)`, returning a state (`S12`, `S3-no-api-error`, `S11-unknown`, `busy`, `person-prompt`) plus `send_allowed` and the list of reasons. `classify` first reduces `screen_text` (a raw capture or the live pty buffer) to the current screen with `current_screen(raw)` (F1): a small standard-library handler replays the byte stream, applies clear-screen, erase-line and cursor-movement sequences and returns the final frame, so frames the CLI later erased are never searched. `S12` needs all of: the latest completed transcript turn is a synthetic assistant record with `isApiErrorMessage: true`; the last transcript entry is at least 5 minutes old; at least W has passed since the last semantic progress; the screen shows an empty prompt with no interrupt indicator (`esc to interrupt`), no thinking/streaming line and no permission or person prompt; no `system/api_retry` record after the error; no pending ask and no `worker_done` in the final turn. Anything stale or unknown returns `S11-unknown` with `send_allowed` false. It also holds a `Coordinator` class with a simulated clock that runs a sweep at most every 5 minutes, writes a run-notes line (incident id from the error record's uuid, Task ID, Dispatch ID, lineage, evidence times, send intent, spent allowance) to a file BEFORE sending and refuses to send if that write fails, rechecks `classify` immediately before the send, sends the retry message once through a caller-supplied `send(text)` callable, appends the receipt or `unknown` afterwards, never refunds the allowance, and reports through an `l5_reports` list on repeated error, no progress by 15 minutes after the last semantic progress, or an exhausted allowance. It never sends a second message for the same incident.

Acceptance criteria:
- The module imports under pytest from `tests/skills/` using only the standard library and `pytest`.
- `Constants` values equal the contract text: W floor 10, sweep 5, transcript age 5, report deadline 15, and the message template equals the fenced block (the `Coordinator` replaces `<incident>` with the error record's uuid before sending, F3) under `**API-error continuation.**` in `src/superclaude/core/WORKER-CONTRACT.md`.
- `Coordinator` writes the run-notes line before `send` is called (the unit test of Task 3 checks the order) and does not call `send` when the notes write raises.
- `current_screen` on `halt-before.pty` yields a screen with the `API Error` block, an empty prompt and no `esc to interrupt`, and on `failover-inflight.pty` yields a screen that still shows `esc to interrupt` (F1).

## Task 3: Add the detection-run test

Depends on: Task 2

Create `tests/skills/test_api_error_detection_run.py`, which feeds the fixtures of Task 1 to `Coordinator` on a simulated clock starting at the error record's timestamp (`2026-11-28T21:51:43.450Z`, line 11 of the halt transcript) and prints the run: each sweep time, the deadline arithmetic (last progress plus W, transcript age) and the detection time. Cases: the halt fixtures (`halt-before.pty` with the halt transcript truncated at the error record) are detected at the first sweep at or after 10 minutes and the test asserts detection is no later than 15 minutes after the error, which is the stated meaning of "within minutes"; at the sweeps before that, no send happens. Negative cases, each asserting no send and a named reason: `failover-inflight.pty` with the failover transcript (busy, interrupt indicator, no error record); the halt screen with the error record removed (empty prompt alone); an old error followed by a later completed assistant turn; a `system/api_retry` record after the error; a pending ask; a person or permission prompt on screen; a screen with an interrupt indicator but an error record in the transcript; stale evidence (transcript age under 5 minutes, or less than W since progress). Run with `-s` shows the printed arithmetic; the test also writes the printed lines to the pytest `tmp_path` and asserts they contain the detection minute.

Acceptance criteria:
- `uv run pytest tests/skills/test_api_error_detection_run.py -v -s` passes and prints a line of the form `detected at +10 min after the error (first sweep at or after W=10)` taken from the run, not typed into the test.
- Each negative case in the list above is its own test function and asserts `send_allowed` is false and no `send` call happened.
- A test that sets the evidence age to under 5 minutes proves detection waits for the next sweep, so the 10-minute and 15-minute bounds are exercised, not just asserted.

## Phase 2: Recoverable-error run through a pseudo-terminal

## Task 4: Write the stand-in worker and the fake gateway

Depends on: Task 2

Create `tests/skills/api_error_fake_worker.py` containing (a) a deterministic stand-in worker script run as a subprocess in a pseudo-terminal (`pty.openpty`): it prints the screen from `tests/skills/fixtures/api_error_halt/halt-before.pty`, appends the error record to a transcript file it writes in a temp folder, waits for a line on stdin, and when it receives the retry message appends a user entry and then a new assistant `end_turn` entry (a later timestamp than the error) and prints `claude: OK`; it can be told to fail again instead (second API error) or to stay busy (print the failover screen, never read input); and (b) a small local fake gateway (`http.server` on `127.0.0.1`, port 0) answering Anthropic streaming requests, with a scripted first response of status 500 and body `{"type":"error","error":{"type":"api_error","message":"Scripted recoverable API halt"}}` and a second response that streams a short `OK` message (copy the event shape from `success()` in `.dev/issues/392/e2e/run.py`; do not import that file). The helper exposes the request count so a test can assert a second request happened after the retry message.

Acceptance criteria:
- Running the stand-in worker alone in a pty prints the halt screen, then, after the retry message is written to its pty, prints `claude: OK` and the transcript file has an assistant entry whose timestamp is after the message's user entry.
- The fake gateway returns 500 once and 200 afterwards; a direct `urllib` request sequence in a test shows `[500, 200]` and a request count of 2.
- Neither file opens a network connection beyond `127.0.0.1`, and the dummy credential string is the only secret used.

## Task 5: Add the recoverable-error run test

Depends on: Task 3, Task 4

Create `tests/skills/test_api_error_recovery_run.py`. Stand-in worker tests (always run): start the stand-in worker in a pty with the halt scenario, run `Coordinator` sweeps on the simulated clock against the worker's live transcript file and screen buffer (read from the pty master), assert detection, assert the run-notes line precedes the one typed send through the pty, assert the message equals the contract's fenced text with `<incident>` replaced by the incident id (the error record's uuid) and no `<incident>` remains (F3), then assert progress is observed at a later sweep from a new assistant transcript entry after the message (acceptance of input alone is not progress) and that `l5_reports` stays empty. Further stand-in tests: after the one message the worker fails again, so the coordinator sends nothing more and `l5_reports` has one entry naming repeated error; the busy scenario sends nothing for 30 simulated minutes; a worker whose screen shows a permission prompt gets no input; a second incident without substantive resumed work in between cannot reset the allowance. Real CLI test: when `shutil.which("claude")` finds the binary, start `claude` with `--bare`, dummy credentials, `ANTHROPIC_BASE_URL` set to the fake gateway, `CLAUDE_CODE_MAX_RETRIES=0`, `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1`, a temporary `CLAUDE_CONFIG_DIR` and working folder, passing the first request as a launch argument and answering the first-run prompts as `.dev/issues/901/evidence/screen_probe.py` does (test-setup input, allowed) (F2); wait for the real `API Error` screen and the transcript error record (`isApiErrorMessage: true`), let `Coordinator` classify the live screen and transcript with the simulated clock advanced past W, send the retry message once, and assert the gateway saw a second request and the transcript shows a new assistant `end_turn` entry. Skip with the reason `claude CLI not installed` when the binary is absent. Mark the test module docstring: simulated coordinator, scripted gateway, not a live production recovery.

Acceptance criteria:
- `uv run pytest tests/skills/test_api_error_recovery_run.py -v -s` passes; the stand-in tests run with no `claude` binary, and the real CLI test either passes or is reported skipped with the stated reason.
- The test output prints the sequence detect, record, send, observe-progress with simulated minutes and the gateway request count, taken from the run.
- Each of these tests fails when its protection is removed: a mutation that skips the run-notes write, one that allows a second send, and one that treats input acceptance as progress each make a named test fail (one negative-control test per veto, using a monkeypatched `Coordinator` method).
- The real CLI case receives no coordinator input (the retry message or anything `Coordinator` sends) before `classify` returns `S12`; the first-run answers are allowed setup input (F2); the pty process is the only receiver of input.

## Phase 3: Keep the run tied to the contract

## Task 6: Pin the helper to the contract and run the full set

Depends on: Task 3, Task 5

Add a short test in `tests/skills/test_api_error_detection_run.py` that points the `Constants` loader at a `tmp_path` copy of `src/superclaude/core/WORKER-CONTRACT.md` with the 10-minute W floor, the 5-minute sweep line or the fenced retry message edited, and asserts the loader raises or reports a mismatch, so the simulated run cannot silently drift from the contract. Then run `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_api_error_detection_run.py tests/skills/test_api_error_recovery_run.py -v` and `make lint`, and fix what they report in the new files only. If any run exposes a contract gap, apply the Constraints rule for contract edits.

Acceptance criteria:
- The drift test fails when the contract copy's message text or W floor is changed and passes against the real contract.
- The three test files pass (the real CLI case may be skipped only for a missing binary) and `make lint` reports nothing for `tests/skills/api_error_coordinator_sim.py`, `tests/skills/api_error_fake_worker.py`, `tests/skills/test_api_error_detection_run.py` and `tests/skills/test_api_error_recovery_run.py`.
- `git status` shows no change under `src/` unless a contract gap was recorded, and no staged path under `.claude/`.
