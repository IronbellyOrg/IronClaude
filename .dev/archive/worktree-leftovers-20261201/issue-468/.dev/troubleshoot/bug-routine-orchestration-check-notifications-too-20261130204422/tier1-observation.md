# Tier 1 observation (run 3, issue 468)

Captured 2026-11-30T20:44Z to about 20:50Z by the orchestrator (read-only `jq` over saved files). The capture is still running, so counts differ slightly from SUMMARY.md (written at 20:43Z). Capture folder: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/468/m1-m2-capture/ (SUMMARY.md, README.md, peek-log.jsonl 42 lines, wait-log.jsonl 181 lines at read time).

## O1. Messages returned by the ARMED all-nine wait, distinct by message id (run run_194a4f5c4a71, 2026-11-30T20:02:42Z to 20:43:36Z)

Command: `jq -r '.raw.result.messages[]? | [.id,.type] | @tsv' wait-log.jsonl | sort -u | cut -f2 | sort | uniq -c`

Output: heartbeat 14, status 7, worker_done 4, question 2.

## O2. Shape of each wait return (distinct by return time)

Command: `jq -r '[.wait_returned, ([.raw.result.messages[]?.type]|join(","))] | @tsv' wait-log.jsonl | sort -u | awk -F'\t' '{print $2}' | sort | uniq -c | sort -rn`

Output: 19 empty returns (timeouts), 11 heartbeat-only, 7 status-only, 2 worker_done-only, 1 question-only, 1 mixed (worker_done x2, question, heartbeat x3). So 11 of 22 non-empty returns (50%) were heartbeat-only. This is the share of WAKES, not of pointer prompts.

## O3. Peek log (unfiltered `check --peek --json`, one sample per minute, 20:02:40Z to 20:43:47Z)

Distinct by id: heartbeat 3, question 1, worker_done 2 (the armed wait acknowledges most messages before the next peek, so the peek log undercounts).

## O4. Pointer prompts (from SUMMARY.md, not re-counted here)

16 prompts in about 64 minutes with no armed wait (18:57:30Z to 20:01:18Z); 0 in the 40 minutes after the wait was armed at 20:02:40Z.

## O5. Printed DONE / NEXT tables in the same coordinator session (the owner's target)

Transcript: /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0.jsonl. Command: `jq` selecting `.type=="assistant"` entries in a timestamp window whose text blocks match `\| *Status *\| *Result *\|`, and counting assistant entries with any text block.

| Window | Minutes | Replies with a text block | Replies with a DONE / NEXT table | Tables per minute |
|---|---|---|---|---|
| 2026-11-30T18:57:30Z to 20:02:40Z (no armed wait) | 65.2 | 49 | 36 | 0.55 |
| 2026-11-30T20:02:40Z to 20:43:47Z (wait armed) | 41.1 | 24 | 20 | 0.49 |

Reading: arming the wait removed the pointer prompts (16 to 0) but the rate of printed tables fell only from 0.55 to 0.49 per minute. Confounds: the same session also answered owner chat turns and relayed worker results in both windows; the number of active workers changed; text-match counting. One session, two windows. Not tied per reply to the message type that woke the coordinator, so the share of tables printed after a heartbeat-only wake is not given by this table; it is measured per delivery in O7.

## O6. M1 (heartbeat-only share per PROMPT)

Not observed by the capture itself: the prompt text does not name types, Orca does not record pointer injections, and the 16 prompts before arming have no peek log beside them. Approximately observed afterwards by the orchestrator from the coordinator's own printed `check --peek` output: see O8 (0 of 10 readable prompts heartbeat-only; 6 of 16 unreadable).

## O7. Printed tables after each armed-wait delivery (M3, observed in this run before the 20:52Z hypothesis card; exact time not captured)

Method: key = deliveryId (22 distinct, each logged once: `jq` over wait-log.jsonl, `select(.raw.result.deliveryId!=null)`), return time = `wait_returned`; the next assistant reply with a text block in the coordinator transcript at or after that time, and whether it contains the DONE / NEXT table header (same transcript and regex as O5). Counts are by distinct deliveryId, not by log line (181 lines include repeats of empty waits).

- Deliveries by type: 11 heartbeat-only, 7 status-only, 2 worker_done-only, 1 question-only, 1 mixed (worker_done x2, question, heartbeat x3, a backlog of messages created 19:56 to 20:02 before arming).
- Heartbeat-only deliveries with a following reply: 10 of 11 (the 11th, 20:44:31Z, has no reply yet). All 10 replies came 11 to 52 seconds after the delivery and all 10 contained a DONE / NEXT table.
- 5 of those 10 replies (after deliveries 3a9bf1, 0601b3, 81315d, 293234, 15077d) are not the next reply of any non-heartbeat delivery in the same window; the other 5 share a reply with a question, status or worker_done delivery that arrived within about a minute.
- One status delivery (77d887, 20:23:09Z) was followed by a reply without a table.
- Caveat: the next reply may also answer an owner chat turn; the match is by time only, not by cause.
- CORRECTION (orchestrator, after the Tier 2 root-cause card): the sentence "each delivery, including heartbeat-only ones, still woke the coordinator" that stood here was not supported and is withdrawn. The wait loop ran as a background task that read and acked deliveries (transcript lines 2758 and 2762), and the coordinator's Monitors exclude heartbeats (lines 2021, 2424). An orchestrator re-check of the user entries shows owner turns at 20:03:10.003, 20:04:07.707, 20:13:41.530, 20:42:47.469 and 20:43:41.104, each about 1 to 18 seconds around one of the 5 "unshared" heartbeat-only deliveries (20:03:13, 20:03:49, 20:13:45, 20:42:46, 20:43:36). So O7 does not show that heartbeat-only deliveries cause printed tables: M3 is INCONCLUSIVE (confounded by owner turns), not consistent.

## O8. M1 (heartbeat-only share per pointer prompt), approximate extraction (orchestrator, read-only)

Method: for each of the 16 "You have N orchestration message(s)" lines in the unarmed window (transcript lines 418, 843, 862, 876, 894, 927, 946, 1250, 1268, 1322, 1490, 1747, 2106, 2351, 2383, 2698), read the first `tool_result` within the next 40 transcript lines and count the lines the coordinator itself printed in the form `--- msg_<id> type=<type>` (distinct ids). Command shape: `sed -n "$((n+1)),$((n+40))p"` into `jq` selecting `tool_result` text, then `grep -oE '^--- msg_[0-9a-f]+ type=[a-z_]+'`. Validated by eye on lines 862, 1322 and 2106 (the printed lines match the counts).

| Prompt line | Time | Types in the next printed `check --peek` |
|---|---|---|
| 843 | 19:05:42 | heartbeat 2, question 2 |
| 862 | 19:06:33 | heartbeat 2, status 1 |
| 876 | 19:07:27 | status 1 |
| 894 | 19:07:39 | status 1 |
| 927 | 19:09:23 | question 2 |
| 946 | 19:09:51 | question 1 |
| 1250 | 19:18:42 | question 1 |
| 1322 | 19:21:19 | status 1, worker_done 1 |
| 1490 | 19:27:00 | status 1 |
| 2106 | 19:38:14 | worker_done 2 |
| 418, 1268, 1747, 2351, 2383, 2698 | n/a | unreadable (no printed type lines in that form) |

Result: of the 10 readable prompts, 0 were heartbeat-only; 2 contained heartbeats together with a question or status; 8 contained no heartbeat. 6 of 16 were unreadable. Limits: the printed list is the inbox when the coordinator ran `check --peek`, which can be later than the batch the prompt announced; the model's own `jq` filter was not read in full (heartbeats do appear in two of the ten, so it does not drop them); one session; Orca does not record pointer injections, so this cannot be checked against Orca. Not a validated count; the row is approximate.

Reading: in this window the pointer prompts were mostly about real messages (questions, status, worker_done), not heartbeat-only batches.

## Behaviour definitions

None fetched for this run: the cause statement is about when Orca writes the prompt, read from Orca source in run 2 (older checkout dc57b3d6e8, running build 1.4.245 unverified); no library primitive behaviour is asserted.
