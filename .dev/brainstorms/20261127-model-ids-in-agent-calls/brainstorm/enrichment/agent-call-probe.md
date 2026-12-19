# Probe: can an Agent call carry a ccsession model id?

Date 2026-11-27, run by the brainstorm orchestrator in the Coordinator worktree (Claude Code session on `claude-gw-tier1b[1m]`).

## Test
One Agent-tool call with `model: "claude-gw-glm-5.3"` (a named ccsession id), a one-line prompt and no tools.

## Result (observed)
The call was refused before any subagent started, by the tool's own input check:

```
InputValidationError: invalid_value, values ["sonnet","opus","haiku","fable"], path ["model"],
message: Invalid option: expected one of "sonnet"|"opus"|"haiku"|"fable"
```

## What it proves, and what it does not
- PROVEN for this Claude Code build: the Agent call `model` parameter is a closed list of four aliases. A named id (`claude-gw-glm-5.3`) cannot ride on the call. The same schema shows in this session's tool list (`model` enum of the four aliases). This matches the sub-agents documentation quote in `codebase-context.md` section 6.
- Not tested, so UNVERIFIED: a tier id (`claude-gw-tier2`) would be refused by the same check (same enum), and a newer Claude Code build could widen the list. The result belongs to the installed version; a re-test is the one-line call above.
- Not tested: `CLAUDE_CODE_SUBAGENT_MODEL` (needs a fresh session started with the variable set), frontmatter with a gateway id (three issue-worker agents already use one and run, per `docs/reference/model-aliases.md`), and `claude -p --model <id>` (used by `src/superclaude/cli/pipeline/process.py`).

## Minimal re-test for the other routes (one fresh session each)
1. `CLAUDE_CODE_SUBAGENT_MODEL=claude-gw-glm-5.3 claude -p "spawn one subagent with no model and ask it to say OK"`, then read the proxy log line `RESPONSE backend served model=` (default file `~/.cache/ccsession/proxy.log`) and compare.
2. A throwaway agent file in a temp project folder (not under `src/`) with `model: claude-gw-glm-5.3`, spawned by name, then the same log check.
3. `claude -p --model claude-gw-glm-5.3 "say OK"`, same log check.
