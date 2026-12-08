# Issue 916, second part: live proof through the gateway (2026-12-01)

Question: after the 12 `sonnet` agents say `model: claude-gw-tier1b`, does a person whose Coder role may not use tier 1b still get those agents served by tier 1b, when the agents are called with `Agent(subagent_type=...)` and no `model` argument?

## Setup (no token or key written)

- Fresh Claude Code session (v2.1.333) in an Orca terminal of this worktree, started with `ccsession` under the Member rule for that session only. The rule, set by pointing `AIDEV_AI_DEFAULTS_PATH` at a copy of the workspace env file in `/tmp` whose `CCSESSION_TIER_RULES` line was replaced by `*=tier2:tier2,tier2b,tier3,tier4` (the one line that differs; the copy was deleted afterwards). The session started on tier 2 (its banner read "Tier 2: GPT 6.1 Sol, ..."; the banner is not in the saved screen file, but the person's own turns in `proxy-live.txt` are all `TIER tier2` lines), and the shim's tier list has `tier2, tier2b, tier3, tier4` and no `tier1b` (`shim-health-live.txt`).
- Proxy: the changed proxy of this branch (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, includes pull request 983) started by `ccsession` through `CC_SHIM_SCRIPT` on its own port 4501, with its own log `proxy-live.txt` (`GW_PROXY_LOGFILE`). That proxy served this one session only, so every line of the log belongs to it. The shim of my own session was not touched.
- Agents: the real agent files, as copied to the worktree's `.claude/agents/` by `make sync-dev`. `eval-run-reporter`, `eval-docs-loader` and `audit-scanner` all say `model: claude-gw-tier1b`.
- Launch command (typed in the terminal, after `cd` to the worktree): `AIDEV_AI_DEFAULTS_PATH=<copy> GW_PROXY_LOGFILE=.dev/issues/916/live-proof-tiers/proxy-live.txt CC_SHIM_SCRIPT=<worktree>/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py CC_SHIM_PORT=4501 ccsession live916-tiers-proof --claude-args '<prompt>'`. The prompt told the session to print `date -u` with Bash, call `eval-run-reporter`, `eval-docs-loader` and `audit-scanner` one after the other with no `model` argument (each with a prompt asking for the reply ONE, TWO, THREE), then print `date -u` again. Launch time 2026-12-01T09:20:06Z (`launch-time.txt`).

## 1. The moved agents were served by tier 1b although the role excludes it

Session output: start 2026-12-01T09:20:19Z, end 09:20:31Z. The replies were `ONE`, `TWO`, `THREE`; all three agent calls were found and ran (`session-screen.txt`).

Proxy log `proxy-live.txt` (24 lines). The person's own turns are the `TIER tier2: T2Model01 -> gpt-6.1-sol` lines. Each agent request shows the audit line, then tier 1b's first model answering with status 200:

```
line  5  09:20:22 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
line  6  09:20:23 RESPONSE backend served model=claude-sonnet-5-5
line  7  09:20:23 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
line 10  09:20:25 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
line 11  09:20:27 RESPONSE backend served model=claude-sonnet-5-5
line 12  09:20:27 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
line 15  09:20:27 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
line 16  09:20:28 RESPONSE backend served model=claude-sonnet-5-5
line 17  09:20:28 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
```

Three agent calls, three `agent request ... role limit not applied` lines, three tier 1b answers with status 200, all inside the session's own start and end times.

## 2. The person's own request for tier 1b in the same session is still refused

Typed in the same session: `/model claude-gw-tier1b`. Screen (`session-screen.txt`):

```
❯ /model claude-gw-tier1b
  ⎿  API error: 400 ccsession tier1b: tier1b is not available to clay (available: tier2, tier2b, tier3, tier4) · model
     not changed
```

Proxy log line 24: `2026-12-01T09:20:45 TIER tier1b: cannot route (tier1b is not available to clay (available: tier2, tier2b, tier3, tier4))`. The refusal is the existing HTTP 400, unchanged.

## Limits

- The proxy log has no request id, so a log line cannot be tied to one named agent with certainty. What the log proves is the count and order: three agent requests, each marked by the header only agents carry, each served by tier 1b. The saved `session-screen.txt` holds only the replies `ONE`, `TWO`, `THREE` and the `/model` refusal, not the agent names, so the log does not independently bind the three requests to the three named agents. The names come from the prompt sent to the session and from the session's own tool lines read on the live screen during the run (for example `audit-scanner(Return the third reply)`), which were not saved.
- Only three of the 12 moved agents were called (the canary pair and one audit agent). The plugin copies were not run. Calls through a role-limited person were shown for the Member rule only.
- Tier 1b's first model here is `claude-sonnet-5-5`, the same model the `sonnet` alias resolves to for an owner with tier 1b, so this proof shows the agents are still served; it does not show a difference of model.

## Cleanup

The terminal was closed (which ended the session), the port 4501 shim was stopped (the health path then no longer answers) and the `/tmp` copy of the defaults file was deleted. A pattern scan of the saved files for keys, tokens and gateway addresses found nothing.

## Files

- `proxy-live.txt`: the proof proxy's routing log for the session (24 lines, unedited).
- `session-screen.txt`: the terminal screen after the `/model` step.
- `shim-health-live.txt`: the proxy's tier list (selected fields of its health report).
- `launch-time.txt`: launch time.
