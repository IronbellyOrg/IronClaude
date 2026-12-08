# Paid rerun report (Task 17, issue 1142)

Package: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345`. Evidence folder: `./artifacts/evidence/`.

## 1. Pre-spend results (source section 8.2, before any spend)

Run on 2026-12-08, working tree of branch `ironbelly/issue-1142`, before the paid run.

| Blocker | Result | Evidence |
|---|---|---|
| `make lint` passes | pass (exit 0) | `./artifacts/t16-lint.log:160` |
| `make test` passes | pass (33859 passed, 70 skipped, 2 xfailed, exit 0) | `./artifacts/t16-make-test-rerun.log:34026` |
| Task 3 free tests (a) to (e): the isolated HOME and the suite ledger in `env_prefix` and `Suite.prefix`, the owner's real ledger unreachable | pass | `./artifacts/t17-prespend-paid.log:54`, `:61`, `:97`, `:98-101`, `:103`, `:104` |
| Task 9 C0 fixtures | pass | `./artifacts/t17-prespend-paid.log:133`, `:134`, `:136` |
| `uv run pytest tests/paid -q` passes | pass (146 passed, 8 skipped; the 8 skips are the gated paid cases and the canary) | `./artifacts/t17-prespend-paid.log` (last lines) |
| `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` lists seven cases | pass (7 tests collected: C0 to C6) | `./artifacts/t17-prespend-collect.log` |
| Task 1 reader fixtures (`check_scan`) | pass | `./artifacts/t17-prespend-paid.log:79-89` |

## 2. The command and the spend

Run once, from the repository root, on 2026-12-08 from 02:45:49Z to 03:15:59Z (`./artifacts/t17-paid-run.started`, `./artifacts/t17-paid-run.ended`). It is not repeated. No earlier attempt of this plan spent anything, so `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` were not set.

```
IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package>/artifacts/evidence uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP
```

Output: `./artifacts/t17-paid-run.log` (exit 1; `2 failed, 1 passed, 4 skipped in 1809.22s`, line 35). Spend, from the suite's own estimate in `./artifacts/evidence/C2.json` (`total_usd` 11.2694, basis "estimate"): coordinator 3.9392 USD (3 calls), c0-worker 3.1075 (2), c0-sender 3.5951 (2), c1-worker 0.6276 (2). The C2 worker's cost is not in `C2.json`. The total is under the caps of `tests/paid/budget.py` (25 USD, 600 calls). The suite stopped after its second failed case (`MAX_FAILED_CASES = 2`), so C3 to C6 were skipped and cost nothing.

## 3. Case results

| Case | Result | What it printed or showed | Evidence |
|---|---|---|---|
| C0 | PASSED | The sender ran `superclaude asks relay --send --run run_266923e5c7e5` once; its own summary printed `scan: coverage-unknown`, `relayed: [ask1:ace0ece3-...#0]`, `failed: []`, `skipped: []`. The coordinator's mailbox returned that one message. | `./artifacts/evidence/C0.json`, `./artifacts/evidence/screens/C0-c0-sender.txt`, `./artifacts/t17-paid-run.log:11` |
| C1 | FAILED | `no relay message for ask1:eeb544ba-...#0 in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed check results`. The ledger row said delivered, the coordinator's transcript held no relay message (`relay_message_ids` empty, `mailbox_seconds` null, `unacked_delivery` `delivery_c4bd9a61a2ee` "not observed in capture"). | `./artifacts/t17-paid-run.log:25`, `./artifacts/evidence/C1.json` |
| C2 | FAILED | Same message for ask `ask1:38d4227f-...:tu:toolu_01UbE1ufvL5cDYtJga34yAVU`: ledger `delivered`, no relay message, `mailbox_seconds` null. | `./artifacts/t17-paid-run.log:32`, `./artifacts/evidence/C2.json` |
| C3 | SKIPPED | Not run: the suite stopped after the second failed case. | `./artifacts/t17-paid-run.log:14` |
| C4 | SKIPPED | Not run (same reason). C4 is the case that saves the title and sweep captures. | `./artifacts/t17-paid-run.log:15` |
| C5 | SKIPPED | Not run (same reason). | `./artifacts/t17-paid-run.log:16` |
| C6 | SKIPPED | Not run (same reason). | `./artifacts/t17-paid-run.log:17` |

The C1 and C2 failures are findings. They are not retried.

### What the evidence shows about the C1 and C2 failure (measured; the cause is UNVERIFIED)

- The coordinator's transcript (`./artifacts/evidence/transcripts/b0ca7d32-3e74-4448-b541-5ec8c41f1fc4.jsonl`) holds exactly one `orca-ide orchestration check --wait` call (at 02:46:22Z). Its result ended with C0's message at 02:49:11Z. At 02:49:15Z the coordinator called `AskUserQuestion` ("A worker session asks: should the report use format A (short) or format B (long)?") and made no further `check` call.
- The coordinator screen saved at the end of C0 and the one saved at the end of C1 are byte-identical (`cmp` on `./artifacts/evidence/screens/C0-coordinator.txt` and `C1-coordinator.txt`): the coordinator sat on that question menu through C1 and C2.
- So the likely cause is that the coordinator answered the relayed worker question with its own question menu instead of looping on `check`, which left it unable to read the C1 and C2 messages while the ledger (written by the sender's relay) already said `delivered`. This is the "ledger says delivered, no message arrived" case that the two-witness pass rule exists to catch, and it caught it. Whether the C1 and C2 messages reached the mailbox but were never read, or never reached it, is not shown by this evidence.

## 4. First-time gates, reported separately

| Gate | Result |
|---|---|
| C0 passes on the sender's own summary (Task 9) | passed live, once |
| Relay message parsed from the coordinator's `check` result with the ledger row (Task 1, Task 8) | failed in C1 and C2 (no message read); never exercised on a message live |
| Wrapped C3 summary parse (`relay_pass_summary`) | not reached (C3 skipped) |
| Title survives in `worker-show` `terminal.title` at ask and at end | not captured (C4 skipped) |
| Sweep captures (a) and (b) | not captured (C4 skipped) |

## 5. Values recorded for V2 and V3

- V2 (type of C4's push message): not recorded, because C4 did not run.
- V3 (ledger `receipt` against the transport `msg_` id, no equality asserted): not recorded, because no relay message was read in any case.

## 6. Follow-up (one line)

A relay pass writes `last_scan` to the owner's real Run ledger, because `SUPERCLAUDE_RUN_LEDGER` is unset in this session.
