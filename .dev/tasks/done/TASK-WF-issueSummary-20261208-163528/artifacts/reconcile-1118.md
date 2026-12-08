# Reconciliation of issue 1118 with issue 1142, run of 2026-12-08

Evidence: `./paid-run/results.md` (one row per case), `./paid-run/u3-gate-reading.md`, `./paid-run/halted.md`. No GitHub write was made by this run.

## Disposition

Issue 1118 is NOT satisfied. The four review findings and the harness-printed relay line are done and merged. The relay cases C1 to C6 are not all PASS: after the rerun, C0, C4 and C5 PASS and C1, C2, C3 and C6 FAIL. 1118 stays open until those cases pass or the owner accepts the failures.

## Original acceptance against the state now

| Acceptance of 1118 | State | Evidence |
|---|---|---|
| Marker comparison no longer hides a longer marker | Done, merged | PR 1145 (commit 606ee13e3); `tests/sweep/test_asks.py` |
| C5 command match is exact, not a substring | Done, merged | PR 1145; `tests/paid/timing.py` (`_runs_command`) |
| C5 busy check covers the relay time | Done, merged; the C5 busy window held in this run | PR 1145; `./paid-run/attempt-2/C5.json` (busy window, `delivered_at` inside it, mailbox arrival after it) |
| Automation budget window starts before the create call | Done, merged | PR 1145 (`NET_START_SKEW_S`, `tests/paid/harness.py`) |
| The `[ASK-RELAY]` line is printed by the harness, not left to the model | Done, merged, and seen working | PR 1225 (issue 1142 U1); the line is printed and saved for C4 and C5 (`./paid-run/relay-messages.txt`, `./paid-run/attempt-2/relay-messages.txt`) |
| Skills that wait for a person print the `DECISION NEEDED:` marker | Done, merged (a 1142 item, not a 1118 criterion) | PR 1226 (issue 1142 U2) |
| C1 recorded PASS or FAIL | FAIL | `./paid-run/results.md` row C1 |
| C2 recorded PASS or FAIL | FAIL | row C2 |
| C3 recorded PASS or FAIL | FAIL: the relay pass summary said `coverage-unknown` | row C3; `./paid-run/run-1.log` (lines 39-40) |
| C4 recorded PASS or FAIL | PASS (61.63 s) | row C4; `./paid-run/C4.json` |
| C5 recorded PASS or FAIL | PASS in attempt 2 (222.604 s); attempt 1 halted on a harness error that is now fixed | row C5; `./paid-run/halted.md` |
| C6 recorded PASS or FAIL | FAIL at its first ask | row C6; `./paid-run/attempt-2/C6.json` |

## What remains and who owns it

| Item | Owner | What is known |
|---|---|---|
| C1, C2 and C6 fail because the coordinator model called `AskUserQuestion` and ran no `orchestration check` for about 29 minutes, so the relays reached its mailbox late (C1, C2) or not at all within the window (C6) | The coordinator decides whether to file a follow-up under issue 1142 (the coordinator brief in `tests/paid/harness.py` does not forbid asking a person) | `./paid-run/results.md`, section "Cause of the C1, C2 and C6 failures" (a reading of the transcripts; C6 not traced further) |
| C3 fails closed on `coverage-unknown` (the relay pass summary was not `complete`) | Issue 1142 (the C3 summary reading, design 3.2) | `./paid-run/C3.json`, `./paid-run/run-1.log` |
| The U3 sweep flag (paid-test sessions marked by title) is not built; its gate is deferred because the captures were incomplete and taken before the ask was visible | Issue 1142 | `./paid-run/u3-gate-reading.md`; the V1 answer is yes (the `paid-test:<run>:<name>` title survives at ask and at end) |
| The harness does not save the ledger `receipt` or the push message type to the case notes (V3 is unrecorded; V2 is read from the transcript: subject "Question", type "question") | Issue 1142 | `./paid-run/results.md`, section "V2 and V3" |
| The false Dispatch ask from a coordinator command that holds the text `orchestration ask --question` | The coordinator (already filing it) | `src/superclaude/cli/sweep/asks.py` `_dispatch_asks`; this run's C4 passed the spec through a file, as before |
| INV-001, a killed pytest skipping teardown | A person | Not hit in this run: the paid run was started as a background job and both automations were removed (`automation_removed: true`) |

## Text the coordinator may post on issue 1118 (not posted here)

"Paid rerun of 2026-12-08 on the merged 1142 harness: C0, C4 and C5 PASS; C1, C2, C3 and C6 FAIL. C1, C2 and C6: the coordinator model blocked on an `AskUserQuestion` call and ran no `check` for about 29 minutes, so relay messages arrived late or not within the window. C3: relay pass coverage unknown. One harness defect found and fixed in this run: `automations runs` takes `--id` (it had halted C5). The U3 gate is deferred (captures incomplete). Four original review findings and the harness-printed line are done and merged (PRs 1145, 1225, 1226). 1118 is not satisfied until C1, C2, C3 and C6 pass or the owner accepts them. Evidence: `.dev/tasks/done/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/results.md` once archived."
