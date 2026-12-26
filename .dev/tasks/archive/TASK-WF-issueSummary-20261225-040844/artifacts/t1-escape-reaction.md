# Task 1: what the hang captures show

Run by the coordinator on 2026-12-25 with Claude Code 2.1.358, exit code 0 (coordinator message msg_a8ba2ed2b6a0). The file times put the run at 05:41 to 06:21 UTC; the coordinator's message gives 05:44 as its start. The executor's launch guard refused to start the process, so the coordinator ran the one named command. This is the second run: the first one (04:41 to 05:22 UTC, coordinator message msg_572a0a574531) was made with two harness faults that review r1-1 found (`./retries/T1/review-1.md`), and its captures were overwritten by this run. Every statement below is read from the files in `tests/skills/fixtures/api_retry_hang/`; nothing is from expectation.

## Scenario `error` (every request gets HTTP 500)

- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant` (`error-result.json`, `error-session.jsonl`).
- Seconds each attempt stayed silent: no retry record. The log holds 11 `api-request` records between 05:41:41.789 and 05:44:40.875, 0.6 to 38.6 seconds apart. No number here is a request timeout, because no silence was ended by a retry record.
- The client ended the run itself 180.2 seconds after the request, with an assistant record whose model is `<synthetic>` (the error notice). The terminal showed `attempt <k>/10` up to 10/10, then `Send a message to try again` (`error-2-hang.pty`).
- Reaches the mark under the test of Task 3: no. The log holds no retry record, and the turn ended after 180.2 seconds, far under 900.
- Escape: the session was already at an empty prompt, so the harness sent one Escape byte only (06:21:40.954). The terminal gained 12 bytes and the log gained no record (`error-after-escape.jsonl` is byte-identical to `error-session.jsonl`). Settle time: 0.0 seconds (`error-result.json`). This scenario says nothing about Escape in a busy session.
- Resume prompt after the switch to `answer`: answered (user record at 06:21:46.965, assistant record with model `claude-opus-5-6` at 06:21:47.028, `error-final.jsonl`).
- Not explained: 33 requests reached the gateway before the switch (`error-result.json`) and the log accounts for 11 attempts, which is three requests per logged attempt; why the client sends three was not identified.

## Scenario `silent` (every request is accepted and never answered)

- Record kinds the log gained during the hang: `user`, `attachment`, `api-request-shape`, `api-request` (`silent-result.json`, `silent-session.jsonl`).
- Seconds each attempt stayed silent: no retry record. The log holds 8 `api-request` records, 304.9 to 340.8 seconds apart (05:41:41, 05:46:46, 05:51:52, 05:56:58, 06:02:07, 06:07:20, 06:12:40, 06:18:21). No number here is called a request timeout, because no silence was ended by a retry record. The terminal did show `Request timed out · retrying in <n>s · attempt <k>/10`, reaching attempt 7/10 after 40 minutes (`silent-2-hang.pty`).
- The session was busy for the whole 40 minutes: the last frame of the hang capture shows `esc to interrupt`, and the log holds no assistant or user record after the request.
- Reaches the mark under the test of Task 3: no. This is a real hang of 40 minutes, and the log holds no retry record, so the fixed test of Task 3 does not see it.
- This kind of hang writes no retry record, so it is not detectable from the log by the retry-record test.
- Not explained: 16 requests reached the gateway before the switch and the log holds 8 `api-request` records, which is two requests per logged attempt; why the client sends two was not identified. The result file keeps no request times, only the seconds from each request to the next log record.
- Escape returned the session to a prompt that accepts input, but not to an empty one. After the Escapes the terminal no longer shows `esc to interrupt`; the text of the original prompt (`Reply with the single word OK.`) is back in the input box with the hint `esc again to clear` (`silent-3-after-escape.pty`). The log gained no record: `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`, so no interrupt notice was written.
- How many Escapes that took: one. Two were sent, at 06:21:40.850 and 06:21:46.057, because the harness of that run waited for a user record in the log, and Escape writes none. The capture keeps the terminal bytes in order: the first redraw after the hang drops `esc to interrupt` and puts the prompt text back, and the hint `esc again to clear` comes only after that, as the answer to the second Escape on a prompt that already held text (`silent-3-after-escape.pty`). So the first Escape alone ended the busy state and the second went to an idle prompt. The harness now decides from the newest status line of the terminal (`terminal_busy`); the kept captures were made with the old rule.
- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json`).
- Resume prompt after the switch to `answer`: answered. The typed resume prompt was appended to the prompt text that Escape had put back, so the user record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` and the assistant record with model `claude-opus-5-6` follows at 06:21:53.103 (`silent-final.jsonl`). No character of the resume prompt was lost.
- Difference from the first run: there the Escapes and the resume prompt went out with no wait between them, an interrupt notice was written and the resume prompt lost its first two characters (`./retries/T1/review-1.md`, finding F1.2). With a real wait neither happened.
- For a later sender, not built here: after Escape in this state the original prompt is in the input box, so anything typed next is added to it and the session sends the original request again together with the typed text.

## Scenario `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes)

- Record kinds the log gained: `user`, `attachment`, `api-request-shape`, `api-request`, `assistant`, `system/turn_duration` (`slow-result.json`). No retry record, although the first request got HTTP 500.
- The log holds exactly one `api-request` record (05:41:41.791) and one assistant record (06:01:41.898, model `claude-opus-5-6`). The client wrote the assistant record only when the reply ended.
- Longest stretch without an assistant or user record during the healthy reply: 1200.2 seconds (`slow-result.json`).
- Reaches the mark under the test of Task 3: no. The log holds no retry record.
- 1200.2 seconds is 900 or more, so by the plan's rule the mark cannot tell a slow healthy reply from a hang, the sweep report section says so, and Tasks 5 to 9 are not built.

## Read-only count over this machine's normal session logs (2026-12-25)

The coordinator asked (message msg_049cbe5f60be) for the rule "repeated `api-request` records with no reply between them" to be run read-only over normal session logs and for the false marks to be counted. The script is `./false-mark-count.py`; its output is `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). It reads only `type`, `timestamp`, `querySource`, `version`, `isSidechain` and `message.model`, and writes nothing.

- Normal logs do hold the record: 1277 session logs with 171,665 `api-request` records (`querySource` `repl_main_thread...` or `sdk`), and 5170 helper logs with 54,668 (`querySource` `agent...`).
- Plain rule (two or more `api-request` records with no assistant or user record between them, the first at least 900 seconds old): 43 marks in the session logs. 34 of them are false marks: each ends with a user record and fails the cadence condition below, and 32 of the 34 lasted 30 minutes or more. The ones read by hand were two requests hours or days apart, where the first was interrupted and the session then sat idle until the next prompt; not all 34 were read by hand. The other 9 are the retry loops below.
- Rule with a cadence condition (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old at scan time; the hang capture shows 304.9 to 340.8 seconds between attempts): 9 marks, 0 false marks. All 9 are real retry loops of 3 to 11 attempts, on 2026-12-01, 2026-12-06 and 2026-12-08, in Claude Code 2.1.333 to 2.1.337.
- What happened to those 9 without anyone acting: 4 got a real reply by themselves 15 to 24 minutes after the first request; 4 ended with the client's own error notice (the `<synthetic>` assistant record) after 19 to 48 minutes, each after 11 attempts; in 1 the log ends inside the loop after 30 minutes.
- Helper logs, 3 days: 0 marks under either rule. No run without a reply there lasts 600 seconds.
- Limit of this count: it is a replay of finished logs, so "newest request at most 420 seconds old" was computed for every moment inside each run, not at real scan times. Whether a marked session's process was still alive is not in the log and was not checked.

## Findings reported to the coordinator

Reported on 2026-12-25 in ask msg_3fe071b1fa7e (findings 1, 2, 3 and 5, and a first Escape statement that was wrong), in ask msg_1af4c052996f (that Escape statement withdrawn, second run requested), and in a progress note recorded on task task_7820ae2968d4 after the second run (finding 4, then still worded as two Escapes; the corrected wording goes into the ask named next; a progress note is stored on the task and is not delivered as mail, so finding 4 was sent again, corrected, in ask msg_544e0ff9d9df).

1. Claude Code 2.1.358 wrote no retry record in any scenario: not for HTTP 500, not for a request that timed out, not before a slow answer. Session logs of earlier runs on this host do hold retry records (versions 2.1.323 to 2.1.357; in 2.1.356 and 2.1.357 only with the `source` value `connection_retry`), so the record still exists for some failures, but neither reproduced hang produced one.
2. The one reproduced long hang (`silent`) is not detected by the retry-record test of Task 3.
3. A healthy reply can write no assistant or user record for 20 minutes, so Tasks 5 to 9 are not built (plan, Task 1 acceptance criteria).
4. One Escape byte ended the busy state of the hung session; a second one, sent 5 seconds later, went to an idle prompt. The original prompt came back into the input box, no log record was written, and the resume prompt typed afterwards was appended to that text and answered.
5. One thing the logs do show, outside the approved plan: the hung session wrote a new `api-request` record about every 305 to 341 seconds with no assistant or user record between them, and the slow healthy reply wrote exactly one. The coordinator passed on the Decide tool's answer to replan detection on that (message msg_049cbe5f60be); it is not built under this plan.
