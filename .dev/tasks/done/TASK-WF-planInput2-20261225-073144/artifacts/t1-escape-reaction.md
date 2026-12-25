# What the hang captures show

The captures are from the second run of the hang test program, 2026-12-25, 05:41 to 06:21 UTC, with Claude Code 2.1.358, started by the coordinator (`PROVENANCE.md` lines 5 to 9). Times are UTC. Capture files named below without a folder are in `tests/skills/fixtures/api_retry_hang/`. A line number after a `.jsonl`, `.json` or `.pty` file counts the lines of that file as split at line feeds. "Prompt clock" means seconds since the test program began typing the request (`prompted_at`, `tests/skills/api_retry_hang_harness.py` lines 562 and 563), which is about one second before the `user` record of the log.

Two rules are named below. The retry-record rule counts log records of type `system` with subtype `api_error`. The request-record rule marks a log when its current run holds two or more `api-request` records with no `assistant` or `user` record after them, the first at least 900 seconds old and the newest at most 420 seconds old.

In every session log, lines 1 to 4 hold the kinds `mode`, `permission-mode`, `atis-latch` and `api-request-route`. They hold no timestamp, so the captures do not show when they were written, and they are not listed as gained below. The kinds `file-history-snapshot`, `api-request-blob` and `last-prompt` also hold no top-level timestamp, which is why the `record_kinds_gained` lists of the result files leave them out; the lists below are read from the log lines themselves.

## Scenario `error` (every request gets HTTP 500)

- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl` lines 5 to 23).
- Record kinds gained after Escape: none (`error-result.json` line 234; `error-after-escape.jsonl` is byte-identical to `error-session.jsonl`).
- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`error-final.jsonl` lines 24 to 29).
- Spacing of the request records: 11 `api-request` records from 05:41:41.789 to 05:44:40.875, 0.6 to 38.6 seconds apart (`error-session.jsonl` lines 12 to 22). Retry records: 0 (`error-result.json` line 18).
- The client ended the turn itself, with an `assistant` record whose model is `<synthetic>` (the error notice) at 05:44:40.876 (`error-session.jsonl` line 23). That is 179.2 seconds after the `user` record of 05:41:41.717 (line 6) and 180.2 seconds on the prompt clock (`error-result.json` line 222).
- Terminal during the hang: `attempt 1/10` to `attempt 10/10`, the first two worded `API error` and the other eight `500 Scripted retryable server error`, then `Send a message to try again` (`error-2-hang.pty` lines 15 to 41).
- Escape: the session was already at a prompt, because the turn had ended. One Escape byte was sent, at 06:21:40.954 (`error-result.json` lines 229 to 237). The prompt stayed and its input box held no text (`error-3-after-escape.pty` lines 40 to 42). `error-3-after-escape.pty` is 12 bytes longer than `error-2-hang.pty` (2840 and 2828 bytes). This scenario shows nothing about Escape in a busy session.
- Settle time after Escape: 0.0 seconds (`error-result.json` line 233).
- Resume prompt after the switch to `answer`: answered. `user` record at 06:21:46.965, `assistant` record with model `claude-opus-5-6` at 06:21:47.028 (`error-final.jsonl` lines 25 and 28; `error-result.json` line 238).
- Gateway requests: 33 reached the gateway before the switch (`error-result.json` lines 240 to 272), and the log holds 11 `api-request` records. Of the 33, 22 are followed by a later log record and 11 are followed by none (`ended_by` reads `no record before the capture ended`, lines 157 to 217), so those 11 reached the gateway after the last record of the log, the error notice. The files do not show which request belongs to which logged attempt, nor what the 11 late requests were.
- Neither rule marks this log: it holds no retry record, and an `assistant` record follows the last `api-request` record.

## Scenario `silent` (every request is accepted and never answered)

- Record kinds the log gained for the typed request: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl` lines 5 to 19).
- Record kinds gained after the Escapes: none (`silent-result.json` lines 131 and 138; `silent-after-escape.jsonl` is byte-identical to `silent-session.jsonl`).
- Record kinds gained after the resume prompt: `file-history-snapshot`, `user`, `attachment`, `last-prompt`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`silent-final.jsonl` lines 20 to 29).
- Spacing of the request records: 8 `api-request` records, the first at 05:41:41.777 and the newest at 06:18:21.085, 304.9 to 340.8 seconds apart (`silent-session.jsonl` lines 12 to 19). Retry records: 0 (`silent-result.json` line 17).
- Terminal during the hang: attempts 1 and 2 read `API error`, attempts 3 to 7 read `Request timed out`, each followed by `retrying in <n>s` and `attempt <k>/10` (`silent-2-hang.pty` lines 15 to 27).
- The client did not end the turn itself (`silent-result.json` line 118). The hang capture was taken at 2400.1 seconds on the prompt clock (line 124); its last status line still offers `esc to interrupt` (`silent-2-hang.pty` line 28), and no `assistant` or `user` record follows the request records.
- Age of the request records when the first Escape was sent, at 06:21:40.850 (`silent-result.json` line 128), just after the hang capture: the first was 2399.1 seconds old and the newest 199.8 seconds old.
- The request-record rule marks this log (8 records, the first more than 900 seconds old, the newest less than 420). The retry-record rule does not: the log holds no retry record.
- Gateway requests: 16 reached the gateway before the switch (`silent-result.json` lines 144 to 159), which is two requests for every one of the eight logged attempts. Why the client sends two was not identified.
- Escape returned the session to a prompt that was not empty: the text of the original request, `Reply with the single word OK.`, was back in the input box (`silent-3-after-escape.pty` lines 29 to 31).
- How many Escapes that took: one. Two were sent, at 06:21:40.850 and 06:21:46.057 (`silent-result.json` lines 126 to 141), because the test program of that run waited for a log record and Escape writes none (`PROVENANCE.md` line 17). The capture keeps the terminal bytes in order: the redraw after the first Escape no longer offers `esc to interrupt` (`silent-3-after-escape.pty` line 29) and puts the request text back, and the hint `esc again to clear` comes only after that (line 30), as the answer to the second Escape on a prompt that already held text. So the first Escape alone ended the busy state.
- Settle time: the terminal bytes stopped changing 0.2 seconds after the first Escape and 0.9 seconds after the second (`silent-result.json` lines 130 and 137).
- Resume prompt after the switch to `answer`: answered (`silent-result.json` line 142). The typed resume prompt was added to the request text that Escape had put back, so the `user` record at 06:21:53.066 reads `Reply with the single word OK.[coordinator] The model request was stuck in a retry and was interrupted. Continue the task you were doing.` (`silent-final.jsonl` line 21), and the `assistant` record with model `claude-opus-5-6` follows at 06:21:53.103 (line 28).

## Scenario `slow` (one HTTP 500, then a valid answer sent in small pieces over 20 minutes)

- Record kinds the log gained: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl` lines 5 to 14). Retry records: 0 (`slow-result.json` line 12).
- Count of request records: one `api-request` record, at 05:41:41.791 (`slow-session.jsonl` line 12), followed by one `assistant` record with model `claude-opus-5-6` at 06:01:41.898 (line 13).
- Longest stretch without an `assistant` or `user` record: 1200.2 seconds (`slow-result.json` line 21), from the `user` record at 05:41:41.716 (`slow-session.jsonl` line 6) to that `assistant` record.
- Neither rule marks this log: it holds no retry record, and it holds one `api-request` record where the request-record rule needs two.
- 1200.2 seconds is more than 900, so a rule that only measures how long a log gained no `assistant` or `user` record cannot tell this healthy reply from a hang.

## Read-only count over this machine's session logs (2026-12-25)

The script is `./false-mark-count.py`. Its outputs are `./false-mark-count-30d.txt` (session logs changed in the last 30 days) and `./false-mark-count-helpers-3d.txt` (helper logs changed in the last 3 days). A "mark" is a run of two or more `api-request` records with no `assistant` or `user` record between them that a rule selects. A "false mark" is a marked run that was ended by a `user` record.

- Logs and request records read: 1126 session logs with 174,902 `api-request` records, `querySource` `repl_main_thread` 172,002 and `sdk` 2,900 (`./false-mark-count-30d.txt` lines 1 and 2); 5128 helper logs with 51,354, `querySource` `agent` (`./false-mark-count-helpers-3d.txt` lines 1 and 2).
- Plain rule (at least 900 seconds from the first request of the run to the record that ended it): 9 marks, 0 false marks. 4 were ended by a reply, 4 by the client's error notice and 1 by the end of the log; none by a `user` record (`./false-mark-count-30d.txt` line 8).
- Rule with the 420 second conditions (each next `api-request` record at most 420 seconds after the one before, and the newest at most 420 seconds old): 9 marks, ended the same way (`./false-mark-count-30d.txt` line 10).
- What became of each marked loop (`./false-mark-count-30d.txt` lines 11 to 19; seconds are from the first request to the record that ended the run):

| Seconds | Requests | Ended by | Claude Code | First request |
|---|---|---|---|---|
| 905 | 3 | a reply | 2.1.337 | 2026-12-08 08:36:38 |
| 1136 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:53 |
| 1166 | 11 | the client's error notice | 2.1.337 | 2026-12-06 19:13:53 |
| 1169 | 4 | a reply | 2.1.337 | 2026-12-08 08:32:19 |
| 1415 | 6 | a reply | 2.1.335 | 2026-12-08 08:29:23 |
| 1773 | 9 | the end of the log | 2.1.333 | 2026-12-01 15:34:46 |
| 2238 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:13:54 |
| 2858 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:49 |
| 2897 | 11 | the client's error notice | 2.1.337 | 2026-12-06 18:04:46 |

- So 4 of the 9 marked loops got a reply with no `user` record in between.
- Helper logs, 3 days: 0 marks under either rule, and no run of 600 seconds or more (`./false-mark-count-helpers-3d.txt` lines 7, 8 and 10).
- Limit of this count: it replays finished logs. The 420 second condition was computed inside each run, not at real scan times (`./false-mark-count.py` lines 48 to 57), and whether a marked session's process was still alive is not in a log and was not checked.

## Messages in which the findings were reported to the coordinator

The message ids below are recorded in `.dev/decisions/issue-1264.jsonl`, on the line given.

| Message | What it reported | Line |
|---|---|---|
| ask `msg_3fe071b1fa7e` | No retry record in any scenario, and the slow healthy reply wrote no reply record for 1200 seconds. It also held a statement that a bare Escape did not interrupt the hung session, which was wrong. | 23 |
| ask `msg_1af4c052996f` | That Escape statement withdrawn, after the first run's test program was found not to wait after each Escape. | 28 |
| ask `msg_544e0ff9d9df` | The ask whether to carry this work over into the present plan. The record lists it, with the two asks above and a progress note, as a report of the findings after they were corrected to "One Escape byte ended the busy state". | 28 |
| coordinator message `msg_a7919dbd6519` | The coordinator's note of the corrected count as reported with the plan: 9 marks, 0 false marks, 4 of 9 recovered by themselves. | 33 |
