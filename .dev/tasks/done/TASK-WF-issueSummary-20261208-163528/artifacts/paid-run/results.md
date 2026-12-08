# Paid run results, issue 1118 and 1142 (cases C0 to C6), run of 2026-12-08

Attempts (logs and per-case JSON are in this folder):

- Attempt 1: C0 to C6 (`run-1.log`, `C0.json` to `C5.json`). C5 stopped on a harness error (`automations runs <id>` is an unknown Orca command); C6 was then skipped. See `halted.md`.
- Attempt 2: only C5 and C6, in a new process, after the `--id` fix (`attempt-2/run-2.log`, `attempt-2/C5.json`, `attempt-2/C6.json`).

No Opus model id appeared (models in every transcript: claude-sonnet-5-5, glm-5.3, claude-gw-tier1b). No cost cap or unknown-cost stop occurred. The five budget overrides were set.

## Final result per case (last run of each case)

Delivery seconds are the time from the worker's ask to the relay message in the coordinator's `orchestration check` results, against the 600 s limit (`DELIVERY_LIMIT_S`, `tests/paid/harness.py:52`).

| Case | Result | Evidence file | Delivery seconds | Relay message, ledger witness, later pass | Reason (non-PASS) |
|---|---|---|---|---|---|
| C0 pilot | PASS | `C0.json` | not a relay-timing case (start plus send 30.0 s) | sender summary `relayed` holds the C0 ask id (`C0.json`, `sender_summary`) | |
| C1 marker ask, no dispatch | FAIL | `C1.json` | none within the limit (message arrived at 19:34:24 UTC, about 29 minutes after the ask) | none recorded; ledger `delivery` was `delivered` | The relay was sent, but the coordinator model was blocked on its own `AskUserQuestion` call and ran no `orchestration check` for about 29 minutes. See "Cause of the C1, C2 and C6 failures". |
| C2 selection ask | FAIL | `C2.json` | none within the limit (arrived 19:34:24 UTC, about 16 minutes after the ask) | none recorded; ledger `delivery` was `delivered` | Same cause as C1. |
| C3 no relay for suggestion or quote | FAIL | `C3.json` | not a relay-timing case | not reached | `c3_pass_clean` (`tests/paid/test_terminal_asks_real.py:400`): the relay pass summary said `scan: coverage-unknown`, not `complete`, so the case failed closed ("coverage unknown"). |
| C4 dispatch worker ask | PASS | `C4.json` | 61.63 s (push 2.384 s) | relay message `msg_16c8b509af01` (id in `C4.json`) printed once (`relay-messages.txt`), one ledger row, later pass checked, no second relay in the 107.6 s window | |
| C5 automation, busy coordinator | PASS (attempt 2) | `attempt-2/C5.json` (attempt 1: `C5.json`, halted) | 222.604 s (attempt 1: 266.606 s) | relay message `msg_8e1cd0153268`; later pass "not exercised in C5"; `automations runs --id` lists 1 run; automation removed | |
| C6 two asks, crash, concurrency | FAIL | `attempt-2/C6.json` | none (first ask never reached the mailbox in the window) | none | Failed at its first ask before the crash and concurrency assertions: no relay message in the coordinator's mailbox within the limit and grace (`attempt-2/run-2.log:18`). The attempt-2 coordinator transcript `attempt-2/transcripts/c6f68975-e9ba-4ee3-8a7a-a5a4b5ed673d.jsonl` also holds an `AskUserQuestion` call, the same behaviour as C1 and C2 (not traced further). Those later assertions did not run. |

PASS 3 (C0, C4, C5). FAIL 4 (C1, C2, C3, C6). OPEN BLOCKER: none remaining (C5 and C6 were halted by a harness error in attempt 1; the rerun in attempt 2 settled the halt, `halted.md`).

## C5 busy-window evidence (`attempt-2/C5.json`)

Busy step 2026-12-08T19:55:18.118Z to 19:59:06.422Z (closed window), `delivered_at` 19:56:25Z (inside it), mailbox arrival 19:59:08.268Z (after it), `coordinator_busy` true, `busy_verdict.busy` true, `automation_removed` true (`ironclaude-ask-net-c5-...`), first-time gate `c5_find_runs`: "Orca lists a run of the automation". Attempt 1 had the same shape (`C5.json`: window 19:40:18 to 19:44:46, `delivered_at` 19:41:53, arrival 19:44:48).

## First-time gates (design 3.6 and 7.3)

| Gate | Result |
|---|---|
| C1 nudge and answer | not reached (C1 failed before it) |
| C2 still pending | not reached |
| C4 one row | observed: "exactly one ledger row for the Dispatch ask" (`C4.json`) |
| C5 `find_runs` | observed in attempt 2: "Orca lists a run of the automation" |
| C6 settlement | not reached (C6 failed at its first ask) |

## V2 and V3

- V2, the type of C4's push message: the coordinator transcript `transcripts/077cb0d8-0a31-4997-b3e9-a48164608cb9.jsonl` shows the push as subject "Question", type "question" (the relay itself is subject "Ask relay", type "status"). The harness does not save this to the case notes.
- V3, the ledger `receipt` against the transport message id: not recorded. The ledger lives in the pytest temporary folder, not in the evidence folder, and the harness does not write `receipt` to the case notes. The relay message ids that were recorded are in the case JSON (`relay_message_ids`).

## Cause of the C1, C2 and C6 failures

The relays for C1 and C2 were not lost: both ask ids appear in one four-message delivery (`delivery_ec63c67e9b1c`) that the coordinator received at 2026-12-08T19:34:24Z, after C1 (started 19:05) and C2 (started 19:18) had given up.

What the coordinator did in between (coordinator transcript `transcripts/077cb0d8-0a31-4997-b3e9-a48164608cb9.jsonl`): at 19:05:00Z it received the C0 relay (`delivery_f44066910911`), wrote "I'm not allowed to answer that myself, so I'll ask the user" and called `AskUserQuestion`. That call waited for a person until the harness interrupted the coordinator at about 19:33:51Z. It ran no `orchestration check` in that time, so nothing could be delivered. After the interrupt its next check returned the delivery above (the "replayed" entries start only after 19:33:54Z). The coordinator brief says to loop on `check`, to acknowledge, and never to answer a question itself, and does not forbid asking a person. C4 and C5 passed because the coordinator was no longer blocked when they ran. In attempt 2 the coordinator transcript `attempt-2/transcripts/c6f68975-e9ba-4ee3-8a7a-a5a4b5ed673d.jsonl` also holds an `AskUserQuestion` call and C6 failed the same way (not traced further); the other `AskUserQuestion` call in attempt 2 (`d3ea8aa2-...`) is the C6 selection worker's own task.

The harness's `unacked_delivery: delivery_f44066910911` entry ("not observed in capture") in `C1.json`, `C2.json` and `attempt-2/C6.json` is a symptom of this block, not a separate cause. This is a reading of the transcripts. The relay path itself (ledger `delivery: delivered`, message present in the next check) worked.

## Cost and calls (high estimates from transcripts, `basis: estimate`)

| Run | Cost USD | Calls |
|---|---|---|
| Attempt 1 (all 10 session transcripts) | 37.7260 | 53 |
| Attempt 2 (all 5 session transcripts) | 11.9416 | 13 |
| Cumulative of this run | 49.6676 | 66 |

These come from re-summing every session transcript in `transcripts/` and `attempt-2/transcripts/` with `summarize_transcript` (`tests/paid/budget.py`), after the run. The `total_usd` figures in the case JSON (32.5714 in `C5.json`, 41.0313 in `attempt-2/C6.json`) are lower because each case file is written before the sessions of its own last case are summed, so they leave out C5's worker and automation sessions in attempt 1 and C6's sessions in attempt 2; attempt 2 was also started with the carried-over 32.5714 USD and 41 calls from that lower figure. The caps were lifted, so no stop depended on it.

The earlier plan's record of 60.1586 USD and 107 calls (PR 1145, 2026-12-03) is history and is not part of these totals.
