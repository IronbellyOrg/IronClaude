# Paid relay suite: the one paid run for issue 1332 (for the coordinator)

This is Task 2 of the plan. A worker performs no paid external run (worker contract rule WC-9), so the coordinator runs it, **once**, from this checkout. No retry, resume or single-case rerun follows a harness error, a failed or errored case, a stop rule or a skip: the result is recorded and the plan goes on with its recording tasks.

- Checkout root: `/home/coder/workspaces/worktrees/IronClaude/issue-1332`
- Evidence folder (git-ignored, must be empty): `/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/eval-runs/issue-1332-paid-run`
- Log: `/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-paid-run.log`

## Step A: pre-run checks (bash; stop at the first failure, run nothing paid)

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 || exit 1
export LOG=/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-paid-run.log
export EVID=/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/eval-runs/issue-1332-paid-run
[ ! -s "$LOG" ] || { echo "log already has content: this plan allows one paid run"; exit 1; }
git fetch origin
{
  echo "starting-state checks, started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "HEAD: $(git rev-parse HEAD)"
  echo "origin/integration: $(git rev-parse origin/integration)"
  echo "rev-list count HEAD..origin/integration: $(git rev-list --count HEAD..origin/integration)"
  echo "diff stat origin/integration -- src tests: [$(git diff --stat origin/integration -- src tests)]"
  echo "status -- src tests: [$(git status --short -- src tests)]"
  echo "evidence folder entries: $(ls -A "$EVID" | wc -l)"
  echo "launchers: $(command -v orca-ide claude | tr '\n' ' ')"
} >> "$LOG"
[ "$(git rev-list --count HEAD..origin/integration)" = 0 ] || { echo "behind origin/integration"; exit 1; }
[ -z "$(git diff --stat origin/integration -- src tests)" ] || { echo "src or tests differ from origin/integration"; exit 1; }
[ -z "$(git status --short -- src tests)" ] || { echo "src or tests not clean"; exit 1; }
[ "$(ls -A "$EVID" | wc -l)" = 0 ] || { echo "evidence folder not empty"; exit 1; }
```

If a check fails, tell the plan's executor (the log then holds the failed checks and no run was made).

## Step B: the paid run (bash only; start it detached, because the cases wait several minutes each and a foreground tool call with a time limit could kill the single run)

One line joined with `;`, with `${PIPESTATUS[0]}` read in the same command list as the pipeline; the wrapper below groups the whole line so the background job covers pytest, not only the echo:

```bash
nohup bash -c 'cd /home/coder/workspaces/worktrees/IronClaude/issue-1332; env -u IRONCLAUDE_PAID_CAP_USD -u IRONCLAUDE_PAID_CAP_CALLS -u IRONCLAUDE_PAID_ADMIT_USD -u IRONCLAUDE_PAID_ADMIT_CALLS -u IRONCLAUDE_PAID_MAX_FAILED_CASES -u IRONCLAUDE_PAID_SPENT_USD -u IRONCLAUDE_PAID_SPENT_CALLS IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=/home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/eval-runs/issue-1332-paid-run uv run pytest tests/paid --paid-run -v -p no:cacheprovider 2>&1 | tee -a /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-paid-run.log; echo "exit status: ${PIPESTATUS[0]}" >> /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-paid-run.log' > /dev/null 2>&1 &
```

The command removes all seven inherited variables (the five limit overrides and the two earlier-spend variables), so the default caps apply: 25 USD, 600 calls, admission at 22 USD and 540 calls, two failed cases. `IRONCLAUDE_PAID_EVIDENCE` is read by the `suite` fixture in `tests/paid/test_terminal_asks_real.py`.

## What to expect

- The run starts the cases C0 to C6 in file order, with the free tests of `tests/paid` in the same invocation. The suite fixture saves one `<case>.json` per started case, `relay-messages.txt`, `overlay-hashes.json`, `titles/`, `sweeps/`, `screens/` and `transcripts/` into the evidence folder.
- It ends by itself at the end of the suite or at a stop rule (first harness error, any model id containing `opus`, an unknown cost, the cost or call cap, or the second failed case).
- It is finished when the log ends with pytest's summary line and a line `exit status: <n>`. Tell the executing session when that has happened; it then continues with Tasks 3 to 5.
- The suite's `make sync-dev` step writes git-ignored files under `.claude/`; they are never staged.
