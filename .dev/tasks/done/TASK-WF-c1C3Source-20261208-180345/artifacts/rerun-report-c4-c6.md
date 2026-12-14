# Second paid run: C4 to C6 with doubled spend limits (issue 1142, outside the plan, at the user's direction)

This run is not part of Task 6 of the plan, whose constraints say the paid suite runs once. After the first run (./rerun-report.md) the user, in chat, said: "yes, open the PR / double all spend limites, / Proceed wiht C4 to C6" (recorded in ./go-2.md). Paths below are relative to the package `artifacts/` folder.

## 0. The answer first

- C4 failed and C5 failed, so C6 was skipped by the two-failed-cases stop. C0 to C3 were not repeated. Estimated spend: 9.4695 USD, under the doubled 50 USD cap and far under the 1200 calls.
- **C4: the worker backgrounded its own ask, so the sweep saw no ask.** The `c4-worker` (haiku) ran `orca-ide orchestration ask --question 'DECISION NEEDED: use A or B?' --timeout-ms 1500000` with `run_in_background: true` (./evidence-c4-c6/transcripts/dd7a8600-1d34-4a0a-bf64-0b0368f4b278.jsonl, the Bash tool call with id `call_83d0c3e2eb2646c29b575878`). Claude Code answered at once with "Command running in background with ID: ...", and the sweep reads an ordinary tool result as the answer to a Dispatch ask, so it found no open ask: both sweep captures read 0 asks (./evidence-c4-c6/sweeps/default/result.json and sweeps/run/result.json, `asks: []`). The failure is `no relay message for ask1:dd7a8600-...:tu:call_83d0... in the coordinator's mailbox ... ledger delivery None` (./t6b-paid-run.log:22). This is worker behaviour plus a gap in the C4 prompt (it does not say to run the command in the foreground); it is not the transcript window. Whether the sweep should treat a "running in background" result as still open is a product question for the owner, not changed here.
- **C5: cause not established.** The failure is `the relay pass did not send the ask while the coordinator was busy` (./t6b-paid-run.log:27). What the evidence shows: ./evidence-c4-c6/C5.json has `automation_sessions: []`, `delivered_at: null` and `mailbox_arrival: null` (the real automation started no session and nothing arrived in the mailbox). The C5 worker transcript (6dc23651-6b9e-43dc-9604-c6790d578a08.jsonl) has no tool call, which is what its prompt asks for ("using no tool"), and the coordinator transcript (c074a400-8bfa-4c1b-9960-865456a643ea.jsonl) holds two rejected tool uses, both from the harness's own Escape interrupt before a typed instruction (tests/paid/test_terminal_asks_real.py:511-513 for C4; the C5 step does the same), so they are not a cause. I did not look further and did not rerun. The cause stays UNVERIFIED.
- **C6: skipped** by the stop after two failed cases (`MAX_FAILED_CASES = 2`, which was not raised).
- The relay scan itself was not the problem in this run: in the sweep captures `unknown_rows` is the same two long Coordinator sessions of this host as before.

## 1. Command (run once, 2026-12-08T19:43:22Z to 20:08:19Z, 1495.41 s)

```
IRONCLAUDE_PAID_CAP_USD=50 IRONCLAUDE_PAID_ADMIT_USD=44 IRONCLAUDE_PAID_CAP_CALLS=1200 IRONCLAUDE_PAID_ADMIT_CALLS=1080 IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package>/artifacts/evidence-c4-c6 uv run pytest tests/paid/test_terminal_asks_real.py -k "c4 or c5 or c6" --paid-run -s -rP
```

Output: ./t6b-paid-run.log (summary line :29, "2 failed, 1 skipped, 4 deselected"). Only the four spend limits were doubled (25 to 50 USD, 22 to 44 USD admission, 600 to 1200 calls, 540 to 1080 admission); the failed-case limit and the no-Opus rule were not changed.

## 2. Result of each case

| Case | Result | What happened |
|---|---|---|
| C4 dispatch worker ask | FAIL | See section 0: backgrounded ask, no ask seen, no relay message. The push (`push_seconds` 0.49) was recorded before the failure (./evidence-c4-c6/C4.json). |
| C5 real automation, coordinator busy | FAIL | See section 0: the relay pass did not send the ask; cause not established. |
| C6 two asks, crash and concurrency | SKIPPED | The suite stopped after two failed cases. |

## 3. Spend

9.4695 USD, basis "estimate" (./evidence-c4-c6/C5.json, `total_usd`): coordinator 4.5741 and c4-worker 4.8954 (C4 shows 0.0 because its cost table is written before the sessions are counted). With the first run (21.3095 USD) the two runs cost about 30.8 USD in total. The estimate table is built to overcount.

## 4. First-time gates for C4 to C6 (observation only)

| Gate | Result |
|---|---|
| c4_one_row | not reached (no row) |
| c5_find_runs | not reached |
| c6_settlement | not reached |

Title capture of the C4 worker at ask: `terminal.title` was `paid-test:run_f26584d6197f:c4-worker`, so the `paid-test:` prefix survived at ask (./evidence-c4-c6/titles/at-ask-worker-show-ctx_7bed0ad9da64.json); no capture at the end was made because the case failed first. The harness evidence (C4.json) holds no push message type and no ledger `receipt` (no ledger row), but the coordinator transcript shows the push: type `question`, transport id `msg_883b09b89cb0`, carrying the worker's question, received at 2026-12-08T19:46:37Z (c074a400-8bfa-4c1b-9960-865456a643ea.jsonl; `push_seconds` 0.49 in C4.json). The coordinator used only Bash tools in both cases (./evidence-c4-c6/C4.json and C5.json, `coordinator_tools`); no question menu.

## 5. What this means

C4, C5 and C6 remain unproven. The C4 failure points at the test prompt and a sweep rule, not at this plan's change. A later run needs a C4 prompt that says to run the ask in the foreground (or a decision to treat a backgrounded ask as open), and an explanation of C5, before it is worth another paid attempt.
