# Issue 1332: stop the paid test harness from typing the launch command into a running session

## The task (from the coordinator, 2026-12-23)

The owner answered in chat on 2026-12-23: "everything approved except 10 - hold until 80%". Item 7 was: first fix the test setup, then the coordinator reruns the paid relay suite with a 60 USD limit.

"Please merge origin/integration, plan and build the C1 harness fix (the launch command was typed a second time, so the harness waited for the first marker's id while the sweep relayed the second; keep the pass rule: the received message plus the ledger record), with a free test that reproduces the double start. Open it as a new pull request with Refs. In the plan name the exact rerun command with the 60 USD limit and a matching call limit, long enough for C1, C2, C4, C5 and C6. I start that run after the merge."

The branch is already level with origin/integration (28d5ec0c9).

## Cause (checked against the saved run evidence)

- `tests/paid/harness.py`, `Suite._claude` (lines 445-471) is the only code that types a session launch command more than once (the C4 case types its worker's command once, with no retry). It types the command, waits 6 s, reads the whole visible terminal screen, and types it again (up to 3 times) while the screen matches `LAUNCH_FAILED` (`exec: ...claude: not found`, seen while Claude Code replaces its own binary).
- After one real failure the second attempt starts Claude, but the first attempt's error line is still on the screen. The check reads it again, judges the good attempt failed, waits 30 s and types the command a third time, this time into the running Claude session.
- Evidence: the C1 worker's first transcript record came 41 s after the case started (the other cases: about 3 s), and the typed-again command arrived 45 s after that (6 s check, 30 s wait, plus terminal calls). The error line itself is not in the saved screens: it had scrolled off by the time they were saved.
- Saved evidence (git-ignored, local): `.dev/eval-runs/issue-1332-paid-run/` (`C1.json`, `screens/C1-c1-worker.txt`, `transcripts/e247d21f-*.jsonl`).

## Required change

1. In `Suite._claude`, judge each attempt only by what the screen shows after that attempt's own typed command. Smallest form: join the screen lines and keep only the text after the last occurrence of the session id (every typed command holds it; the error text does not), then apply `LAUNCH_FAILED` to that text. No second guard, no change to the command, the number of attempts or the waits.
2. A free test in `tests/paid/test_harness.py` with a fake terminal that keeps earlier lines, as a real screen does: the first launch prints the exec failure, the second starts. Exactly 2 sends. The current code sends 3 (show this failure before the fix).
3. The existing test `test_the_launch_retry_resends_only_on_the_real_exec_failure` must still pass unchanged (1, 2 and 3 sends).
4. No change to the pass rule (received message plus ledger record), `marker_worker`, `timing.py`, the cases, the budget code or any product code under `src/`.

## The plan must name the rerun command (run by the coordinator after the merge, never by a worker)

- One full run of the suite (`uv run pytest tests/paid --paid-run`), no case selection, from a checkout equal to origin/integration after the merge.
- Limits: cost cap 60 USD; call cap 1440 (the default ratio of 600 calls per 25 USD); admission at 57 USD and 1380 calls (the same reserve below the cap as the defaults: 3 USD and 60 calls). All four variables must be set: a cap alone leaves admission at 22 USD.
- Failed-case limit stays at the default 2. The earlier-spend variables `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` are unset: the 60 USD is for this run.
- A new, empty, git-ignored evidence folder, not the old one.
- Past figures (the harness's deliberately high estimates): 24.66 USD and 29 calls for C0 to C3, about 44 minutes. C4 to C6 have never run in this series, so the total for all cases is not measured.

## Out of scope

No paid run by the worker. No merge. The pull request says `Refs`, not `Fixes`.
