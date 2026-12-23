# Issue 1332: the paid rerun with a 60 USD limit

## In plain words

Background: the harness fix needs one full paid run of the relay suite to show C1, C2, C4, C5 and C6 pass. The coordinator runs it after the pull request is merged; a worker never does.
What each answer does: No answer needed.
Risks: the run can spend up to 60 USD. C4 to C6 have not run in this series, so the total for all cases is not measured.

## Checks first

Each line must succeed; stop at the first that does not. The branch is fast-forwarded to the merged integration branch, and neither the evidence folder nor the log may exist. If this checkout has been removed by then, both commands take the path of any other clean checkout that can be fast-forwarded to the integration branch.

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

## The one run

Started detached because it takes more than 44 minutes:

```bash
nohup bash -c 'cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 || exit 1; env -u IRONCLAUDE_PAID_MAX_FAILED_CASES -u IRONCLAUDE_PAID_SPENT_USD -u IRONCLAUDE_PAID_SPENT_CALLS IRONCLAUDE_PAID_CAP_USD=60 IRONCLAUDE_PAID_CAP_CALLS=1440 IRONCLAUDE_PAID_ADMIT_USD=57 IRONCLAUDE_PAID_ADMIT_CALLS=1380 IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE="$PWD/.dev/eval-runs/issue-1332-paid-run-2" uv run pytest tests/paid --paid-run -v -p no:cacheprovider 2>&1 | tee -a .dev/eval-runs/issue-1332-paid-run-2.log; echo "exit status: ${PIPESTATUS[0]}" >> .dev/eval-runs/issue-1332-paid-run-2.log' > /dev/null 2>&1 &
```

## Limits

- Cost cap: 60 USD.
- Call cap: 1440 (the default 24 calls per USD).
- A new case is admitted only while spend plus its expected cost stays within 57 USD and the calls so far are below 1380 (the default reserve of 3 USD and 60 calls below the caps).
- Two failed cases still stop the suite (default).

## What the figures mean

Figures from the earlier run are the harness's deliberately high estimates: 24.66 USD and 29 calls for C0 to C3 in about 44 minutes. C4, C5 and C6 did not run then, so the cost and duration of a full run are not measured. The run is finished when the log ends with pytest's summary line and a line `exit status: <n>`.
