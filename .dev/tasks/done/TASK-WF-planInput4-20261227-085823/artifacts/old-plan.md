---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planInput4-20261227-071225
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Sender for sessions proven hung in a model request (issue 1264), second plan

Source: ./source.md
Goal: A new engine job, built, tested and switched off, that presses Escape and types one fixed resume line into a session only when that session is proven hung by the proof rule below, that reports every outcome, and that leaves every session it cannot prove hung untouched; the worker contract and the coordinator rules allow exactly that and nothing more.

## Constraints

- Proof rule. A session is proven hung only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
- (P1) Mark. The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
- (P2) Age. The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
- (P3) Confirmed. The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans. "Read completely" means: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request.
- (P4) Fresh log. Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, and the run is still the current one. A message still queued (a `queue-operation` record `enqueue` that no later `dequeue` or `remove` record answers, one for one) means not proven (M-07). After the sender's own Escape one record is excepted: the client's interrupt notice as Task 2 recorded it, written after that Escape; the run is then not asked to be current (M-08).
- (P5) Fresh screen and same conversation. Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw; no other session log in the same log folder was written after the run's first request (stricter than the check `session_moved` of `src/superclaude/cli/asks/decide_worker.py` line 191, which only asks whether another log is the newest); the screen positively shows the client's busy status line; and the terminal read reports no unsent text in the input box.
- (P6) Protected states. The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt, and has no declared wait or sleep. Task 3 names the source of each state for each kind of row; a state without a source for a kind of row makes rows of that kind report-only.
- (P7) Helpers. No helper log of the session was written after the run's first request. At check A the helper logs are listed again, and no helper log last written less than `HELPER_OPEN_CALL_MAX_AGE_S` = 7200 s before the check may end in a tool call without a result, because a helper running one long command writes nothing; an older one does not block (F5 of coord-review2); a failed listing or an unreadable log means not proven (M-13).
- (P8) Limits. No step is recorded for this incident, and no attempt is recorded for this session that is not followed in its log by a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).
- (P9) Uncertain delivery or evidence never counts as proof.
- Only a session with exactly one recorded terminal can be acted on. The sweep calls a session "started by a person" only when it finds no terminal record (`src/superclaude/cli/sweep/classify.py` lines 1140 to 1145), so such a session is reported and never typed into. This is the widest reading of the owner's "For all sessions" (owner, in chat, 2026-12-26 22:03 UTC, as relayed by the coordinator) that the terminal records allow.
- The job sends only from the project's main checkout and only with its switch on. The sender is off by default; this plan never switches it on and makes no supervised live run. Both need the owner's go in chat.
- No key is sent to any real session while this plan is executed. The only session that receives keys is the throwaway session the hang test program (`tests/skills/api_retry_hang_harness.py`) starts itself against its scripted stand-in gateway.
- The resume line is fixed text that starts with `[coordinator`. No text read from a log or a screen is ever typed, and the line is typed only into an input box shown to be empty.
- The sweep (`src/superclaude/cli/sweep/`) and the change watcher (`src/superclaude/cli/coord_watch/`) gain no send or key command. The mark thresholds in `src/superclaude/cli/sweep/models.py`, `retry_of` and the watcher's wake rule do not change. The tick budget (`TICK_BUDGET_S`) and the kill time (`TERM_AFTER_S`) go from 240 s to 300 s in Task 6; no job limit changes (F1; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", which supersedes fact 4 and correction 8 of `./source.md` on 240 s, and "Revision 2: the budget is 300 seconds", which replaces its numbers, F3).
- The S12 rule of `src/superclaude/core/WORKER-CONTRACT.md` for a session idle at a prompt after an API error keeps its wording and its cap.
- Edit rules and skills under `src/superclaude/`, then run `make sync-dev`; nothing under `.claude/` is staged. `.dev/tasks/` is staged.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit. Never merge, never force push, never rebase.
- The work branch must contain origin/integration before Task 1 starts (the checkout was 230 commits behind on 2026-12-26). The worker asks the coordinator to bring it up to date and does not rebase. Line numbers in this plan are those of commit 1724d02ba; after the update each task finds its place by the quoted name, not by the number.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, 2026-12-26, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.
- The launch guard of a worker session refuses commands that name the Orca program (the program that runs the terminals) outside its mail commands, and commands that start Claude Code. Where a task needs such a command's output, the worker asks the coordinator to run it and records who ran it; it never works around the guard.
- A task that ends blocked writes its artifact, reports blocked to the coordinator and builds nothing further. Blocked is a valid end of this plan.

## Phase 1: What the terminal program can do

## Task 1: Add the sender's command list and a per-call time limit to the shared runner

Covers: REQ-1264002, REQ-1264005

Create the package `src/superclaude/cli/unstick/` with `__init__.py` and `policy.py`. `policy.py` holds one `Policy` (the class in `src/superclaude/cli/engine/allowlist.py`, used the way `src/superclaude/cli/coord_watch/policy.py` uses it) with exactly these command forms and a `checked_runner` (from `src/superclaude/cli/asks/policy.py`) for each: the screen read `terminal read --terminal <handle> --screen --json`; one form that sends a bare Escape key to `<handle>`; the form or forms that type the fixed resume line and press Enter, where the text matches only the one fixed line (a literal, not a pattern that admits other text); the form that clears the input box (Task 2 fixes it); and the report send of Task 7. Task 2 may change the key forms; the list never holds a form that Task 2 did not observe.

The Escape form and the clearing form are copied from the help text of the installed Orca for its terminal subcommands. The launch guard refuses that read in a worker session: ask the coordinator for the help text and save it. If no form sends a bare Escape, the task ends blocked.

The fixed resume line, spelled once in `policy.py`: `[coordinator automatic recovery] Your model request got no answer and was interrupted by a fixed rule, not by a person. Continue the task you were doing from the first unfinished step; check any uncertain tool effect before repeating it.` Its `[coordinator` prefix is what tells a session, by `src/superclaude/core/WORKER-CONTRACT.md` line 207, that the words are not the person's.

Per-call time limit: the shared runner in `src/superclaude/cli/engine/orca.py` uses the fixed `ORCA_TIMEOUT_SECONDS = 30` (line 16, used at line 138). Add an optional `timeout` parameter to that runner whose default is `ORCA_TIMEOUT_SECONDS`, so every existing caller behaves as before. The sender's `checked_runner` passes `UNSTICK_CALL_TIMEOUT_S = 4`, a constant in `policy.py`. A call that exceeds it has an unknown result. Task 2 measures how long the terminal program's read and send calls really take; the constant stays at 4 only if that is at least twice the longest measured call.

Add `tests/engine/test_allowlist_unstick.py` in the style of `tests/engine/test_allowlist_watch.py`, and a test of the new parameter beside the existing tests of the runner under `tests/engine/`.

Acceptance criteria:
- `./artifacts/t1-escape-form.md` quotes the help text the Escape and clearing forms were copied from, says who ran the help command and when, and names the chosen forms; or it records that no Escape form exists and the task ended blocked.
- `tests/engine/test_allowlist_unstick.py` passes and shows: each listed form is accepted; a typed text other than the fixed resume line is rejected before a process starts; a handle that is not a terminal handle is rejected; no other command is accepted.
- A test shows the runner called without `timeout` still passes 30 to `subprocess.run`, and called with 4 passes 4; `tests/engine/`, `tests/asks/`, `tests/sweep/` and `tests/coord_watch/` pass.
- `src/superclaude/cli/sweep/` and `src/superclaude/cli/coord_watch/` are unchanged by this task (`git diff --stat` over both prints nothing).

## Task 2: Observe on the scripted gateway what Escape, the input box and the typed line really do

Covers: REQ-1264002

Depends on: Task 1

Source fact 3: after Escape the old request text was back in the input box and the resume line was appended to it. Nothing else about the keys is observed. Extend `tests/skills/api_retry_hang_harness.py` (the `silent` scenario, around the Escape step at line 645 and `type_line` at line 347) with one option, `--unstick-probe`, that after the busy state has ended sends the clearing key sequence and then the resume line, and that records in the scenario's result file each of these observations:

- O1, unsent text while busy: in a run of its own with no Escape (M-17), text is typed into the busy session without Enter; does a screen read then show it as unsent text (the `draft` value that `idle_prompt` in `src/superclaude/cli/asks/decide_worker.py` lines 222 to 245 reads), and is `draft` empty when nothing was typed. Save one untrimmed read of a box known to be empty and one of a box known to hold text, and write down as one rule what in a read proves the box empty (M-02).
- O2, box after Escape: the unsent text reported after the Escape (the old request text of fact 3), also after a slash command and after a large paste, and whether the comparison of Task 5's check B matches it; a form that does not match is stopped there and Task 9 names it as a limit (M-10).
- O3, clearing: after the clearing sequence, does `idle_prompt` return true (an empty, idle prompt), and with which sequence. The sequence is also sent to a box known to be empty and is allowed only if nothing else happens there (M-11). O2, O3 and O5 use a box shown to be empty before the Escape, once with a request of several lines and once with one large enough to count as a paste, and the sequence must empty the box in both (M-17).
- O4, typed line: the text of the `user` record the resume line produced, for text and Enter sent in one command and for text sent first and Enter after a pause (the harness types that way at lines 347 to 350). For the second way, also save a screen read taken after the text and before Enter, and record what its `draft` value shows for the resume line (F4 of coord-review2).
- O5, Escape form: the Escape is sent with the Orca form of Task 1 to the terminal named below (M-01).
- O6, call times: how long each terminal read and each send of this run took, in seconds, as measured by whoever ran them.
- O7, queued message: in a run of its own, a message is sent to the busy session so that it waits in the queue; record what Escape does with it (M-07).
- O8, Escape after a tool result: the gateway first answers with one tool call and never answers the request that carries its result; record every log record the Escape writes. If this cannot be observed, no record is excepted and Task 9 names that limit for the owner (M-08).
- O9, running program: whether a command of the terminal program names the program running in the terminal. When one does, check A also requires it to be the client, its form joins the list of Task 1 and Task 6 counts it; when none does, Task 9 names as a limit that a terminal record can name a session whose terminal now runs another program (M-16).

The harness's own pseudo-terminal has no handle in the terminal program, and its screen-reader mode never shows the box `idle_prompt` looks for. So with `--unstick-probe` the harness, run by the coordinator, starts the same throwaway client itself in a new terminal of the terminal program, against the same stand-in gateway, with the flags and environment rules of `Session` (line 277) but without `--ax-screen-reader`, records the terminal handle, and does every read, key and send of the probe on that handle (M-01).

Add unit tests for the option to `tests/skills/test_api_retry_hang_harness.py`. The run starts a real Claude Code program against the scripted gateway and calls no model; the launch guard refuses it in a worker session, so ask the coordinator to run the harness with the option into a new folder `tests/skills/fixtures/unstick_probe/`, with a `PROVENANCE.md` in the shape of `tests/skills/fixtures/api_retry_hang/PROVENANCE.md`.

Decide from the run and write it down. The sender is built only if all of these were observed: the screen read reports unsent text while the session is busy (O1), and the untrimmed reads of an empty and a filled box can be told apart (M-02); a clearing sequence that the terminal program can send leaves a prompt that `idle_prompt` accepts (O3), holds at most one Escape (R3-2) and did nothing else on an empty box (M-11); one way of sending the line gives a `user` record equal to the fixed resume line and nothing else (O4), and the two-step way (text first, Enter after) counts only when the read before its Enter showed exactly that line, compared as `typed_record` compares them; when that read could not be observed or does not match, the two-step way is never used, so the job never interrupts with it, and with the one-command way failing O4 too the task ends blocked (F4 of coord-review2); the Orca Escape form ends the busy state (O5); when the Escape puts a request of several lines back into the box, the comparison of Task 5's check B matches it (O2, R3-3); the longest measured call is at most 2 s, half of `UNSTICK_CALL_TIMEOUT_S` (O6). The busy check must also have answered busy on a screen read of that terminal (M-01). If any one was not observed, or the coordinator cannot run the harness, the task ends blocked. Typing without a cleared box is never an outcome of this task. When the forms differ from Task 1's, edit `src/superclaude/cli/unstick/policy.py` and its test here.

Acceptance criteria:
- `tests/skills/test_api_retry_hang_harness.py` passes, including a test that the option sends the clearing sequence only after the busy state has ended and never in the `error` or `slow` scenario.
- `./artifacts/t2-observations.md` gives O1 to O9 (M-07) with the capture file and line behind each (for O8, "not observed" with what was tried is a valid entry, R3-1; for O4, also the read taken before Enter and its `draft`, or that it could not be observed, F4 of coord-review2), the client version, who ran the harness, and the fixed sequence in one sentence; or it names the observation that failed and says the task ended blocked.
- No capture file under `tests/skills/fixtures/api_retry_hang/` changes (`git diff --stat` over that folder prints nothing), and no new capture file has more than 1000 lines or holds a credential or a home folder path (the two greps of `.dev/tasks/done/TASK-WF-planInput2-20261225-073144/artifacts/t1-capture-scan.md`, rerun on the new folder, recorded in the artifact).
- Start state: none, reads no runtime id at start: tests/skills/api_retry_hang_harness.py:697

## Phase 2: The data and the proof

## Task 3: Publish on the sweep row the facts the proof needs

Covers: REQ-1264005

Depends on: Task 1

The published row has no session id of its own, no log path, no terminal, no "read completely" flag and no request times (`_row_detail` and the row builder, `src/superclaude/cli/sweep/report.py` lines 1041 to 1069 and 1325 to 1344). Add one object, `detail.request_loop`, to each published row, filled from data the sweep already reads and with no new read of any file:

- `session_id`: the session id of the joined log (`tail.session_id`; for a worker row the row id names the assignment, not the session, `src/superclaude/cli/sweep/classify.py` line 1307). Null when no log is joined.
- `log_path`: `SessionRow.transcript_path`. Null when none.
- `terminals`: the terminal handles of every terminal record whose session id equals `session_id` (`TabMapEntry`, `src/superclaude/cli/sweep/models.py` line 360; `inp.tab_map`). The proof needs exactly one.
- `kind`: `worker` for a row built from an Orca assignment, `coordinator` when the session's log folder is the checkout the engine runs for and a coordinator Run is bound to that session, else `unknown`. If the sweep cannot tell a coordinator from data it already has, the value set is `worker` and `unknown`, and the artifact says so.
- `log_complete`: true only under the definition of P3; it uses the flag `tail_complete` (true when the read reached the first byte, `src/superclaude/cli/sweep/probes.py` lines 1647 to 1655) or a record of type `assistant` or `user` found in the part read before the run's first request. False or null in every other case.
- `first_request_at`, `newest_request_at`: from `SessionRow.request_run`.
- `last_reply_at`: the time of the session log's own newest `assistant` record (not a sidechain record) that is not one of the client's own notices (model `<synthetic>`), from the records the sweep already parses; null when none is known, and null means no reply yet (M-03).
- `helper_newest_write_at`: the newest modification time among the session's helper logs that the sweep listed with `_helper_run_logs` (`src/superclaude/cli/sweep/probes.py` line 1520, which includes workflow folders, M-13), and `helpers_complete`: false only when that listing fails (it returns None, also past `HELPER_LIST_MAX` entries); the newest time is over all listed logs, read or not (F1).

The new paths go into a list of their own in `src/superclaude/cli/sweep/contract.py`, `UNSTICK_CONSUMED_FIELDS`. They are added to neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` (lines 50 to 75), so a request time that moves every few minutes never makes the sweep publish a new report and never changes what the watcher compares.

Protected states of P6: write `./artifacts/t3-protected-states.md` with one line per state and per kind of row, each with the published field and the file and line that fills it, or the words "no source". Starting points, each to be confirmed by reading the code: waits on a person is `rows[].waiting_kind` not null, for every kind; a worker's permission prompt arrives through the same value (`_rule_waiting_signal`, `src/superclaude/cli/sweep/classify.py` lines 394 to 416), and for other kinds there is no field, but a permission dialog shows no busy status line (`tests/asks/fixtures/decide_screen/permission-prompt.json`), so P5 excludes it; an open ask the sweep saw is excluded by the mark itself (`retry_of`, line 729), and a row whose ask coverage is unknown is excluded by Task 4 (M-09); a settled attempt is `detail.dimensions.lifecycle` equal to `settled`, and a worker row must read `running` to be a candidate; a declared wait or sleep is started by a tool call, which is an `assistant` record and ends the run (`_RequestRunTracker.feed`, `src/superclaude/cli/sweep/probes.py` lines 1306 to 1311), so P4 excludes it. For "replaced attempt" the artifact must show, with file and line, whether a replaced attempt can still read `running`. Where the artifact ends on "no source" and no other clause is shown to exclude the state, Task 4 makes rows of that kind report-only.

Update `tests/sweep/test_watch_contract.py` and add tests for the new object under `tests/sweep/`.

Acceptance criteria:
- Tests under `tests/sweep/` pass and show, from rows the sweep builds out of fixture logs and fixture terminal records: a worker row, a row with one terminal record and a row with none each carry the right `session_id`, `log_path`, `terminals` and `kind`; a session with two terminal records lists both; `log_complete` is true for a log read from its first byte, true for a larger log whose read part holds a `user` record before the run, and false for a read that stopped inside the run, hit a read error or ran out of time; `helpers_complete` is true with 21 helper logs and false on a failed listing (F1).
- Tests show `last_reply_at` set by a real reply, null for a log with only an error notice, and not moved by a new run of requests without a reply (M-03).
- A test shows two scans of one unchanged hung session, 300 s apart with a newer request in the second, give the same quiet-tick fingerprint (`src/superclaude/cli/sweep/module.py` lines 319 to 328) and the same watcher observation (`_retry_of`, `src/superclaude/cli/coord_watch/observation.py` line 212).
- `./artifacts/t3-protected-states.md` holds a line for each of the six states of P6 and each kind of row, with file and line or "no source", and states for each kind whether it can be a candidate.
- `tests/sweep/`, `tests/coord_watch/` and `tests/skills/test_decide_pipeline_suite.py` pass; `retry_of` and the constants of `src/superclaude/cli/sweep/models.py` lines 286 to 299 are unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/registry.py:13

## Task 4: Build the proof rule and the incident record as pure code

Covers: REQ-1264002

Depends on: Task 3

Add `src/superclaude/cli/unstick/proof.py` and `src/superclaude/cli/unstick/state.py`.

`proof.py` holds one pure function that takes the sweep's published rows of this scan, the stored record of the previous scan and the scan time, and returns for each marked row either `candidate` with its incident key or `report_only` or `not_candidate`, each with a named reason. It applies P1, P2, P3, P6, P7 and P8 from published fields only: `detail.dimensions.retry`, `waiting_kind`, `detail.dimensions.lifecycle` and the object `detail.request_loop` of Task 3. A missing field or a wrong type is a named reason, never a pass. A row listed in `ask_coverage.unknown_rows` or `ask_coverage.excluded_rows` of the sweep output is `not_candidate` with a reason of its own (M-09). `report_only` is the answer for a `helper_hung` row, a row with no terminal or more than one, and a kind of row that Task 3's artifact left without a source for a protected state. For P7 the rule is `helpers_complete` true and `helper_newest_write_at` null or not later than `first_request_at`. The age threshold of P2 is one constant, 1800, with a comment naming `./source.md` fact 2. For P8 an earlier attempt on the session is cleared only by a `last_reply_at` later than it (M-03). The incident key is the session id plus the first request time. Candidates are ordered: those with no failed fresh check on the previous tick first, then by oldest first request.

`state.py` holds the sender's own state file under the job's state folder (`ModuleContext.state_dir`, `src/superclaude/cli/engine/contract.py` line 60): the marked incidents of the previous scan with their `log_complete` value (for P3), one record per incident with its steps and its final outcome, the last attempt per session (for P8), and the incidents whose fresh check failed on the last tick. It writes atomically with `write_atomic` of `src/superclaude/cli/engine/state.py`, and offers "record this step before it is taken", "has this incident any recorded step" and "close this incident with an outcome". A state file that cannot be parsed is never overwritten: the load returns "damaged", the job sends nothing while the file exists and names the file in its output.

Add `tests/unstick/__init__.py`, `tests/unstick/test_proof.py` and `tests/unstick/test_state.py`. The rows in these tests are produced by the sweep's own row builder from fixture inputs (the helpers Task 3's tests use), not written by hand.

Acceptance criteria:
- `tests/unstick/test_proof.py` passes and holds, for each of P1, P2, P3, P6, P7 and P8, at least one case where only that clause fails and the reason is named: a `helper_hung` row (report only); a `none` row; a first request 1799 s old; a newest request 421 s old; a newest request dated after the scan; an incident not marked on the previous scan; a different first request time on the previous scan; `log_complete` false on this scan and on the previous one; a row waiting on a person; a row listed in `ask_coverage.unknown_rows` (M-09); a worker row waiting on a permission prompt; a worker row with lifecycle `settled` and one with `unknown`; a helper log written after the first request; `helpers_complete` false; an incident with a recorded step; a session with an earlier attempt and no real reply since (M-03); no terminal; two terminals; and each field of `detail.request_loop` missing or of the wrong type.
- One case shows a row that meets every clause is a candidate, for a worker row and for a row that is not a worker's and has one terminal record; one case shows a session with no terminal record is `report_only` and never a candidate.
- Each of the six protected states of P6 (waits on a person, permission prompt, open ask, settled, replaced, declared wait or sleep) has one named test case, here or in `tests/unstick/test_act.py` of Task 5 when Task 3's artifact shows that P4 or P5 is the clause that excludes it; `./artifacts/t4-protected-cases.md` lists the test name for each state and each kind of row.
- A case shows the order: an incident whose fresh check failed on the last tick comes after a newer incident that has none.
- `tests/unstick/test_state.py` passes and shows: a step recorded before a simulated crash is found again on the next load; a damaged file is reported as damaged, is byte-identical after two ticks and yields no candidate; marks stored on one tick are the "previous scan" of the next.

## Phase 3: The sender

## Task 5: Build the acting step with a check before every key

Covers: REQ-1264002

Depends on: Task 2, Task 4

Add `src/superclaude/cli/unstick/act.py`. For one candidate it runs the sequence below and stops at the first check that fails or is unknown. Every check is positive: only the named good answer continues.

Screen input. The sender's screen read returns the `terminal` object of the read (`tail` as a list of screen lines, and `draft`), as `_read_screen` does in `src/superclaude/cli/asks/decide_commands.py` lines 741 to 752. The harness check (`tests/skills/api_retry_hang_harness.py` lines 437 to 446) searches raw terminal bytes and has three answers: busy, not busy, no status line found. Move it into `act.py` as one function that takes text, and give `act.py` a second function that takes the screen lines and answers from the last line that is not empty only: unless that line starts as a status line of the client (`_FOOTER`, `src/superclaude/cli/asks/decide_worker.py` line 47) the answer is "no status line found", else the first function reads that line (M-16). The harness keeps passing its raw bytes, decoded. Empty text is "no status line found".

The sequence:

- Budget check: the time left before the job's deadline (`call_timeout`, `src/superclaude/cli/engine/contract.py` line 103) covers `UNSTICK_STEP_BUDGET_S` of Task 6: the whole sequence at 4 s per call, its waits and the time for its log reads (M-14). If not, nothing is recorded and nothing is sent.
- Check A, before the first key: P4 on a fresh read of the log with the record rule of `_RequestRunTracker` (reuse the sweep's reading code, do not copy it); P7 on a fresh listing with `_helper_run_logs` of all logs, where a write after the run's first request, a log whose end holds a tool call without a result and that was last written less than `HELPER_OPEN_CALL_MAX_AGE_S` (7200 s, one named constant; F5 of coord-review2) before the check, an unreadable log or a failed listing stops the step (M-13); P5 on a fresh read of the terminal records and one screen read: exactly one terminal, the same handle as on the scan, no other `*.jsonl` file in the log's folder with a modification time after the run's first request (a failed listing is unknown), the busy check answers busy, and the box is empty by the rule Task 2 wrote from O1. That one rule is used at check A, after clearing and in the tests, on top of `idle_prompt`, which stays unchanged for its other callers (M-02).
- Record the step `escape-1`, then send one Escape.
- Check B: wait `UNSTICK_SETTLE_S = 2`, read the log again (P4, with its one exception for the interrupt notice, without asking the tracker for a current run; the sweep's tracker is not changed, M-08) and the screen again. Test the busy check first. If it answers busy, record `escape-2`, send a second Escape and repeat check B once; a busy answer after the second Escape ends with outcome `still_busy`. Only when it answers not busy, name the box: empty by the rule of check A; equal to the session's last request (its newest record before the run's first request whose `prompt_text` is not empty), both compared as `typed_record` compares them (paste unwrapped, whitespace runs as one space); or anything else. The first two go on to clearing, the third ends with outcome `interrupted_not_resumed` and no key. "No status line found", a dialog or an unreadable screen ends with that outcome too (M-10).
- Record the step `clear`, send the clearing form fixed in Task 2, wait `UNSTICK_SETTLE_S`, read the log (P4) and the screen: `idle_prompt` of `src/superclaude/cli/asks/decide_worker.py` must return true (an empty box, no busy line, the client's prompt as the last thing on the screen), and the empty-box rule of check A must hold (M-02). Anything else ends with outcome `interrupted_not_resumed`.
- Record the step `resume`, then type the fixed resume line in the way fixed in Task 2: one command with its Enter when Task 2 shows that works (F2). When it is text first and Enter after a pause, these are two recorded steps, `resume` and `enter`: after the text, wait `UNSTICK_SETTLE_S`, read the log (P4), then read the screen, and send Enter only when the box holds exactly the fixed resume line (compared as `typed_record` compares them); a new record (M-12), anything else in the box or an unreadable screen ends with `interrupted_not_resumed`, no Enter and no further key (F2).
- Check C: wait `UNSTICK_SETTLE_S`, read the log: the outcome is `resumed` only when the log holds a `user` record at or after the send whose text equals the fixed resume line (`typed_record`, `src/superclaude/cli/asks/decide_worker.py` line 210). Anything else is `interrupted_not_resumed`.

At most 2 Escapes, 1 clearing and 1 resume line per incident, ever. An Escape inside the clearing form counts against the 2; when the form would exceed that, it is not sent and the outcome is `interrupted_not_resumed` (M-11). Every send returns sent, refused or unknown, told apart the way `send_wake` does (`src/superclaude/cli/coord_watch/send.py`); refused before the first Escape closes the incident as `refused`, and unknown on any send closes it as `uncertain`; after the first Escape every stop that is not `resumed`, `still_busy` or `uncertain` is `interrupted_not_resumed`. A failed check A records the failed clause for the ordering of Task 4 and closes nothing. With the switch of Task 6 off, `act.py` runs check A and records `would_act` or the failed clause, and the job sends nothing at all, neither keys nor messages (M-19).

Add `tests/unstick/test_act.py` with a fake runner; no test starts a process. Screen inputs come from the kept screen pictures under `tests/asks/fixtures/decide_screen/` and from Task 2's captures.

Acceptance criteria:
- `tests/unstick/test_act.py` passes and shows that nothing is sent, and which reason is recorded, when at check A: the log gained an `assistant` or `user` record, or holds a message still queued (M-07); the log cannot be read; the run is no longer the current one although no reply came; there are zero or two terminal records or a different handle; another log in the folder was written after the run's first request, or the folder cannot be listed; the screen read fails or is not JSON; the screen is `permission-prompt.json`, `idle-empty.json`, `bare-shell.json` or `shell-after-agent-exit.json`; the screen is `busy-working.json` with a non-empty `draft`; the read does not show an empty box by the rule of Task 2 (M-02); the time left is below the step budget.
- It shows that `busy-working.json` in the empty-box form of that rule (M-02) passes check A through the screen-lines function, that the same screen followed by a shell prompt line does not (M-16), and that the harness tests pass with the shared busy check (`tests/skills/test_api_retry_hang_harness.py`).
- It shows each later check: a reply that arrives after the first Escape stops the step with no further key; a busy answer leads to exactly one second Escape and then `still_busy`; "no status line found" and `permission-prompt.json` after the Escape send no further key and end `interrupted_not_resumed`; the resume line is not typed unless `idle_prompt` is true after clearing, also when the screen is `typed-unsent-text.json`; a log without the matching `user` record ends `interrupted_not_resumed`, and with it `resumed`.
- It shows that a person's new text in the box after the Escape sends no clearing key and ends `interrupted_not_resumed` (M-10).
- A helper write after the run's first request in a workflow folder only, a helper log ending in a tool call without a result last written 7199 s before the check, and a failed helper listing each stop at check A with nothing sent (M-13); the same log last written 7200 s before the check does not stop it (F5 of coord-review2).
- With text and Enter apart, a record that appears between them stops the step with no Enter (M-12). A box that holds anything but exactly the fixed resume line, or an unreadable screen, gets no Enter and no further key and ends `interrupted_not_resumed`; with exactly that line, Enter is sent (F2).
- It shows the excepted notice written after the Escape does not stop the step, and that the same record before the first Escape, or any other `user` record, does (M-08); when Task 2 observed no notice, it shows only that any `user` record does (R3-1).
- It shows the order "record, then send" for every key: when the fake runner raises on the Escape, the state already holds `escape-1`.
- It shows the caps: never a third Escape, counting those inside the clearing form (M-11), never a second clearing or resume line, and an unknown result on any send closes the incident as `uncertain`.
- With the switch off the fake runner receives only read commands and the record says `would_act`.
- The text typed in every test equals the fixed resume line of `src/superclaude/cli/unstick/policy.py` byte for byte, also when the log and the screen in the test hold other text that starts with `[coordinator`.

## Task 6: Register the sender as an engine job that fits the tick, runs in one checkout and is off by default

Covers: REQ-1264002, REQ-1264006

Depends on: Task 5

First, before the job is added to `MODULES` (F2; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", B1 and B5, and "Revision 2: the budget is 300 seconds", which replaces the numbers, F3): set `TICK_BUDGET_S` (`src/superclaude/cli/engine/registry.py` line 19) and `TERM_AFTER_S` (`src/superclaude/cli/engine/worker.py` line 55, the value that kills) to 300.0; `TICK_OVERHEAD_S` stays 30. Update every test, code comment, docstring and document that states the 240 s tick budget or the 210 s usable time: `tests/engine/test_worker.py` line 177; `tests/engine/test_registry.py` lines 27 to 33 and 84 to 91; `tests/engine/test_workspace.py` lines 218 to 231 and 272 to 279; `src/superclaude/cli/engine/registry.py` line 38; the comments at `src/superclaude/cli/asks/module.py` line 441 and `src/superclaude/cli/coord_watch/module.py` line 150; `docs/developer-guide/sweep-engine.md` line 56; `docs/developer-guide/sweep-engine-runbook.md` line 109; `docs/user-guide/cli-groups.md` line 187; `docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md` lines 217 and 237. Search for `240` and `210` to find any other; a 240 that is not the tick's (the issue watcher's cycle deadline, the change watcher's 240 s between two sightings) stays.

Add `src/superclaude/cli/unstick/module.py` with a module object and a `SPEC` in the shape of the watcher's (`src/superclaude/cli/coord_watch/module.py` line 146): `name="unstick"`, `trigger="engine-tick"`, `needs=("sweep",)`, an `Allowlist` built from the Task 1 policy only. Add it to `MODULES` in `src/superclaude/cli/engine/registry.py` after the watcher. Per tick the job does, in this order: close unfinished incidents (below); then, only if the time left covers `UNSTICK_STEP_BUDGET_S`, act on at most one candidate, the first in Task 4's order; then, with the time left, send the messages of Task 7 that are still owed, so that message work can never stop the sending (M-05). A message there is no time for is sent on a later tick; it is not part of the keyed sequence.

Seconds. The keyed sequence of Task 5 has at most 10 terminal calls: one screen read at check A, Escape, read, second Escape, read, clearing, read, and the line (one call, or three if Task 2 fixed text and Enter apart: the text, the screen read before Enter, Enter, F2); plus 4 settle waits of 2 s, 5 when text and Enter are apart. At 4 s per call that is 10 x 4 + 10 = 50 s of calls and waits at most (M-12, M-14). Write the exact count for the sequence Task 2 fixed into `./artifacts/t6-seconds.md`. `UNSTICK_STEP_BUDGET_S` is that count plus a stated time for the log reads and helper listings of the sequence: their number times the time one read of a 32 MiB log takes on this machine, measured and recorded there, rounded up. The job's `timeout_s` is that value plus a margin of 6 s for what runs before the sequence (M-14). The job's `timeout_s` is at most 65 s (F4): the tick has 300 s, of which 30 are overhead, 100 the sweep, 45 the asks job (`src/superclaude/cli/asks/module.py` line 441) and 60 the watcher (`src/superclaude/cli/coord_watch/module.py` line 150), checked by `validate` in `src/superclaude/cli/engine/registry.py`. No job limit is lowered and the limit per call stays 4 s. A counted `timeout_s` above 65 s ends the task blocked with the numbers; neither the budget nor another limit is changed further. `./artifacts/t6-seconds.md` also counts the message work: the lookup's read of the repository name, each page of the Run list and the send (M-05).

No continuation. The first Escape is sent only when the time left covers `UNSTICK_STEP_BUDGET_S` (Task 5's budget check). On each tick, before anything else, every incident in the state that has a recorded step and no final outcome is closed as `interrupted_not_resumed` when its first step is `escape-1` or later, and reported by Task 7; nothing is sent for it.

One sender per project. The engine state is kept per checkout (`root_key`, `src/superclaude/cli/engine/state.py` lines 127 to 129), while a sweep covers the main checkout and its worktrees (`src/superclaude/cli/sweep/scope.py` lines 34 to 43). The job sends only when the checkout it runs for is the project's main checkout (`ProjectScope.main` equals the root); in any other checkout, and when the scope is unknown, it runs with sending off.

Switch. The job sends only when the environment variable `SUPERCLAUDE_UNSTICK_SEND` in the engine's process holds the absolute path of this project's main checkout; in every other case sending is off. One value therefore switches on one project, also when one engine start serves every project of a workspace with one environment (M-15).

Sweep output. Only a missing or unusable sweep output gives no candidate. A degraded output (`src/superclaude/cli/sweep/module.py` lines 356 to 362) is used row by row: P3's `log_complete` decides for each row. A tick with no candidate writes no output line and no attempt record; it does store the marks of this scan. The job's output payload names the outcome of the tick and never holds log or screen text.

Update `tests/engine/test_registry_modules.py` (the 235 s assertion), and extend `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_import_boundaries.py`, `tests/engine/test_callsite_inventory.py` and `tests/engine/test_callsite_static.py` as each requires for a new job. Add `tests/unstick/test_module.py`.

Acceptance criteria:
- `tests/engine/` passes; the registry test states the new sum, at most 300, with the job's `timeout_s` at most 65 and the sweep, asks and watcher limits unchanged; `./artifacts/t6-seconds.md` gives the call count of the fixed sequence, the measured read time (M-14) and the resulting `timeout_s`; or it gives the numbers above 65 s and says the task ended blocked (F4).
- `tests/unstick/test_module.py` passes and shows: with the variable unset, empty, `1`, a relative path or another project's main checkout nothing is sent; with this main checkout's absolute path one candidate is acted on per tick, and of two projects of one workspace only the named one sends; with that path in a worktree checkout and with an unknown scope nothing is sent (M-15).
- A test starts the job with its real `timeout_s`, spends the margin before the sequence and reaches the first Escape (M-14).
- It shows: a missing or unusable sweep output yields no candidate; a degraded output with one row whose `log_complete` is true on two scans yields that row as a candidate, and a row whose own log was not read is not one.
- It shows over two ticks: the first tick with a newly marked session writes no output line and no attempt record and stores the mark; the second makes it a candidate; an unchanged incident with a final outcome causes no output on later ticks.
- It shows: an incident left with `escape-1` and no outcome by a simulated crash is closed as `interrupted_not_resumed` and reported on the next tick, with no key sent; an incident whose time left was too short has no recorded step and is a candidate again.
- The import boundary test shows `src/superclaude/cli/sweep/` and `src/superclaude/cli/coord_watch/` do not import `src/superclaude/cli/unstick/`, and the allowlist isolation test shows the sender's forms are in no other job's list.
- Start state: engine tick started by cron, fresh process, no Run bound, `SUPERCLAUDE_UNSTICK_SEND` unset; id: session id and terminal handle from the object `detail.request_loop` in the sweep job's output of the same tick; lookups: 0; expected: the job ends with sending off, starts no send command and records at most `would_act` or the failed clause, with no message (M-19); evidence: ./artifacts/t6-start.md

## Task 7: Record every final outcome, show it in the sweep report and tell the coordinator once

Covers: REQ-1264002, REQ-1264005

Depends on: Task 6

Decision stated here, as `./source.md` correction 9 requires: the source's first wording asked for the report "through the sweep report and the existing wake". The existing wake covers worker rows only, so it cannot report a coordinator session or a session of unknown kind. This plan therefore reports each final outcome in two ways that cover every kind of session.

Record. Final outcomes are `resumed`, `interrupted_not_resumed`, `still_busy` (the limit of 2 Escapes was reached), `uncertain` and `refused`. A candidate whose check A failed gets the entry `not_sent` with the failed clause; it is not final (the incident can be a candidate again), it is written once per incident and per failed clause, it is shown in the sweep report like the others, and it gets one message per incident, for its first entry only. Each is written to the sender's state (Task 4) and, as one line of JSON per outcome, appended to `outcomes.jsonl` in the job's state folder: incident key, row id, kind, outcome, count of Escapes, whether the resume line was typed, step times. No log or screen text.

Sweep report. `src/superclaude/cli/sweep/report.py` gains a short list, "Recent recovery outcomes", after the place of the section "Sessions in a request loop" (`REQUEST_LOOP_HEADING`, line 687): every line of `outcomes.jsonl` of the same checkout's engine state written in the last 24 hours (each line holds its time), whether or not the session is still marked, also when no row is marked. The list says it can be up to 1800 s old, because a quiet tick reuses the last report (M-04). Reading that file sends nothing and adds no command to the sweep's list. A missing file is normal and gives no list and no line; an unreadable file gives one line that says the sender's record could not be read (M-18). Add to `REQUEST_LOOP_LIMITS` (line 699) the sentences: a session the sweep did not read completely is not helped; a session with no single recorded terminal is reported and never typed into; a helper-only loop is never acted on. The list is in neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` (M-04).

Message. After an incident reaches a final outcome, the job sends, at the place in the tick that Task 6 fixes, one status message to the coordinator Run of the checkout with the Task 1 report form, found with `find_coordinator_run` (`src/superclaude/cli/coord_watch/target.py` line 66; reuse it and its read commands, adding those read forms to the sender's list and its allowlist test). `find_coordinator_run` gains two optional parameters, its runner and its per-call limit, whose defaults leave its present callers unchanged; the sender passes its `checked_runner` and `UNSTICK_CALL_TIMEOUT_S`. An `unreadable` result keeps the message owed (M-05). The subject starts with `[UNSTICK]`; the body names the row id, the kind, the outcome, the count of Escapes and whether the resume line was typed. The message is recorded before it is sent and is sent once: an unknown send result is not retried. When no coordinator Run is found, the outcome stays in the record and in the sweep report, and nothing is sent. `report_only` rows (Task 4) get no message from the sender: the sweep report section already lists them. With the switch off the job sends no message, and an entry written while it is off never owes one (M-19).

Acceptance criteria:
- `tests/unstick/test_module.py` passes with added cases: one record line and one message per final outcome and none on later ticks; `still_busy` after two Escapes is reported and no key is sent on any later tick, also when the row stays marked for 10 more scans; an unknown result of the message send is not retried; no Run found sends nothing and keeps the record.
- It shows an unreadable Run lookup keeps the message owed, and a lookup that keeps failing does not stop the acting step (M-05).
- A test asserts that the record line, subject, body and payload built from a row whose log and screen hold marker text contain none of that text.
- Tests under `tests/sweep/` show: the list shows the outcomes of the last 24 hours, for marked and unmarked sessions; an action on one tick and a cleared mark on the next still shows the outcome, with and without a coordinator Run (M-04); with no file the report equals today's apart from the new sentences of the limits, and an unreadable file gives the one line (M-18); the new sentences are in the printed limits; the quiet-tick fingerprint does not change when an outcome line is appended.
- It shows: with the switch on, a candidate whose check A fails on 5 ticks in a row for the same clause gives one `not_sent` record line and one message; a second, different failed clause gives a second line and no second message. With the switch off the same failing check writes its record and sends no message and no key (M-19).
- `tests/engine/test_allowlist_unstick.py` passes with the added read forms and still rejects every other command; `tests/engine/test_allowlist_sweep.py` passes unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/registry.py:13

## Phase 4: The rules that allow it

## Task 8: Add the narrow exception to the worker contract and the coordinator rules, with a regression test

Covers: REQ-1264004

Depends on: Task 6

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one section, "Request-loop recovery", that states the proof rule P1 to P9 of the Constraints in full, the limits (2 Escapes, 1 clearing, 1 resume line per incident, unknown is spent, one attempt per session until it has had a reply), the fixed resume line of `src/superclaude/cli/unstick/policy.py`, that only the engine job `unstick` may do this, only from the main checkout and only with its switch on, and its reach in plain words: it acts on a session with exactly one recorded terminal, whatever its kind; a session with no recorded terminal, which is how the sweep sees most sessions a person started, is reported and never typed into; a `helper_hung` row is never touched. Quote the owner: owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B1 - yes.  For all sessions, engine job". Then make the four rules that forbid it today point at that section as their one exception, changing nothing else in them: the input veto ("never interrupt; never type into a busy", line 202), the sentence that the observer and the sweep never type (line 234; they still do not, the sender is a separate job), "Protected sessions and waits" (line 238) and "A person-started session is never messaged" (line 160). The S12 row (line 192) and the "API-error continuation" paragraph keep their wording; add one sentence there that says S12 is the idle-at-prompt case and the new section is the busy case, and that neither widens the other.

Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md` at the rule "Interrupt a worker or answer any of its permission prompts": the coordinator session itself still never interrupts; add that the engine's `unstick` job may, under the contract section, and that the coordinator reads its `[UNSTICK]` report and does not repeat the attempt. Use installed paths (`~/.claude/WORKER-CONTRACT.md`) in these primitives, never a `src/superclaude/` path. Mirror any copy of these files under `plugins/superclaude/` if one exists. Run `make sync-dev` and `make verify-sync`.

Add `tests/core/test_request_loop_recovery_contract.py`.

Acceptance criteria:
- The new test passes and asserts, from the text of the three files: the contract section exists and names each of P1 to P9, the limits, the reach sentence and the fixed resume line (compared with the literal in `src/superclaude/cli/unstick/policy.py`, so the two cannot drift); each of the four rules carries the pointer to the section; the S12 row and the "API-error continuation" paragraph still hold their pre-change sentences (compared with a copy of those sentences kept in the test); the coordinator skill and command still say the coordinator never interrupts a worker.
- The new test also asserts both cases by behaviour, with the code of Tasks 4 and 5: a busy session that meets P1 to P9 is acted on; a session idle at a prompt after an API error (screen `idle-empty.json`) is not acted on by the sender, with the reason that P5 failed.
- `make verify-sync` passes; every test file under `tests/` that reads `WORKER-CONTRACT.md`, directly or through a helper, passes (find them with a search for the file name and for the helpers that load it, and list them in `./artifacts/t8-contract-tests.md`); `grep -rn 'src/superclaude' src/superclaude/skills/sc-coordinator-protocol src/superclaude/commands/coordinator.md` shows no new hit.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:234

## Phase 5: Documents and what stays open

## Task 9: Document the job, the proof rule, the switch and the supervised live run as text for a person

Covers: REQ-1264007

Depends on: Task 7, Task 8

Edit `docs/developer-guide/sweep-engine.md`: a section on the `unstick` job (what it reads, the proof rule P1 to P9, the sequence with its checks, the limits, the record and the report, the switch `SUPERCLAUDE_UNSTICK_SEND`, which names the one main checkout that sends (M-15), the main-checkout rule, the seconds of Task 6, that the sweep and the watcher stay read-only). It names every limit: one run on one client version on a scripted gateway stands behind the key behaviour (Task 2); the busy check and `idle_prompt` read screen text that a client update can change, in which case a check fails and nothing is sent; a session the sweep did not read completely is not helped; a session with no single recorded terminal is reported only; helpers are never acted on, and a parent whose helper wrote since the run began, or whose helper log ends in a tool call without a result and was last written less than 7200 s before the check, is not touched, a safe-side rule whose need was not observed (M-13); a helper silent for more than 2 hours inside one tool call can be interrupted along with its parent (F5 of coord-review2); a session can end interrupted and not resumed, which is reported; one attempt per session until it has had a reply.

Edit `docs/developer-guide/sweep-engine-runbook.md`: a new entry "Supervised live run of the request-loop sender", written as steps for a person after the owner's go, with its pass condition (a real hung session shows outcome `resumed` and returns to accepting instructions), its fail action, the rollback (remove the variable from the cron line), and a results-table row that reads "Not run". The entry is text; nothing in it is run by this plan. Keep `tests/engine/test_runbook.py` passing.

Write `./artifacts/t9-not-built.md`: the sender is built and off; switching it on and the supervised live run on a real hang are not done and need the owner's go in chat; the pull request therefore refers to issue 1264 and does not close it. It also lists, for the coordinator, the reach limit of the Constraints in one sentence.

Acceptance criteria:
- `docs/developer-guide/sweep-engine.md` states each of P1 to P9 and the limits in the same terms as the contract section of Task 8, and names every limit listed above.
- The runbook entry exists with pass condition, fail action and rollback, its results row reads "Not run", and `tests/engine/test_runbook.py` passes.
- `./artifacts/t9-not-built.md` names the two open items and why, and the reach limit; no document of this task says the sender is enabled, live or verified on a real hang.
- `make lint` and `make verify-sync` pass.

## After merge

- Task 9: the supervised live run on a real hung session shows Escape and the resume line bring it back to accepting instructions; why after merge: it needs the merged job on the machine's cron tick and the owner's go in chat; runs: the coordinator with the owner present; check: the runbook entry "Supervised live run of the request-loop sender"; expected: its pass condition is met and the results row is updated
