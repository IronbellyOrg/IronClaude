# Rerun report: paid relay suite after the coordinator-brief fix (issue 1142 follow-up)

Package: .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926. Written by the executor of Task 5. All paths below are relative to the package.

## 1. Before any spend

| Check | Result | Log |
|---|---|---|
| `uv run pytest tests/paid -q` | 157 passed, 8 skipped | ./artifacts/t4-test.log:17 |
| `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` | 7 tests collected (C0 to C6) | ./artifacts/t5-collect.log |
| `make lint` and `uv run ruff format --check src/ tests/` | rc=0 and rc=0 | ./artifacts/t4-lint.log:161 and :163 |
| `make test` | 1 failed, 34685 passed, 70 skipped. The one failure, tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, came from a stale gitignored `.claude/` copy, not from this change. After `make sync-dev` (approved by the coordinator) that file passes: 8 passed. The full suite was not repeated (coordinator's instruction). | ./artifacts/t4-make-test.log:35073, ./artifacts/t4-sync-dev.log, ./artifacts/t4-verify-sync-rerun.log:12 |

Go: ./artifacts/go.md (the coordinator's words and the time). Caps: the repo defaults of tests/paid/budget.py (25 USD, 22 USD admission, 600 calls, 540 admission, max 2 failed cases); no `IRONCLAUDE_PAID_*` variable was set. A chat message that raised the caps to 50 USD and 1200 calls was not confirmed by the coordinator, so it was not used.

## 2. The run (exact command, run once)

```
IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=/home/coder/workspaces/worktrees/IronClaude/issue-1142/.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926/artifacts/evidence uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP
```

One start: 2026-12-08T16:59:26Z. End: 17:15:44Z (977.83 s). Output: ./artifacts/t5-paid-run.log (the summary line is :50, "2 failed, 2 passed, 3 skipped"). There was no second run, and none is planned. The evidence folder is ./artifacts/evidence (C0.json to C3.json, relay-messages.txt, screens/, transcripts/, overlay-hashes.json).

## 3. Result of each case

| Case | Result | What happened |
|---|---|---|
| C0 pilot (sender and relay) | PASS | The sender summary relayed the one ask and nothing failed or was skipped (./artifacts/evidence/C0.json, `sender_summary`). Its `scan` value was `coverage-unknown`, not `complete`. |
| C1 marker ask without dispatch | FAIL | The relay message reached the coordinator 155.0 s after the ask (limit 600 s), one ledger row, delivered with a receipt, poll channel (./artifacts/evidence/C1.json). The `continue` nudge left the ask pending, as required (gate c1_nudge). Then the real answer "Use format A." was typed, 60 s later one relay pass ran, and the ledger row still read `pending` instead of `reply_observed`: assertion "not closed by a real answer" (./artifacts/t5-paid-run.log:32-38). The gate c1_answer was not reached. |
| C2 selection ask | PASS | The relay message reached the coordinator 111.7 s after the ask; gate c2_pending: "still pending after a second relay pass"; the later relay pass was checked (./artifacts/evidence/C2.json). |
| C3 no relay for a suggestion or a quote | FAIL | The relay pass summary said `scan: coverage-unknown`, and `c3_pass_clean` requires `complete` (./artifacts/t5-paid-run.log:39-48). |
| C4 dispatch worker ask | SKIPPED | The suite stopped after two failed cases (MAX_FAILED_CASES=2): "OPEN BLOCKER: the suite stopped earlier". Not run. |
| C5 real automation, coordinator busy | SKIPPED | Same stop. Not run. |
| C6 two asks, crash and concurrency | SKIPPED | Same stop. Not run. |

The failures are findings and were not retried. Neither is about the coordinator opening a question menu.

## 4. Spend

Per the evidence JSON of the last case that ran (./artifacts/evidence/C3.json, `total_usd`): 16.0125 USD, basis "estimate", from five sessions with a transcript: coordinator 4.491, c0-worker 3.1445, c0-sender 3.5885, c1-worker 1.4781, c2-worker 3.3104, 16 model calls in all. Spend after C0: 10.6139 USD; after C2: 16.0125 USD. The cap of 25 USD and 600 calls was not reached. The sessions started by C3 (idle and quote workers) have screens in the evidence folder but are not in these totals, so the true spend is somewhat higher than 16.01 USD; the budget check was not re-run after C3. No model call was refused by the cap.

## 5. Relay messages, coordinator tools, C4 push, captures

Relay messages the coordinator received (./artifacts/evidence/relay-messages.txt):

- C1: `[ASK-RELAY] ask1:512e4b51-edc5-48fa-8da5-c518d3e8896a:rec:fb0ae80a-52f0-40a4-b882-4d04e4340e2d#0`, Kind: marker, First seen 2026-12-08T17:05:00Z, "Should the report use format A or format B? A: short. B: long." (message id `msg_04e6f9b25007`)
- C2: `[ASK-RELAY] ask1:032d5a77-a127-46c2-9c45-d9e46b959ee5:tu:toolu_01WLve44YjtN4dvXbKZBPeCr`, Kind: selection, First seen 2026-12-08T17:10:46Z, "Which colour?" with options 1 Red, 2 Green, 3 Blue (message id `msg_2ef0ab313dc2`)
- C0 and C3 print no relay body: C0 relays through the sender summary, C3 expects none.

`coordinator_tools` of each case (from the transcript path already known when the case ended; a case where the transcript was not resolved would read "absent: transcript not resolved", and that did not happen):

| Case | coordinator_tools |
|---|---|
| C0 | Bash, Bash |
| C1 | Bash, Bash, Bash |
| C2 | Bash, Bash, Bash, Bash |
| C3 | Bash, Bash, Bash, Bash |
| C4 to C6 | not run (no evidence file) |

C4 did not run: no push-message type and no ledger `receipt` against a transport `msg_` id were recorded, and there are no title or sweep captures (`terminal.title` at ask and at end, `paid-test:` prefix survival): see ./artifacts/u3-gate-inputs.md.

## 6. Did the coordinator open a question menu?

No, in none of the four cases that ran. The `coordinator_tools` lists hold only `Bash` calls (no `AskUserQuestion`), the new menu check never fired (no HarnessError naming a question menu in ./artifacts/t5-paid-run.log), and the relay messages of C1 and C2 reached the coordinator in 155 s and 112 s, where the first rerun (before this fix) had the coordinator sit on a menu. UNVERIFIED which of the two changes did it, the new brief wording or the `--disallowedTools AskUserQuestion` flag on its launch: the saved screens do not show the command line, and no case ran without the deny flag. The coordinator launched and worked, so the installed `claude` (2.1.337) accepted the flag.

## 7. What this run shows and does not show

- C1 and C2 now deliver the relay message to the coordinator, and C0 passes: the question-menu failure of the first rerun did not recur in this run.
- The suite still does not pass. Two other failures stopped it: C1 (the real answer did not turn the ask into `reply_observed` after one pass 60 s later) and C3 (the pass summary scan is `coverage-unknown`, not `complete`; the same value shows in C0's sender summary). C4 to C6, and so the push-type, receipt and title or sweep gates, were never reached.
