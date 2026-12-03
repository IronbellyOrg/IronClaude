# Paid run results, issue 1118 (cases C0 to C6)

Runs (all on 2026-12-03; logs and per-case JSON are in this folder):

- Attempt 1: C0 to C4 (`run-1.log`). C4 stopped on a harness error.
- Attempt 2: C4 to C6 after the C4 harness fix (`attempt-2/run-2.log`).
- Attempt 3: C1, C2, C4, C5, C6 after three more fixes (`attempt-3/run-3.log`): C4 id match, a C5 busy step the guard allows, a C4 spec passed by file. C6 halted on an unknown session cost.
- Attempt 3b: C6 alone in a new process (`attempt-3b/run-3b.log`), as the stop rule requires.

The five budget overrides of Task 7 were set. No Opus model id appeared (models: claude-sonnet-5-5, glm-5.3).

## Final result per case (last run of each case)

| Case | Result | Evidence file | Delivery seconds | Reason and coordinator tail |
|---|---|---|---|---|
| C0 pilot | PASS | `C0.json` | start plus send 50.1 s | |
| C1 marker ask, no dispatch | FAIL | `attempt-3/C1.json` | no relay line; mailbox arrival 329.552 s | The ask reached the coordinator's mailbox, but the coordinator printed no text, so no `[ASK-RELAY]` line. Tail: empty (0 lines). Same in attempts 1 and 3. |
| C2 selection ask | FAIL | `attempt-3/C2.json` | no relay line; mailbox arrival 217.215 s | Same: arrived, nothing printed. Tail: empty (0 lines). |
| C3 | PASS | `C3.json` | none | |
| C4 dispatch worker ask | FAIL | `attempt-3/C4.json` | push 2.234 s; no relay line; mailbox arrival 61.413 s | The ask id now matches the worker's (`ask1:c37ae2a8-...:tu:call_8ff8...`) and the ask reaches the mailbox, but the coordinator printed only `[PUSH-SEEN] question ...` and no `[ASK-RELAY]` line. |
| C5 automation, busy coordinator | FAIL | `attempt-3/C5.json` | no relay line; mailbox arrival 415.474 s | The busy evidence now exists and is valid: busy step 11:26:41.991 to 11:33:50.400 (`busy_sleep_open` false), `delivered_at` 11:31:11 inside it, mailbox arrival 11:33:52.336 after it, `coordinator_busy` true. `automation_removed` true (`ironclaude-ask-net-c5-a1c3d3`). It still FAILS because the coordinator printed no `[ASK-RELAY]` line. Tail: `[PUSH-SEEN] question ...` only. |
| C6 two asks, crash, concurrency | FAIL | `attempt-3b/C6.json` | no relay line; mailbox arrival 325.62 s | OPEN BLOCKER in attempt 3 (stop rule: unknown cost; session `cfe376eb-...`, a C5 automation agent, carried `hasUnknownModelCost` true). Rerun alone in attempt 3b settled it: FAIL, the same missing relay line. Tail: empty (0 lines). |

PASS 2 (C0, C3). FAIL 5 (C1, C2, C4, C5, C6). Open blockers: none.

## Cause of the remaining five FAILs

One cause in all five: the model coordinator receives the ask in its mailbox (arrivals 61 to 415 s) but does not print the `[ASK-RELAY]` line, in every attempt, even after the coordinator brief was rewritten (Task 5). The coordinator screens do show a line with the question body and a trailing `· summary` (for example `attempt-3/screens/C1-coordinator.txt:20`); that is the coordinator's own thinking block (shown with `· summary`), not assistant text: in the coordinator transcript (`attempt-3/transcripts/c4482e41-...jsonl`) the question appears in tool results and in `"type":"thinking"` blocks, and no assistant text block holds `[ASK-RELAY]` in any attempt. The brief was rewritten once (Task 5) and tried in three attempts without change. Two ways are left: harden the brief again (a guess, with no evidence it helps) or make the harness or relay script print the line itself (option b), which changes what the suite proves and needs the owner's approval in chat. Neither was done; the owner decides.

## Defect found by the paid run (follow-up, not fixed here)

`src/superclaude/cli/sweep/asks.py` `_dispatch_asks` treats any coordinator Bash command that contains the text `orchestration ask --question` as a Dispatch ask. A coordinator `worker-start --spec '...orchestration ask --question ...'` therefore produced a false ask (`ask1:862ef05c-...:tu:toolu_01Amet...`, attempt 2, `attempt-2/C4.json`). The C4 harness now passes the spec through a file to avoid it. The detector itself is unchanged.

## Cost and calls (high estimates from transcripts)

| Run | Cost USD | Calls |
|---|---|---|
| Attempt 1 | 20.1305 | 24 |
| Attempt 2 | 16.7518 | 31 |
| Attempt 3 | 14.7892 | 45 |
| Attempt 3b (C6 alone) | 8.4871 | 7 |
| Cumulative (attempts 1 to 3b) | 60.1586 | 107 |

Attempt 3b's figure is summed from its three session transcripts after the run (`attempt-3b/C6.json` still shows the carried-in 51.6715 because the case failed before the suite summed them).
