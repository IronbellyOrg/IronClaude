# Task 31: live route check, steps for the coordinator

The worker makes no model call. These steps are for the coordinator (gate: OD-8 in `owner-od8.md`). Not run or tested by the worker.

## 1. Start

A fresh gateway session in `/home/coder/workspaces/worktrees/IronClaude/issue-1402`, started after `make sync-dev` (already run; the eight `handoff-*` agents are in the project agents folder). Its own model should not be one of the seven ids below, so their log lines are not mixed with the session's.

## 2. Paste into the session

```text
Call each agent below with the Agent tool 3 times, one call at a time, each time with exactly this prompt:
"Reply with exactly: OK. Do not use any tool."
Agents: handoff-claude-haiku-5-5, handoff-muse-ember-1-1, handoff-muse-wonder-1-0,
handoff-muse-spark-1-3, handoff-gpt-6-luna, handoff-gpt-6-1-sol, handoff-grok-4-7.
Then list, per agent, how many of its 3 calls replied. Change no file.
```

## 3. Count in that session's gateway proxy log

Set `LOG` to the log file the session's proxy writes, then:

```bash
for id in claude-haiku-5-5 muse-ember-1.1 muse-wonder-1.0 muse-spark-1.3 gpt-6-luna gpt-6.1-sol grok-4.7; do
  printf '%s %s\n' "$id" "$(grep -c -E "RESPONSE backend served model=(claude-gw-)?${id//./\\.}[[:space:]]*$" "$LOG")"
done
```

A model passes with 3 of 3. Claude Code's own small background calls can use the haiku id: if its count is above 3, count only the lines logged during its three probe calls.

## 4. Send the worker

The seven counts, the date, and the log path (not the log). The worker then writes the roles file, `t31-route-proof.md` and the test change.
