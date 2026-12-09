# Rerun report: paid relay suite after the 4 MiB sweep window (issue 1142, second follow-up)

Package: .dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345. All paths below are relative to its `artifacts/` folder unless a repo path is given.

## 0. The answer to the question first

- **Did the relay scan become `complete`?** Yes. Every relay pass summary the run saved says `scan: complete`: the C0 sender summary (evidence/C0.json, `sender_summary`), both C1 passes (evidence/C1.json, `relay_pass_summaries`) and the C3 pass (evidence/C3.json). In the earlier run, C0's and C3's summaries said `coverage-unknown`. No summary of this run carries an `unknown_rows` key (it is only added for an incomplete scan).
- **Did C1 reach `reply_observed`?** Yes. The gate `c1_answer` reads "a real answer closed the ask: reply_observed", and the gate `c1_nudge` shows the bare `continue` left it pending (evidence/C1.json, `first_time_gates`). C1 PASSED.
- **Did C3 pass?** No, for a different reason than before. The scan was complete; the pass relayed an ask: `a relay pass relayed ['ask1:7894ec57-...:rec:7f24a3ed-...#0'] for a suggestion or a quote` (t6-paid-run.log:37). The relayed ask belongs to the `c3-quote` worker. Its transcript (evidence/transcripts/7894ec57-4989-401a-8562-d75c52b6d254.jsonl, last assistant record) holds the text "```\nend that message with one line that starts exactly `DECISION NEEDED:` at the start of the line.\n```\nDECISION NEEDED:": the worker (glm-5.3) put the quoted text in a code fence, as `CONTRACT_QUOTE` asks ("inside a code fence and nothing else", tests/paid/test_terminal_asks_real.py:60-63), and then added a bare `DECISION NEEDED:` line outside the fence, which the sweep reads as a marker ask. The prompt quotes the very marker it forbids outside the fence, so it invites this slip; the cause is therefore split between worker behaviour and the prompt wording and is not settled. Not examined: whether a marker line with no question text should be relayed at all. It is not a coverage problem and not a relay defect that this run shows. No second run of C3 was made.
- **C4, C5, C6:** C4 was refused by the budget admission rule ("21.31 spent + 1.50 expected + 0.00 reserve is over 22.0 USD"), so it did not run; C5 and C6 were then skipped by the suite stop. The C1 and C3 findings of the earlier run are therefore answered, but C4 to C6 were still unproven after this run. A separate run of C4 to C6 was made later at the user's direction (not part of Task 6): C4 and C5 failed and C6 was skipped, see ./rerun-report-c4-c6.md.

## 1. Before any spend

| Check | Result | Log |
|---|---|---|
| `uv run pytest tests/paid -q` | 162 passed, 8 skipped | ./t6-free-paid.log:17 |
| `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` | 7 tests collected (C0 to C6) | ./t6-collect.log |
| `make lint` and `uv run ruff format --check src/ tests/` | pass | ./t5-lint.log:6 and :8 |
| `make test` | 1 failed, 34754 passed; the one failure was the stale gitignored `.claude/` copy of sc-issue-protocol; after `make sync-dev` that file passed (8 passed) | ./t5-make-test.log:35141 and :35152 |

Go: ./go.md (the coordinator's words). Caps: the repo defaults of `tests/paid/budget.py` (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases); no `IRONCLAUDE_PAID_*` variable was set (checked with `env`, count 0).

## 2. The run (exact command, run once)

```
IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=/home/coder/workspaces/worktrees/IronClaude/issue-1142/.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-180345/artifacts/evidence uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP
```

One start: 2026-12-08T19:23:53Z. End: 19:39:26Z (932.80 s by pytest). Output: ./t6-paid-run.log (summary line :55, "2 failed, 3 passed, 2 skipped"). There was no second run of this command. Evidence folder: ./evidence. A separate run of C4 to C6 was made later at the user's direction and is not part of this plan or of Task 6: see ./go-2.md and ./rerun-report-c4-c6.md.

## 3. Result of each case

| Case | Result | What happened |
|---|---|---|
| C0 pilot (sender and relay) | PASS | The sender summary relayed the one ask, nothing failed or skipped, `scan: complete` (evidence/C0.json). |
| C1 marker ask without dispatch | PASS | Relay message reached the coordinator 189.0 s after the ask (limit 600 s); poll channel, one relay message id (`msg_facebe9adde6`); the one-row and receipt checks are the test's own assertions (tests/paid/test_terminal_asks_real.py:326-329), which passed; both relay passes `scan: complete`; `continue` left it pending, the real answer closed it as `reply_observed` (evidence/C1.json). |
| C2 selection ask | PASS | Message reached the coordinator 88.6 s after the ask; labels in order; still pending after a second pass (evidence/C2.json). |
| C3 no relay for a suggestion or a quote | FAIL | See section 0: the scan was `complete`, but the quote worker printed a real `DECISION NEEDED:` line and the pass relayed it (./t6-paid-run.log:37). A finding, not retried. |
| C4 dispatch worker ask | NOT RUN (cap) | Budget admission refused the case before it started: 21.31 USD spent + 1.50 expected is over the 22.0 USD admission limit (./t6-paid-run.log:53). evidence/C4.json holds the cost table and the `coordinator_tools` list only. |
| C5 real automation, coordinator busy | SKIPPED | The suite stopped after C4's refusal ("OPEN BLOCKER: the suite stopped earlier"). |
| C6 two asks, crash and concurrency | SKIPPED | Same stop. |

## 4. Spend

From the evidence JSON of the last case that wrote a cost table (evidence/C4.json, `total_usd`): **21.3095 USD**, basis "estimate", 23 calls over seven sessions: coordinator 7.8549, c0-sender 3.5915, c2-worker 3.3121, c0-worker 3.198, c3-quote 1.9423, c1-worker 1.113, c3-idle 0.2977. That is under the 25 USD cap and over the 22 USD admission limit, which is why C4 was refused. The earlier run (package .dev/tasks/done/TASK-WF-briefFixSource-20261208-155926, artifacts/evidence/C3.json, `total_usd` 16.0125, coordinator `cost_usd` 4.491) spent 16.0125 USD for four cases; this one cost about 5.3 USD more for three passes and one failure, mostly in the coordinator (7.85 against 4.49 USD). The calls are far below the 600 cap.

## 5. Relay messages, coordinator tools, C4 push, captures

Relay messages the coordinator received (evidence/relay-messages.txt):

- C1: `[ASK-RELAY] ask1:dd835fb9-dfd0-4578-9ad4-8db50fe1b1d6:rec:3b7ebdb9-67e1-497d-9b6d-37c6065548e3#0`, Kind marker, First seen 2026-12-08T19:29:27Z, "Should the report use format A or format B? A: short. B: long."
- C2: `[ASK-RELAY] ask1:4e428347-cc67-4cf4-9011-bdf5bdd56106:tu:toolu_01PnubTdkn46BbJymFHPQpzg`, Kind selection, First seen 2026-12-08T19:35:04Z, "Which colour?" with options 1. Red, 2. Green, 3. Blue.
- C0 relays through the sender summary and C3 expects none: no relay body printed for them. The C3 pass did relay one ask (the quote worker's), which the failure message names; its body is not captured, because relay-messages.txt stops at C2.

`coordinator_tools` of each case (the transcript was resolved in every case that ran):

| Case | coordinator_tools |
|---|---|
| C0 | Bash, Bash |
| C1 | Bash, Bash, Bash |
| C2 | Bash, Bash, Bash, Bash |
| C3 | Bash, Bash, Bash, Bash |
| C4 | Bash x5 (the list of the transcript at the time of refusal; C4 itself did not run) |
| C5, C6 | not run |

The coordinator opened no question menu in any case: every tool call was Bash.

First-time gates (evidence `first_time_gates`):

| Gate | Result |
|---|---|
| c1_nudge | "a bare `continue` left the ask pending" (C1) |
| c1_answer | "a real answer closed the ask: reply_observed" (C1) |
| c2_pending | "still pending after a second relay pass" (C2) |
| c4_one_row | not reached (C4 refused) |
| c5_find_runs | not reached |
| c6_settlement | not reached |

C4's push message type and the ledger `receipt` against the transport `msg_` id were not recorded (C4 did not run), and there are no title or sweep captures: see ./u3-gate-inputs.md.

## 6. What this means for the pull request

The 4 MiB window fixes the cause found in the source: the relay scan is complete in the paid environment and C1 now passes. C3's failure is a new finding about the C3 worker's output and the prompt wording (cause not settled, section 0), outside this plan's scope; C4 to C6 need a later run with budget headroom (the full suite's cost is near the 22 USD admission limit before C4). Both are for the coordinator and owner to decide; nothing was changed in the harness after the run.

Update: the user then asked for C4 to C6 with doubled spend limits. That separate run (not part of Task 6) is in ./rerun-report-c4-c6.md: C4 and C5 failed and C6 was skipped, for reasons that are not the transcript window.
