# Issue 932: live proof through the gateway (2026-12-01)

Claude Code 2.1.333, started in an Orca terminal (not headless) with the changed proxy and a Member rule for that session only.

## Setup (no token or key written)

- Changed proxy: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` of this branch, started by `ccsession` through `CC_SHIM_SCRIPT`, on port 4500 (the shim that ran for my own session was not touched).
- Member rule, for that shim and session only: `AIDEV_AI_DEFAULTS_PATH` pointed at a copy of the workspace env file in `/tmp` whose `CCSESSION_TIER_RULES` was replaced by `*=tier2:tier2,tier2b,tier3,tier4`. The shim's health report confirms it: `shim-health-live.txt` lists the tiers `tier2, tier2b, tier3, tier4` and no `tier1b`.
- Launch command (typed in the terminal): `AIDEV_AI_DEFAULTS_PATH=<copy> GW_PROXY_LOGFILE=.dev/issues/932/proxy-live.txt CC_SHIM_SCRIPT=<worktree>/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py CC_SHIM_PORT=4500 ccsession live932-proof --claude-args 'Use the Agent tool exactly once with subagent_type zz-932-tier1b-probe and the prompt probe, then repeat its reply word for word.'`
- Probe agent: a throwaway project agent file `zz-932-tier1b-probe.md` with `model: claude-gw-tier1b` (deleted afterwards).

## 1. The agent that names tier 1b was served by tier 1b

Session screen (`session-screen.txt`): the probe agent ran and answered `PROBE-OK`.

Proxy log (`proxy-live.txt`), lines 1 to 5. Line 1-2 are the person's own main-loop request on tier 2; lines 3 to 5 are the agent's request:

```
2026-12-01T06:17:14 RESPONSE backend served model=gpt-6.1-sol
2026-12-01T06:17:14 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
2026-12-01T06:17:14 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
2026-12-01T06:17:15 RESPONSE backend served model=claude-sonnet-5-5
2026-12-01T06:17:15 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
```

Line 3 is the new audit line: the agent's request for tier 1b was served although the session's rule excludes tier 1b. Line 5 shows tier 1b's first model, `claude-sonnet-5-5`, answered with status 200.

## 2. The person's own request for tier 1b in the same session is still refused

Typed in the same session: `/model claude-gw-tier1b`. Screen (`session-screen.txt`):

```
❯ /model claude-gw-tier1b
  ⎿  API error: 400 ccsession tier1b: tier1b is not available to clay (available: tier2, tier2b, tier3, tier4) · model
     not changed
```

Proxy log, line 12:

```
2026-12-01T06:17:40 TIER tier1b: cannot route (tier1b is not available to clay (available: tier2, tier2b, tier3, tier4))
```

The model did not change. The refusal is the existing HTTP 400, unchanged.

## 3. Cleanup

The probe agent file was deleted, the terminal was closed (which ended the session), and the port 4500 shim was stopped (`curl` to port 4500 then fails). `git status` shows no path of the project's Claude folder. The saved files contain no token or key (pattern scan, and the session's own token value is not present in them).

## Files

- `proxy-live.txt`: the shim's routing log for the session.
- `session-screen.txt`: the terminal screen after step 2.
- `shim-health-live.txt`: the shim's tier list (selected fields of its health report).
