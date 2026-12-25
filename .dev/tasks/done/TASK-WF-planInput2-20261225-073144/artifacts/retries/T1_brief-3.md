pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Carry over the hang test program, its captures and the findings, and check them against the files on disk
Acceptance criteria ids: T1.AC1 to T1.AC14, one per bullet below, in order.
Acceptance criteria:
- `tests/skills/fixtures/api_retry_hang/` holds, for each of the scenarios `error` and `silent`, the session log at the hang mark, the log after Escape, the final log, the result file and the terminal captures of the four marks, and for `slow` its session log, result file and two terminal captures; `PROVENANCE.md` names the CLI version, the date, the flags, which file is which, and that the captures are from the second run.
- `./artifacts/t1-escape-reaction.md` states for each scenario, with numbers equal to the capture and result files: the record kinds the log gained, the spacing of the request records, whether and after how long the client ended the turn itself, whether Escape returned the session to a prompt and what that prompt held, how many Escapes that took, the settle time, and whether the resume prompt was answered; for `slow` the count of request records and the longest stretch without an assistant or user record.
- The same file states the read-only count with numbers equal to the new outputs of the corrected script (M-01), `./artifacts/false-mark-count-30d.txt` and `./artifacts/false-mark-count-helpers-3d.txt`: logs and request records read, marks and false marks under the plain rule, marks under the rule with the 420 second conditions, and what became of each marked loop; and it names the messages in which the findings were reported to the coordinator.
- `uv run pytest tests/skills/test_api_retry_hang_harness.py` passes; its cases show that the control file switches `error` to `answer` and `silent` to `answer` for the next request without a restart, that `tool_request` returns each of its two tool calls, that the wait for a quiet terminal counts from the call, and that the busy test reads the newest status line of the kept captures.
- Finding F2.1 of the second review: the findings file says that one Escape ended the busy state of the `silent` session, and supports it by the order of the bytes in `silent-3-after-escape.pty` (the redraw after the first Escape no longer offers `esc to interrupt`) and by the two Escape entries of `silent-result.json`; it nowhere says that two were needed.
- Finding F2.2: the program stops sending Escape as soon as the newest status line of the terminal no longer offers `esc to interrupt`, without waiting for a log record (Escape writes none), and a test pins that rule on the kept captures; `PROVENANCE.md` keeps the note that the kept captures were made with the older rule, which always sent a second Escape.
- Finding F2.3: the findings file gives the settle time after Escape for the `error` scenario, equal to `error-result.json`.
- Finding F2.4: the findings file gives 33 gateway requests for `error` before the switch, equal to `error-result.json`, and says how that relates to the 11 logged attempts.
- Finding F2.5: the findings file says the gateway received two requests for every one of the eight logged attempts of `silent` (16 in all), equal to `silent-result.json`.
- Finding F2.6: what the findings file says about how long false marks of the plain rule lasted is equal to the new `./artifacts/false-mark-count-30d.txt`, and it says nothing of the kind when that output shows no false mark (M-01).
- No third hang run is made and no capture file is replaced.
- `./artifacts/false-mark-count.py` tests whole lines (M-01), opens session logs for reading only and writes to standard output only.
- `./artifacts/t1-capture-scan.md` records the command and result of a search of the fixture folder for credentials and home folder paths (none found, or each hit and what was done), and the line count of each capture file; no capture file has more than 1000 lines.
- The program refuses to start when the given Claude Code path is a launcher script; a test or a recorded run of that refusal is cited.
Steps:
1. Reapply `attempt-2.diff` unchanged to `tests/skills/api_retry_hang_harness.py` and `tests/skills/test_api_retry_hang_harness.py`. It holds the interpreter-line check, the corrected comment, the `main` import and the launcher test with two cases. Change nothing else in the two files.

2. Copy the old `false-mark-count.py` from `.dev/tasks/archive/TASK-WF-issueSummary-20261225-040844/artifacts/` to `PKG/artifacts/`.
   - Replace its line filter with a test of the whole line for `"type":"api-request"`, `"type":"assistant"` and `"type":"user"`. Remove the `line[:400]` and `line[:3000]` cuts.
   - Correct the comment beside `FRESH` to "304.9 to 340.8 s in the hang capture".
   - Keep read-only opening and output to standard output only.

3. Run the script once with `30` and once with `3 helpers`, through `uv run python`. Save the outputs as `false-mark-count-30d.txt` and `false-mark-count-helpers-3d.txt`. Do this before writing the findings and do not run it again afterwards: the logs are live, so the totals will differ from attempt 2. Never reuse attempt 2's totals.

4. Copy `t1-escape-reaction.md` from the same archived folder, then replace its text as in steps 5 to 9. Do not start from attempt 2's version.

5. Opening section:
   - Say the captures are from the second run, 2026-12-25, 05:41 to 06:21 UTC, Claude Code 2.1.358, started by the coordinator (source: `PROVENANCE.md`).
   - Say "Capture files named below without a folder are in `tests/skills/fixtures/api_retry_hang/`."
   - Make no statement about where "every statement" comes from.
   - Keep the short definitions of the retry-record rule and the request-record rule.
   - Drop the 05:44 start time and the account of the first run's faults.

6. Section `error`, one source per bullet:
   - Kinds gained during the hang: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant` (`error-session.jsonl:5-23`).
   - `error-result.json` leaves out `file-history-snapshot` and `api-request-blob`, because neither has a top-level time.
   - Lines 1 to 4 (`mode`, `permission-mode`, `atis-latch`, `api-request-route`) also have no time, and the captures do not show when they were written.
   - After Escape: no record. After the resume prompt: `file-history-snapshot`, `user`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`error-final.jsonl:24-29`).
   - Spacing: 11 request records, 05:41:41.789 to 05:44:40.875, 0.6 to 38.6 seconds apart. No retry record.
   - The client ended the turn itself with a `<synthetic>` assistant record at 05:44:40.876. That is 179.2 seconds after the user record (05:41:41.717). The 180.2 in `error-result.json:222` counts from when the program began typing the prompt, about one second earlier. Do not write "180.2 seconds after the request".
   - Terminal: `attempt 1/10` to `attempt 10/10`, then `Send a message to try again` (`error-2-hang.pty:15-41`).
   - Escape: the session was already at an empty prompt. One Escape at 06:21:40.954, settle time 0.0 seconds, prompt still empty, log unchanged. State the 12 added terminal bytes only if the sizes of `error-2-hang.pty` and `error-3-after-escape.pty` confirm it. Say this shows nothing about Escape in a busy session.
   - Resume prompt answered: user record 06:21:46.965, assistant record 06:21:47.028.
   - Requests: 33 before the switch, against 11 logged attempts. 22 are followed by a later log record. 11 have none, so they arrived after the error notice. The files do not show what those 11 were or which request belongs to which attempt.
   - Neither rule marks this log: it has no retry record, and an assistant record follows the last request record.

7. Section `silent`:
   - Kinds during the hang: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request` (`silent-session.jsonl:5-19`), with the same two notes on records without a time.
   - After Escape: no record. After the resume prompt: `file-history-snapshot`, `user`, `attachment`, `last-prompt`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`silent-final.jsonl:20-29`).
   - Spacing: 8 request records, 304.9 to 340.8 seconds apart, first 05:41:41.777, newest 06:18:21.085.
   - Terminal: attempts 1 and 2 read `API error`, attempts 3 to 7 read `Request timed out` (`silent-2-hang.pty:15-27`).
   - The client did not end the turn: the last frame still offers `esc to interrupt`, and no assistant or user record follows the request.
   - Ages, both measured to the first Escape at 06:21:40.850: the first request record was about 2399 seconds old and the newest about 200. Say the capture was taken just before that Escape, and that the 2400.1 in `silent-result.json:124` counts from the start of typing.
   - The request-record rule marks this log; the retry-record rule does not.
   - Requests: 16 before the switch, two for every one of the eight logged attempts (`silent-result.json:143-160`). Why there are two was not identified.
   - Escape: one Escape ended the busy state. Two were sent, 06:21:40.850 and 06:21:46.057 (`silent-result.json:126-141`), because the older program waited for a log record (`PROVENANCE.md:17`). The first redraw drops `esc to interrupt` and puts the prompt text back (`silent-3-after-escape.pty:29-30`). The hint `esc again to clear` comes only after that and is erased by the last redraw (lines 30-31).
   - What the prompt held at the end: `Reply with the single word OK.`, without the hint. Do not say the hint is still shown.
   - Settle times: 0.2 seconds after the first Escape, 0.9 after the second.
   - Resume prompt answered: it was added to the restored text (user record 06:21:53.066, quoted from `silent-final.jsonl:21`), and the assistant record followed at 06:21:53.103.
   - Delete the "Difference from the first run" and "For a later sender" bullets.

8. Section `slow`:
   - Kinds: `file-history-snapshot`, `user`, `attachment`, `api-request-shape`, `api-request-blob`, `api-request`, `assistant`, `system/turn_duration` (`slow-session.jsonl:5-14`), with the same notes on records without a time.
   - One request record (05:41:41.791) and one assistant record (06:01:41.898).
   - Longest stretch without an assistant or user record: 1200.2 seconds (`slow-result.json:21`), from the user record to the assistant record.
   - Neither rule marks it.
   - Say only that 1200.2 is more than 900, so silence alone cannot tell this reply from a hang. Delete the sentence on why parts of the replaced plan were not built.

9. Count and reporting sections:
   - Take every total, mark, date, version and duration from the two new output files, and name the file in each bullet.
   - Define a false mark as a marked run that was ended by a user record. Give the number from the `span >= 900s` line and from the `refined rule` line.
   - For each marked loop give how it ended, its seconds and its request count. Describe a recovery as "a reply with no user record in between", and drop "without anyone acting".
   - Delete the paragraph with 43 and 34. Do not mention the older script's figures at all.
   - Keep the limit that this is a replay of finished logs.
   - In the reporting section keep the message ids, and check each against `.dev/decisions/issue-1264.jsonl` (lines 23, 28 and 33) before writing what it reported. Name that file as the source.
   - Delete the sentence about retry records in versions 2.1.323 to 2.1.357: no criterion asks for it and no capture holds it.
   - Correct the numbered findings to agree with steps 6 to 8.

10. Write `t1-capture-scan.md` from commands run now: the credential search, the `/home/` search, the newline count of all 22 files, and a comparison of CAP between start tree `e99de774bf9f0c85b1ba474f74214db7fa94ae07` and a fresh snapshot, which must print nothing. Also cite the launcher test and its lines in the new `t1-test.log`.

11. Run `uv run pytest tests/skills/test_api_retry_hang_harness.py -v` and save the output as `PKG/artifacts/t1-test.log`. Run `uv run ruff check` and `uv run ruff format --check` on the two product files.

12. Last check before review, bullet by bullet, against the files and not against this list:
    - Recompute every elapsed time from the two records it names.
    - Compare each kind list with the distinct `type` values of the raw log lines.
    - Open each cited line.
    - Search the findings file for `Task `, `r1-1`, `retries/`, `201`, `2400 seconds old`, `43 marks`, `34 of them` and `Every statement`. None may remain.
    - Delete any sentence whose source you cannot open.
differs-by: The scenario sections are written fresh from every raw log line, including records without a time, with each elapsed time computed between two named records and a source in each bullet; the general "everything below is read from" sentence and every statement no criterion asks for are deleted, whereas both earlier attempts patched single sentences of the inherited text.
