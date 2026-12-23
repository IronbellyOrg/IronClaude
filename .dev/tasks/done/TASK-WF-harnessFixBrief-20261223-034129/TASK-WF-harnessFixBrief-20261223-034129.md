---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-harnessFixBrief-20261223-034129
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Stop the paid test harness from typing the launch command into a running session

Source: ./source.md
Goal: A launch attempt that starts Claude is never judged failed because of an earlier attempt's error line, a free test shows it, and the plan names the exact 60 USD rerun command.

## Constraints

- Change only `tests/paid/harness.py` and `tests/paid/test_harness.py`. No product code under `src/`, no change to `tests/paid/timing.py`, `tests/paid/budget.py` or `tests/paid/test_terminal_asks_real.py`.
- The pass rule stays: the received relay message plus the ledger record. `marker_worker` still takes the first marker line.
- No paid run: no test is run with `--paid-run` or `IRONCLAUDE_PAID_RUN=1`. The coordinator runs the rerun after the merge.
- The pull request says `Refs IronbellyOrg/IronClaude#1332`, never a closing word. No merge.

## Phase 1: Harness fix

## Task 1: Judge each launch attempt only by its own screen output

`Suite._claude` in `tests/paid/harness.py` types the launch command, waits 6 s, reads the whole visible screen and types the command again (at most 3 sends, 30 s apart) while the screen matches `LAUNCH_FAILED`. After one real exec failure the second attempt starts Claude, but the first attempt's error line is still visible, so the harness judges the good attempt failed and types the command a third time, into the running Claude session (seen in the C1 case of the paid run: see `./source.md`, section Cause).

Every typed line holds the session id (`claude_command` adds `--session-id <id>`), and the error text does not. So, before the `LAUNCH_FAILED` search, join the screen lines (a terminal wraps a long command) and keep only the text after the last occurrence of the session id. When the id is not on the screen, the whole screen is searched, as now. Keep the number of attempts, the waits, the command and `LAUNCH_FAILED` as they are. Add no second guard. Keep the existing comments and add one line that says why the earlier text is cut off.

In `tests/paid/test_harness.py`, next to `test_the_launch_retry_resends_only_on_the_real_exec_failure`, add one free test that reproduces the double start with a fake terminal that keeps earlier lines, as a real screen does: every `terminal send` appends the typed text to the screen; after the first send the screen also gets the exec failure line (`/usr/local/bin/claude: 9: exec: /opt/node/bin/claude: not found`); after every later send it gets the output of a started session and no failure. The test asserts exactly 2 sends. Run it before the harness change and record that it fails there with 3 sends.

Acceptance criteria:
- On the current harness the new test fails because there are 3 sends; after the change it passes with exactly 2. Both outputs are saved in `./artifacts/t1-double-start.log`.
- The new test also asserts that the second send is the same launch command, so a real exec failure is still retried.
- `test_the_launch_retry_resends_only_on_the_real_exec_failure` and `test_the_launch_retry_ignores_the_wrapper_warning` pass with their text unchanged.
- `uv run pytest tests/paid -q -p no:cacheprovider` passes with the paid cases skipped; the output is added to `./artifacts/t1-double-start.log` and no skipped paid case is reported as live proof.
- Both callers of `_claude` (`Suite.start_worker` and the coordinator launch) keep the same signature and return value.

## Phase 2: Rerun instructions

## Task 2: Record the exact 60 USD rerun command for the coordinator

Depends on: Task 1

Write `./artifacts/rerun-command.md` holding the two commands below, the limits in plain words and what the figures mean. The coordinator runs them after the merge; a worker runs neither.

Checks first, in the checkout (each line must succeed; stop at the first that does not). The branch is fast-forwarded to the merged integration branch, and neither the evidence folder nor the log may exist. If this checkout has been removed by then, both commands take the path of any other clean checkout that can be fast-forwarded to the integration branch:

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 &&
git fetch origin &&
git merge --ff-only origin/integration &&
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/integration)" ] &&
[ -z "$(git status --short -- src tests)" ] &&
mkdir -p .dev/eval-runs &&
[ ! -e .dev/eval-runs/issue-1332-paid-run-2 ] &&
[ ! -e .dev/eval-runs/issue-1332-paid-run-2.log ] &&
echo ready
```

Then the one run, started detached because it takes more than 44 minutes:

```bash
nohup bash -c 'cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 || exit 1; env -u IRONCLAUDE_PAID_MAX_FAILED_CASES -u IRONCLAUDE_PAID_SPENT_USD -u IRONCLAUDE_PAID_SPENT_CALLS IRONCLAUDE_PAID_CAP_USD=60 IRONCLAUDE_PAID_CAP_CALLS=1440 IRONCLAUDE_PAID_ADMIT_USD=57 IRONCLAUDE_PAID_ADMIT_CALLS=1380 IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE="$PWD/.dev/eval-runs/issue-1332-paid-run-2" uv run pytest tests/paid --paid-run -v -p no:cacheprovider 2>&1 | tee -a .dev/eval-runs/issue-1332-paid-run-2.log; echo "exit status: ${PIPESTATUS[0]}" >> .dev/eval-runs/issue-1332-paid-run-2.log' > /dev/null 2>&1 &
```

Limits to state in the file: cost cap 60 USD; call cap 1440 (the default 24 calls per USD); a new case is admitted only while spend plus its expected cost stays within 57 USD and the calls so far are below 1380 (the default reserve of 3 USD and 60 calls below the caps); two failed cases still stop the suite (default). Figures from the earlier run are the harness's deliberately high estimates: 24.66 USD and 29 calls for C0 to C3 in about 44 minutes. C4, C5 and C6 did not run then, so the cost and duration of a full run are not measured. The run is finished when the log ends with pytest's summary line and a line `exit status: <n>`.

Acceptance criteria:
- `./artifacts/rerun-command.md` holds both commands exactly as above, with `IRONCLAUDE_PAID_CAP_USD=60` and `IRONCLAUDE_PAID_CAP_CALLS=1440`.
- Every variable the command sets or unsets exists in `tests/paid/budget.py`, `tests/paid/harness.py` or `tests/paid/test_terminal_asks_real.py`; the reviewer checks each name against those files.
- With those four values set, `limit` in `tests/paid/budget.py` returns 60.0, 1440, 57.0 and 1380: shown by one `uv run python -c` line that only reads the limits, its output saved in `./artifacts/t2-limits.log`. Nothing paid is started.
- The file states that the total for all cases is not measured.
