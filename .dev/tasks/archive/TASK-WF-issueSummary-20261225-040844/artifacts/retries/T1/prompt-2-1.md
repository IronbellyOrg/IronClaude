6d2603299ea5e7a43321c58515148b7c208cd50b
Review one task for spec compliance.

Task brief: 
## Task 1: Build a hang reproduction harness and keep its captures as fixtures

Add `tests/skills/api_retry_hang_harness.py` and the fixture folder `tests/skills/fixtures/api_retry_hang/` with a `PROVENANCE.md`, following the layout of `tests/skills/fixtures/api_error_halt/PROVENANCE.md`. The harness starts a local scripted gateway with a dummy credential (no model is called and nothing is paid) and one throwaway interactive Claude Code session in a pseudo-terminal that the harness itself owns. The session belongs to the harness and to no agent or person, so none of the three owner decisions applies to it.

The gateway has three behaviours and a control file that switches between them while it runs: `error` (every request gets a retryable server error), `silent` (the request is accepted and never answered) and `answer` (every request gets one short fixed valid answer). A fourth, `tool_request`, returns one fixed valid answer holding one tool call: a shell command that needs permission, or the question tool, as a word in the control file chooses (M-10). The harness runs two hang scenarios, one starting in `error` and one starting in `silent`. In each it saves the session log and the raw terminal bytes at these marks: before the request; during the hang; after one Escape byte (a second one only when the first leaves the session busy, sent after the settle time below); after the control file is switched to `answer` and the fixed resume prompt is typed. The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all, and the harness writes down how many seconds each attempt stayed silent and the type and subtype of the record that ended the silence. It calls a number a request timeout only when that record is a retry record (M-01). It also saves a copy of the session log at the first retry record; when the client ended the run before the capture ended, the checks of Tasks 2 and 3 parse that copy (N-02). A further gateway behaviour `slow` (a valid answer sent in small pieces over 20 minutes) is run in a third scenario, one `error` answer and then `slow` (M-01). The harness also writes down how long after an Escape the terminal bytes stop changing (the settle time used by Task 8).

This is the one small real test the coordinator asked for before the build. If the launch guard refuses to start the process, the executor asks the coordinator to run `uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang` and waits for the captures; Tasks 2 and 3 do not start without them.

Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the two hang scenarios, one session log, its first-retry copy if any (N-02), and the terminal captures of the four marks, and `PROVENANCE.md` names the CLI version, the date, the flags and which file is which.
- `./artifacts/t1-escape-reaction.md` states for each scenario, from the captures and not from expectation: which record types and subtypes the log gained during the hang (field names only), the seconds each attempt stayed silent or the words `no retry record`, for the `slow` scenario the longest stretch without an assistant or user record during the healthy reply (when that is 900 seconds or more the mark cannot tell a slow healthy reply from a hang, the file and the sweep report section say so, and Tasks 5 to 9 are not built) (M-01) (a possible result when the client writes no record until the reply ends; report it to the coordinator as a finding) (N-03), whether the capture reaches the mark under the test of Task 3 (M-02), whether Escape returned the session to an empty prompt, how many Escapes that took, the settle time, and whether the session answered the resume prompt after the switch to `answer`.
- A unit test of the gateway shows the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, and that `tool_request` returns each of the two tool calls (M-10).
- If a scenario writes no record during the hang, the file says so in one sentence; Task 3 then treats that kind of hang as not detectable from the log and the sweep report says so.
- If Escape does not return the session to a prompt in either scenario, the file says so, the result is reported to the coordinator as a finding, and Tasks 5 to 9 are not built whatever the owner answers.
- When neither the executor nor the coordinator could run the harness, the file's first line is `not run` with the refusal text, and no later task is started.
(AC ids: T1.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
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
Start sha: 6d2603299ea5e7a43321c58515148b7c208cd50b
Diff against the start snapshot: 
The task changed no tracked file: `git diff <start sha>` is empty for tracked paths. Every file below is new (untracked, absent from the start snapshot), so its full current content is the diff. Read each one at its absolute path.

New files under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ :
- tests/skills/api_retry_hang_harness.py
- tests/skills/test_api_retry_hang_harness.py
- tests/skills/fixtures/api_retry_hang/PROVENANCE.md
- tests/skills/fixtures/api_retry_hang/run.json
- tests/skills/fixtures/api_retry_hang/error-1-before.pty
- tests/skills/fixtures/api_retry_hang/error-2-hang.pty
- tests/skills/fixtures/api_retry_hang/error-3-after-escape.pty
- tests/skills/fixtures/api_retry_hang/error-4-after-resume.pty
- tests/skills/fixtures/api_retry_hang/error-session.jsonl
- tests/skills/fixtures/api_retry_hang/error-after-escape.jsonl
- tests/skills/fixtures/api_retry_hang/error-final.jsonl
- tests/skills/fixtures/api_retry_hang/error-result.json
- tests/skills/fixtures/api_retry_hang/silent-1-before.pty
- tests/skills/fixtures/api_retry_hang/silent-2-hang.pty
- tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty
- tests/skills/fixtures/api_retry_hang/silent-4-after-resume.pty
- tests/skills/fixtures/api_retry_hang/silent-session.jsonl
- tests/skills/fixtures/api_retry_hang/silent-after-escape.jsonl
- tests/skills/fixtures/api_retry_hang/silent-final.jsonl
- tests/skills/fixtures/api_retry_hang/silent-result.json
- tests/skills/fixtures/api_retry_hang/slow-1-before.pty
- tests/skills/fixtures/api_retry_hang/slow-2-after-reply.pty
- tests/skills/fixtures/api_retry_hang/slow-session.jsonl
- tests/skills/fixtures/api_retry_hang/slow-result.json
- .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
- .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/false-mark-count.py
- .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/false-mark-count-30d.txt
- .dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/false-mark-count-helpers-3d.txt

The reference layout the task names is tests/skills/fixtures/api_error_halt/PROVENANCE.md (already in the start snapshot).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:29:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changed no existing symbol; every file is new, so there is no dependent outside the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
index 9e6c36afe..fbfefd214 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md
@@ -1,40 +1,57 @@
 # Task 1: what the hang captures show
 
-Run by the coordinator on 2026-12-25, 04:41 to 05:22 UTC, exit code 0 (coordinator message msg_572a0a574531), with Claude Code 2.1.358. The executor's launch guard refused to start the process, so the coordinator ran the one named command. Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.
+Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the coordinator's message gives 05:44 as its start. The executor's launch guard refused to start the process, so the coordinator ran the one named command. This is the second run: the first one (04:41 to 05:22 UTC, coordinator message msg_572a0a574531) was made with two harness faults that review r1-1 found (`./retries/T1/review-1.md`), and its captures were overwritten by this run. Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.
 
 ## Scenario `error` (every request gets HTTP 500)
 
-- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl`).
-- Seconds each attempt stayed silent: no retry record. The log holds 11 `api-request` records between 04:42:00 and 04:45:01, 0.7 to 40 seconds apart. No number here is a request timeout, because no silence was ended by a retry record.
-- The client ended the run itself 181 seconds after the request, with an assistant record whose model is `<synthetic>` (the error notice). The terminal showed `retrying in <n>s · attempt <k>/10` up to attempt 10/10, then `Send a message to try again` (`error-2-hang.pty`).
-- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 181 seconds, far under 900.
-- Escape: the session was already at an empty prompt when the two Escape bytes were sent 40 minutes after the request. Neither changed a terminal byte or added a log record (`error-3-after-escape.pty` is byte-identical to `error-2-hang.pty`). This scenario therefore says nothing about Escape in a busy session. Settle time: not measurable, no byte followed.
-- Resume prompt after the switch to `answer`: answered (assistant record with model `claude-opus-5-6` at 05:22:00, `error-final.jsonl`).
-- Not explained: 33 requests reached the gateway before the switch and the log accounts for 11 attempts; the source of the others was not identified.
+- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant` (`error-result.json`, `error-session.jsonl`).
+- Seconds each attempt stayed silent: no retry record. The log holds 11 `api-request` records between 05:41:41.789 and 05:44:40.875, 0.6 to 38.6 seconds apart. No number here is a request timeout, because no silence was ended by a retry record.
+- The client ended the run itself 180.2 seconds after the request, with an assistant record whose model is `<synthetic>` (the error notice). The terminal showed `attempt <k>/10` up to 10/10, then `Send a message to try again` (`error-2-hang.pty`).
+- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 180.2 seconds, far under 900.
+- Escape: the session was already at an empty prompt, so the harness sent one Escape byte only (06:21:40.954). The terminal gained 12 bytes and the log gained no record (`error-after-escape.jsonl` is byte-identical to `error-session.jsonl`). This scenario says nothing about Escape in a busy session.
+- Resume prompt after the switch to `answer`: answered (user record at 06:21:46.965, assistant record with model `claude-opus-5-6` at 06:21:47.028, `error-final.jsonl`).
+- Not explained: 34 requests reached the gateway before the switch and the log accounts for 11 attempts; the source of the others was not identified.
 
 ## Scenario `silent` (every request is accepted and never answered)
 
-- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl`).
-- Seconds each attempt stayed silent: no retry record. The log holds 8 `api-request` records, 305 to 344 seconds apart (04:42:00, 04:47:05, 04:52:10, 04:57:17, 05:02:25, 05:07:39, 05:13:00, 05:18:44). No number here is called a request timeout, because no silence was ended by a retry record. The terminal did show `Request timed out · retrying in <n>s · attempt <k>/10`, reaching attempt 7/10 after 40 minutes (`silent-2-hang.pty`).
+- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request` (`silent-result.json`, `silent-session.jsonl`).
+- Seconds each attempt stayed silent: no retry record. The log holds 8 `api-request` records, 304.9 to 340.8 seconds apart (05:41:41, 05:46:46, 05:51:52, 05:56:58, 06:02:07, 06:07:20, 06:12:40, 06:18:21). No number here is called a request timeout, because no silence was ended by a retry record. The terminal did show `Request timed out · retrying in <n>s · attempt <k>/10`, reaching attempt 7/10 after 40 minutes (`silent-2-hang.pty`).
 - The session was busy for the whole 40 minutes: the last frame of the hang capture shows `esc to interrupt`, and the log holds no assistant or user record after the request.
 - Reaches the mark under the test of Task 3: no. This is a real hang of 40 minutes, and the log holds no retry record, so the fixed test of Task 3 does not see it.
 - This kind of hang writes no retry record, so it is not detectable from the log by the retry-record test.
-- Escape: two Escape bytes were sent. Neither changed a terminal byte or added a log record within 5 seconds (`silent-3-after-escape.pty` is byte-identical to `silent-2-hang.pty`), so the second one was sent. The log gained the interrupt notice (a `user` record) at 05:22:01.446, when the first characters of the resume prompt arrived, and the terminal then showed `Interrupted · What should Claude do instead?` (`silent-4-after-resume.pty`). So in this pseudo-terminal a bare Escape byte did not return the session to an empty prompt by itself; it took effect only when further input followed.
-- How many Escapes that took: two were sent, and neither had an observable effect alone.
-- Settle time: not measurable. No terminal byte followed either Escape, so the capture gives no settle time for Task 8.
-- Side effect: the first two characters of the resume prompt were lost. The log records the prompt as `oordinator] The model request was stuck ...` (`silent-final.jsonl`), so the pending Escape byte and the following `[c` were read as one escape sequence. A resume prompt that starts with `[` directly after a bare Escape byte is therefore unsafe as tested.
-- Resume prompt after the switch to `answer`: answered (assistant record with model `claude-opus-5-6` at 05:22:02).
+- Not explained: 16 requests reached the gateway before the switch and the log holds 8 `api-request` records; five attempts arrived as two requests 0.2 to 1.1 seconds apart.
+- Escape returned the session to a prompt that accepts input, but not to an empty one. After the Escapes the terminal no longer shows `esc to interrupt`; the text of the original prompt (`Reply with the single word OK.`) is back in the input box with the hint `esc again to clear` (`silent-3-after-escape.pty`). The log gained no record: `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`, so no interrupt notice was written.
+- How many Escapes that took: two were sent, at 06:21:40.850 and 06:21:46.057. The harness sent the second because the log showed no user record after the first. The one capture was taken after both, so it does not show whether the first alone ended the busy state.
+- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json`).
+- Resume prompt after the switch to `answer`: answered. The typed resume prompt was appended to the prompt text that Escape had put back, so the user record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` and the assistant record with model `claude-opus-5-6` follows at 06:21:53.103 (`silent-final.jsonl`). No character of the resume prompt was lost.
+- Difference from the first run: there the Escapes and the resume prompt went out with no wait between them, an interrupt notice was written and the resume prompt lost its first two characters (`./retries/T1/review-1.md`, finding F1.2). With a real wait neither happened.
+- For a later sender, not built here: after Escape in this state the original prompt is in the input box, so anything typed next is added to it and the session sends the original request again together with the typed text.
 
 ## Scenario `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes)
 
-- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl`). No retry record, although the first request got HTTP 500.
-- Longest stretch without an assistant or user record during the healthy reply: 1200.1 seconds (`slow-result.json`). The client wrote the one assistant record only when the reply ended.
-- That is 900 seconds or more, so the mark cannot tell a slow healthy reply from a hang. The sweep report section says so, and Tasks 5 to 9 are not built.
+- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant`, `system/turn_duration` (`slow-result.json`). No retry record, although the first request got HTTP 500.
+- The log holds exactly one `api-request` record (05:41:41.791) and one assistant record (06:01:41.898, model `claude-opus-5-6`). The client wrote the assistant record only when the reply ended.
+- Longest stretch without an assistant or user record during the healthy reply: 1200.2 seconds (`slow-result.json`).
+- Reaches the mark under the test of Task 3: no. The log holds no retry record.
+- 1200.2 seconds is 900 or more, so by the plan's rule the mark cannot tell a slow healthy reply from a hang, the sweep report section says so, and Tasks 5 to 9 are not built.
+
+## Read-only count over this machine's normal session logs (2026-12-25)
+
+The coordinator asked (message msg_049cbe5f60be) for the rule "repeated `api-request` records with no reply between them" to be run read-only over normal session logs and for the false marks to be counted. The script is `./false-mark-count.py`; its output is `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). It reads only `type`, `timestamp`, `querySource`, `version`, `isSidechain` and `message.model`, and writes nothing.
+
+- Normal logs do hold the record: 1277 session logs with 171,665 `api-request` records (`querySource` `repl_main_thread...` or `sdk`), and 5170 helper logs with 54,668 (`querySource` `agent...`).
+- Plain rule (two or more `api-request` records with no assistant or user record between them, the first at least 900 seconds old): 43 marks in the session logs. 34 of them are false marks: two requests hours or days apart, where the first was interrupted and the session then sat idle until the next prompt. The other 9 are the retry loops below.
+- Rule with a cadence condition (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old at scan time; the hang capture shows 304.9 to 340.8 seconds between attempts): 9 marks, 0 false marks. All 9 are real retry loops of 3 to 11 attempts, on 2026-12-01, 2026-12-06 and 2026-12-08, in Claude Code 2.1.333 to 2.1.337.
+- What happened to those 9 without anyone acting: 4 got a real reply by themselves 15 to 24 minutes after the first request; 4 ended with the client's own error notice (the `<synthetic>` assistant record) after 19 to 48 minutes, each after 11 attempts; in 1 the log ends inside the loop after 30 minutes.
+- Helper logs, 3 days: 0 marks under either rule. No run without a reply there lasts 600 seconds.
+- Limit of this count: it is a replay of finished logs, so "newest request at most 420 seconds old" was computed for every moment inside each run, not at real scan times. Whether a marked session's process was still alive is not in the log and was not checked.
 
 ## Findings reported to the coordinator
 
+Reported on 2026-12-25 in ask msg_3fe071b1fa7e (findings 1, 2, 3 and 5, and a first Escape statement that was wrong), in ask msg_1af4c052996f (that Escape statement withdrawn, second run requested), and in a progress note recorded on task task_7820ae2968d4 after the second run (finding 4 as written here; a progress note is stored on the task and is not delivered as mail, so finding 4 is repeated in the plan approval ask).
+
 1. Claude Code 2.1.358 wrote no retry record in any scenario: not for HTTP 500, not for a request that timed out, not before a slow answer. Session logs of earlier runs on this host do hold retry records (versions 2.1.323 to 2.1.357; in 2.1.356 and 2.1.357 only with the `source` value `connection_retry`), so the record still exists for some failures, but neither reproduced hang produced one.
 2. The one reproduced long hang (`silent`) is not detected by the retry-record test of Task 3.
 3. A healthy reply can write no assistant or user record for 20 minutes, so Tasks 5 to 9 are not built (plan, Task 1 acceptance criteria).
-4. A bare Escape byte did not interrupt the hung session by itself in this pseudo-terminal; the interrupt happened when further input arrived, and the resume prompt lost its first two characters.
-5. One thing the logs do show, outside the approved plan: the hung session wrote a new `api-request` record about every 305 seconds with no assistant or user record between them, and the slow healthy reply wrote exactly one. Using that would be a change of plan and is not built here.
+4. Two Escape bytes, 5 seconds apart, ended the busy state of the hung session. The original prompt came back into the input box, no log record was written, and the resume prompt typed afterwards was appended to that text and answered.
+5. One thing the logs do show, outside the approved plan: the hung session wrote a new `api-request` record about every 305 to 341 seconds with no assistant or user record between them, and the slow healthy reply wrote exactly one. The coordinator passed on the Decide tool's answer to replan detection on that (message msg_049cbe5f60be); it is not built under this plan.
diff --git a/tests/skills/api_retry_hang_harness.py b/tests/skills/api_retry_hang_harness.py
index 7c560d800..ff766507f 100644
--- a/tests/skills/api_retry_hang_harness.py
+++ b/tests/skills/api_retry_hang_harness.py
@@ -350,9 +350,10 @@ class Session:
 
     def wait_quiet(self, quiet_s: float, cap_s: float) -> bool:
         """Wait until no terminal byte arrived for quiet_s; False when cap_s passed first."""
-        deadline = time.time() + cap_s
+        started = time.time()  # quiet time counts from this call, never from before it
+        deadline = started + cap_s
         while time.time() < deadline:
-            if time.time() - self.last_output_at >= quiet_s:
+            if time.time() - max(self.last_output_at, started) >= quiet_s:
                 return True
             time.sleep(0.2)
         return False
@@ -441,12 +442,10 @@ def describe_hang(
     ]
     retries = [r for r in window if is_retry(r)]
     first_retry = _epoch(retries[0]) if retries else None
-    run_end = None
-    if first_retry is not None:
-        for record in window:
-            if ends_run(record) and (_epoch(record) or 0) > first_retry:
-                run_end = record
-                break
+    # The first run-ending record is the typed request; a second one ended the run,
+    # with or without a retry record before it.
+    enders = [r for r in window if ends_run(r)]
+    run_end = enders[1] if len(enders) > 1 else None
     # The current run is the retry records after the newest run-ending record.
     newest_end = max(((_epoch(r) or 0) for r in window if ends_run(r)), default=since)
     current_run = [r for r in retries if (_epoch(r) or 0) > newest_end]
@@ -489,6 +488,9 @@ def describe_hang(
         else None,
         "attempts": attempts,
         "client_ended_run": _kind(run_end) if run_end else None,
+        "client_ended_run_after_prompt_seconds": (
+            round((_epoch(run_end) or 0) - since, 1) if run_end else None
+        ),
         "client_ended_run_after_first_retry_seconds": (
             round((_epoch(run_end) or 0) - first_retry, 1)
             if run_end and first_retry
@@ -633,6 +635,9 @@ def run_scenario(name: str, out: Path, args: argparse.Namespace) -> dict:
             interrupted = any(r.get("type") == "user" for r in gained)
             escapes.append(
                 {
+                    "sent_at": datetime.fromtimestamp(sent_at, timezone.utc).isoformat(
+                        timespec="milliseconds"
+                    ),
                     "settled": settled,
                     "settle_seconds": round(
                         max(session.last_output_at - sent_at, 0.0), 1
@@ -643,11 +648,13 @@ def run_scenario(name: str, out: Path, args: argparse.Namespace) -> dict:
                     "user_record_gained": interrupted,
                 }
             )
-            # Still busy when the terminal keeps changing or the log shows no interrupt record.
+            # A second Escape only when the first left the session busy: the log shows
+            # no interrupt record and the client had not already ended the run.
             if interrupted or result["hang"]["client_ended_run"]:
                 break
         result["escapes"] = escapes
         mark("3-after-escape")
+        save_log("after-escape")
 
         control.write_text("answer")
         resumed_at = time.time()
diff --git a/tests/skills/fixtures/api_retry_hang/PROVENANCE.md b/tests/skills/fixtures/api_retry_hang/PROVENANCE.md
index 9493caf0f..114951d4c 100644
--- a/tests/skills/fixtures/api_retry_hang/PROVENANCE.md
+++ b/tests/skills/fixtures/api_retry_hang/PROVENANCE.md
@@ -1,9 +1,10 @@
 # Retained API retry hang captures
 
-Used by `tests/sweep/test_api_retry.py`. Written by `tests/skills/api_retry_hang_harness.py` (issue 1264).
+Written by `tests/skills/api_retry_hang_harness.py` (issue 1264). The detection tests that will parse these logs are added by a later task of that issue; `tests/skills/test_api_retry_hang_harness.py` tests the harness itself and does not read them.
 
-Source: one run of the harness on 25 December 2026, 04:41 to 05:22 UTC, started by the coordinator with
+Source: one run of the harness on 25 December 2026, 05:41 to 06:21 UTC, started by the coordinator with
 `uv run python tests/skills/api_retry_hang_harness.py --out tests/skills/fixtures/api_retry_hang --claude <the real Claude Code program>`.
+It is the second run; it replaced the captures of a first run made the same day with two harness faults.
 
 - CLI: Claude Code 2.1.358, started per scenario with `--bare --ax-screen-reader --session-id <id>` in a pseudo-terminal the harness owns, against a local scripted gateway with a dummy credential and a fresh configuration folder. No model was called; the answers are scripted.
 - Three scenarios ran side by side, each with its own gateway and session: `error` (every request gets HTTP 500), `silent` (every request is accepted and never answered) and `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes).
@@ -13,9 +14,10 @@ Files, per hang scenario (`error`, `silent`):
 
 - `<scenario>-1-before.pty`: raw terminal bytes before the request was typed.
 - `<scenario>-2-hang.pty`: raw terminal bytes 40 minutes after the request.
-- `<scenario>-3-after-escape.pty`: raw terminal bytes after two Escape bytes (byte-identical to the hang capture in both scenarios).
+- `<scenario>-3-after-escape.pty`: raw terminal bytes after the Escape bytes had settled (one Escape in `error`, whose session was already idle; two in `silent`, 5 seconds apart).
 - `<scenario>-4-after-resume.pty`: raw terminal bytes after the gateway was switched to `answer` and the resume prompt was typed.
 - `<scenario>-session.jsonl`: the session log at the hang mark. This is the log the detection tests parse.
+- `<scenario>-after-escape.jsonl`: the session log after the Escape bytes (byte-identical to `<scenario>-session.jsonl` in both scenarios: Escape wrote no record).
 - `<scenario>-final.jsonl`: the session log after the resume prompt was answered.
 - `<scenario>-result.json`: the harness's measurements.
 
diff --git a/tests/skills/test_api_retry_hang_harness.py b/tests/skills/test_api_retry_hang_harness.py
index 836d0e49c..737b1eed2 100644
--- a/tests/skills/test_api_retry_hang_harness.py
+++ b/tests/skills/test_api_retry_hang_harness.py
@@ -4,6 +4,7 @@ from __future__ import annotations
 
 import json
 import socket
+import time
 import urllib.error
 import urllib.request
 
@@ -12,6 +13,7 @@ import pytest
 from tests.skills.api_retry_hang_harness import (
     TOOL_CALLS,
     Gateway,
+    Session,
     describe_hang,
     longest_gap_without_turn_record,
 )
@@ -141,3 +143,20 @@ def test_longest_gap_without_turn_record():
     base = 1798156800.0
     records = [_record("user", 10), _record("system", 20), _record("assistant", 100)]
     assert longest_gap_without_turn_record(records, base, base + 100) == 90.0
+
+
+def test_run_end_is_found_without_any_retry_record():
+    base = 1798156800.0
+    records = [_record("user", 1), _record("api-request", 2), _record("assistant", 181)]
+    hang = describe_hang(records, [], base, base + 2400)
+    assert hang["retry_records"] == 0
+    assert hang["client_ended_run"] == "assistant"
+    assert hang["client_ended_run_after_prompt_seconds"] == 181.0
+
+
+def test_wait_quiet_counts_from_the_call_not_from_old_output():
+    session = Session.__new__(Session)  # no process: only the wait is under test
+    session.last_output_at = time.time() - 3600
+    started = time.time()
+    assert session.wait_quiet(0.4, 5.0) is True
+    assert time.time() - started >= 0.4

Every capture and result file under tests/skills/fixtures/api_retry_hang/ was replaced by a second run of the harness; three files beside the findings file are new. Stat only (read the files at their paths):
 .../artifacts/false-mark-count-30d.txt             |  19 ++++
 .../artifacts/false-mark-count-helpers-3d.txt      |  10 ++
 .../artifacts/false-mark-count.py                  | 124 +++++++++++++++++++++
 tests/skills/fixtures/api_retry_hang/PROVENANCE.md |   8 +-
 .../fixtures/api_retry_hang/error-1-before.pty     |   2 +-
 .../fixtures/api_retry_hang/error-2-hang.pty       |  18 +--
 .../api_retry_hang/error-3-after-escape.pty        |  20 ++--
 .../api_retry_hang/error-4-after-resume.pty        |  24 ++--
 .../api_retry_hang/error-after-escape.jsonl        |  23 ++++
 .../fixtures/api_retry_hang/error-final.jsonl      |  58 +++++-----
 .../fixtures/api_retry_hang/error-result.json      |  62 +++++------
 .../fixtures/api_retry_hang/error-session.jsonl    |  46 ++++----
 tests/skills/fixtures/api_retry_hang/run.json      | 111 +++++++++---------
 .../fixtures/api_retry_hang/silent-1-before.pty    |   2 +-
 .../fixtures/api_retry_hang/silent-2-hang.pty      |  10 +-
 .../api_retry_hang/silent-3-after-escape.pty       |  14 ++-
 .../api_retry_hang/silent-4-after-resume.pty       |  23 ++--
 .../api_retry_hang/silent-after-escape.jsonl       |  19 ++++
 .../fixtures/api_retry_hang/silent-final.jsonl     |  55 ++++-----
 .../fixtures/api_retry_hang/silent-result.json     |  39 ++++---
 .../fixtures/api_retry_hang/silent-session.jsonl   |  38 +++----
 .../fixtures/api_retry_hang/slow-1-before.pty      |   2 +-
 .../fixtures/api_retry_hang/slow-2-after-reply.pty |  10 +-
 .../fixtures/api_retry_hang/slow-result.json       |   8 +-
 .../fixtures/api_retry_hang/slow-session.jsonl     |  28 ++---
 25 files changed, 487 insertions(+), 286 deletions(-)
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=tests/skills/api_retry_hang_harness.py:355 anchor="the terminal captures of the four marks" chk=y,n,n,y family=escape-wait fix=In wait_quiet, count the quiet time from the later of the last terminal output and the start of the call; wait and re-read the log after each Escape before deciding on a second one; add a small test; rerun the scenarios and replace their captures and results first=A1 origin=new: wait_quiet returns at once when the terminal was already quiet before the Escape was sent, so the hang capture and the after-Escape capture were written milliseconds apart, both Escapes and the resume prompt went out back to back, and no settle time was measured.
F1.2 sev=blocking trigger=B2 ac=T1.AC2 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md:22 anchor=tests/skills/api_retry_hang_harness.py:355 chk=n,y,n,n family=escape-wait fix=Rewrite the Escape statements at lines 11, 22-25 and 39 from a rerun with a real wait covers="whether Escape returned the session to an empty prompt, how many Escapes that took, the settle time" first=A1 origin=new: the file says neither Escape had an effect within 5 seconds and that a bare Escape does not interrupt by itself; none of this was observed, and the interrupt notice at 05:22:01.446 came about 50 ms after the Escapes went out.
F1.3 sev=blocking trigger=B2 ac=scope at=tests/skills/api_retry_hang_harness.py:444 anchor=tests/skills/fixtures/api_retry_hang/error-session.jsonl:23 chk=n,y,n,y family=run-end fix=Detect the run-ending record even when there is no retry record (measure from the prompt time), and regenerate the results first=A1 origin=new: the harness only looks for the end of a run after a first retry record, so error-result.json and run.json say client_ended_run null although the client ended the run at 04:45:01, and a second Escape went to a session that was already idle.
F1.4 sev=blocking trigger=B1 ac=T1.AC2 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md:34 anchor="report it to the coordinator as a finding" chk=y,n,n,n family=finding-report fix=Add the message id and date of the report to the coordinator, after correcting the Escape finding first=A1 origin=new: the heading says the findings were reported, but no record of that report is cited.
F1.5 sev=blocking trigger=B1 ac=T1.AC2 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261225-040844/artifacts/t1-escape-reaction.md:28 anchor="whether the capture reaches the mark under the test of Task 3" chk=y,n,n,n family=slow-mark fix=Add one line to the slow section saying whether this capture reaches the mark first=A1 origin=new: the slow section never answers this for the slow scenario.
Saved-probe re-check hit locations (may be empty): 
tests/skills/api_retry_hang_harness.py:351:    def wait_quiet(self, quiet_s: float, cap_s: float) -> bool:
tests/skills/api_retry_hang_harness.py:547:        session.wait_quiet(3.0, 60.0)
tests/skills/api_retry_hang_harness.py:574:            session.wait_quiet(3.0, 30.0)
tests/skills/api_retry_hang_harness.py:633:            settled = session.wait_quiet(5.0, 30.0)
tests/skills/api_retry_hang_harness.py:668:        session.wait_quiet(3.0, 30.0)
tests/skills/test_api_retry_hang_harness.py:157:def test_wait_quiet_counts_from_the_call_not_from_old_output():
tests/skills/test_api_retry_hang_harness.py:161:    assert session.wait_quiet(0.4, 5.0) is True
tests/skills/api_retry_hang_harness.py:490:        "client_ended_run": _kind(run_end) if run_end else None,
tests/skills/api_retry_hang_harness.py:491:        "client_ended_run_after_prompt_seconds": (
tests/skills/api_retry_hang_harness.py:494:        "client_ended_run_after_first_retry_seconds": (
tests/skills/api_retry_hang_harness.py:653:            if interrupted or result["hang"]["client_ended_run"]:
tests/skills/test_api_retry_hang_harness.py:135:    assert hang["client_ended_run"] is None
tests/skills/test_api_retry_hang_harness.py:138:    assert ended["client_ended_run"] == "assistant"
tests/skills/test_api_retry_hang_harness.py:153:    assert hang["client_ended_run"] == "assistant"
tests/skills/test_api_retry_hang_harness.py:154:    assert hang["client_ended_run_after_prompt_seconds"] == 181.0
tests/skills/fixtures/api_retry_hang/error-result.json:221:    "client_ended_run": "assistant",
tests/skills/fixtures/api_retry_hang/error-result.json:222:    "client_ended_run_after_prompt_seconds": 180.2,
tests/skills/fixtures/api_retry_hang/error-result.json:223:    "client_ended_run_after_first_retry_seconds": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:118:    "client_ended_run": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:119:    "client_ended_run_after_prompt_seconds": null,
tests/skills/fixtures/api_retry_hang/silent-result.json:120:    "client_ended_run_after_first_retry_seconds": null,
3:Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the
26:- Resume prompt after the switch to `answer`: answered. The typed resume prompt was appended to the prompt text that Escape had put back, so the user record at 06:21:5
40:The coordinator asked (message msg_049cbe5f60be) for the rule "repeated `api-request` records with no reply between them" to be run read-only over normal session logs 
49:## Findings reported to the coordinator
57:5. One thing the logs do show, outside the approved plan: the hung session wrote a new `api-request` record about every 305 to 341 seconds with no assistant or user re
10:- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 180.2 seconds, far under 900.
20:- Reaches the mark under the test of Task 3: no. This is a real hang of 40 minutes, and the log holds no retry record, so the fixed test of Task 3 does not see it.
35:- Reaches the mark under the test of Task 3: no. The log holds no retry record.

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
