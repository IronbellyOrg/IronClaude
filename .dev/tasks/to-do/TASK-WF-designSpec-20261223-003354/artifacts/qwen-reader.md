# What Qwen 4 Max needs to be a reader in the real command

## In plain words

Background: the study may add Qwen 4 Max to its reader and writer screens only if the command could start it.
What each answer does: No answer needed for the route proof. Putting Qwen into the reader list after a win needs the owner's word.
Risks: none open for the route proof; it passed 3 of 3 on 2026-12-24.

| What | Where | State |
|---|---|---|
| Agent file | `src/superclaude/agents/handoff-qwen4-max.md` (`model: claude-gw-qwen4-max`, tools Read and Grep, 20 steps) | written |
| Model entry | `src/superclaude/cli/review/data/handoff-roles.default.json`, `models.qwen4-max` (tiers 2, 2b, 3; class `qwen`) | written, `route_proof.passed: true` |
| Counts and lists that name every agent | `roles.py` `MODEL_SETS`, `test_handoff_agents.py`, `test_agent_frontmatter_policy.py`, `catalogue.md`, `G11-code-quality-audit.md` | updated |
| Route proof | live calls, below | passed 3 of 3, 2026-12-24 06:43:40 to 06:43:55 UTC (`/home/coder/.cache/ccsession/proxy.log` lines 52985, 53001, 53022), run by the coordinator |
| Reader list | `seats.summarizer` in the roles file | **not changed**; only after a win and the owner's word (OD-15 keeps Qwen out of the seat lists) |

No tier file, model-name list or command text needs a change.

## Route proof steps (the coordinator runs them, before the lock)

1. Start a fresh gateway session in `/home/coder/workspaces/worktrees/IronClaude/issue-1402` (the agent file is already in the project agents folder). Its own model must not be `qwen4-max`.
2. Paste:

```text
Call the agent handoff-qwen4-max with the Agent tool 3 times, one call at a time, each time with exactly this prompt:
"Reply with exactly: OK. Do not use any tool."
Then say how many of the 3 calls replied. Change no file.
```

3. Count in that session's gateway proxy log (`LOG` is the log file the session's proxy writes):

```bash
grep -c -E "RESPONSE backend served model=(claude-gw-)?qwen4-max[[:space:]]*$" "$LOG"
```

It passes with 3 of 3. Send the worker the count, the date and the log path. The worker then writes `route_proof` in the roles file, and the change goes in before the lock.
