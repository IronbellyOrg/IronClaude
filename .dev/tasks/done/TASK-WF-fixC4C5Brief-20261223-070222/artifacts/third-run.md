# Issue 1332: the third paid run

## In plain words

Background: the second paid run failed C4 and C5. Their fixes are merged before this run. Everything here needs the owner's go; a worker never runs it.
What each answer does: Go: the short session below, then, only if it passes, one full run of at most 60 USD. No go: nothing runs.
Risks: that the setting keeps the coordinator's wait in the foreground is not proven; the short session is there to show it.

## First: one short model session

It shows whether a waiting command stays in the foreground when a message arrives and the variable `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` is set. Run the steps twice: first **without** the variable (the control), then with it.

Steps for one session:
- In a new Orca terminal start `claude --model sonnet --session-id <new uuid>` (control), or `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 claude --model sonnet --session-id <new uuid>`.
- Have it run `orca-ide orchestration run-create --objective 'foreground check' --json`, then `orca-ide orchestration check --wait --timeout-ms 120000 --json` with a Bash timeout of 600000 ms.
- While that waits, type a line into it: `orca-ide terminal send --terminal <handle> --enter --text hello`.
- Read `~/.claude/projects/*/<uuid>.jsonl`.

Control (without the variable): the line is queued (`queue-operation` `enqueue`) while the check waits, and `Command was moved to the background` is there. If that text is absent, the session shows nothing about the variable: do not go on.

With the variable: **pass** when the line is queued while the check waits and `Command was moved to the background` is absent. **Fail** when that text is there; then the full run is not started. With no queued line the session shows nothing and is repeated.

### One Haiku turn

The test code now names `claude-haiku-5-5` for every session it starts, so `haiku` does not reach the shared gateway pool `claude-gw-tier2` (owner, 2026-12-23: "remove glm 5.4 from all testing"). This turn shows that the gateway serves that name. Run it in a new Orca terminal:

```bash
if d=$(mktemp -d) &&
   (cd "$d" && HOME="$d" ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5 claude -p --model haiku 'Reply with the single word ready.') &&
   m=$(grep -ho '"model":"[^"]*"' "$d"/.claude/projects/*/*.jsonl) &&
   printf '%s\n' "$m" | sort | uniq -c &&
   ! grep -qvxE '"model":"claude-haiku-5-5(-[0-9]{8})?"' <<<"$m"
then echo PASS; else echo FAIL; fi
```

The empty home folder makes `claude` start without `ccsession`, as in the test sessions. **Pass** only when the last line printed is `PASS`: it replied, and at least one model line and no other model was recorded. **Fail** otherwise; then the full run is not started.

## Known limit: calls that could still reach the pool

In C5, Orca starts the wake-up session itself, under the real home folder. There `ccsession` sets `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` (`src/superclaude/skills/ccsession-tag/ccsession`), whatever the test code sets. Its main turns use `sonnet` (`claude-gw-tier1b`). These calls from it could still reach the pool:

1. Claude Code's own background calls, which use the `haiku` setting. Claude Code's documentation does not list them all, and the transcript does not record their model. In run 2 this session made no automatic title call (no `ai-title` record).
2. A subagent, or a `/model haiku` switch, that asks for `haiku`. Run 2 had none: its only tool call was one Bash command.
3. An agent that names a pool directly: `issue-estimator`, `issue-judge-t2`, `issue-worker-t2` (`claude-gw-tier2`) and `issue-worker-t3` (`claude-gw-tier2b`). The session's prompt calls none of them.

The two `sonnet` sessions of the short check above are started by hand, so they also go through `ccsession`: their background calls (item 1) could reach the pool too.

## Then: the whole suite once

### Checks first

Each line must succeed; stop at the first that does not. The branch is fast-forwarded to the merged integration branch, and neither the evidence folder nor the log may exist. If this checkout has been removed by then, both commands take the path of any other clean checkout that can be fast-forwarded to the integration branch.

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 &&
git fetch origin &&
git merge --ff-only origin/integration &&
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/integration)" ] &&
[ -z "$(git status --short -- src tests)" ] &&
mkdir -p .dev/eval-runs &&
[ ! -e .dev/eval-runs/issue-1332-paid-run-3 ] &&
[ ! -e .dev/eval-runs/issue-1332-paid-run-3.log ] &&
echo ready
```

### The one run

Started detached because it takes more than 44 minutes:

```bash
nohup bash -c 'cd /home/coder/workspaces/worktrees/IronClaude/issue-1332 || exit 1; env -u IRONCLAUDE_PAID_MAX_FAILED_CASES -u IRONCLAUDE_PAID_SPENT_USD -u IRONCLAUDE_PAID_SPENT_CALLS IRONCLAUDE_PAID_CAP_USD=60 IRONCLAUDE_PAID_CAP_CALLS=1440 IRONCLAUDE_PAID_ADMIT_USD=57 IRONCLAUDE_PAID_ADMIT_CALLS=1380 IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE="$PWD/.dev/eval-runs/issue-1332-paid-run-3" uv run pytest tests/paid --paid-run -v -p no:cacheprovider 2>&1 | tee -a .dev/eval-runs/issue-1332-paid-run-3.log; echo "exit status: ${PIPESTATUS[0]}" >> .dev/eval-runs/issue-1332-paid-run-3.log' > /dev/null 2>&1 &
```

### Limits

- Cost cap: 60 USD.
- Call cap: 1440 (the default 24 calls per USD).
- A new case is admitted only while spend plus its expected cost stays within 57 USD and the calls so far are below 1380.
- Two failed cases still stop the suite (default).

The run is finished when the log ends with pytest's summary line and a line `exit status: <n>`.

## What never ran live

- C4: the relay of the worker's question to the coordinator, and the ledger record.
- C5: after this change.
- C6: all of it.

The second run estimated 26.31 USD after C5. The cost of C6 is not measured.
