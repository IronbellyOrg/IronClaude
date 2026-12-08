# In-session discovery and `[1m]` check (2026-11-30, local time = proxy clock)

- ~21:24: `.claude/agents/issue915-probe-sol1m.md` written (`model: claude-gw-gpt-6.1-sol[1m]`) in the same turn as other work.
- Earlier, at ~21:12, two files written in the same turn as a call were reported "Agent type ... not found".
- At the start of the next turn (21:25) the harness announced the new types (including `issue915-probe-sol1m`) as available in the SAME running session.
- 21:25:33 start; Agent call `subagent_type=issue915-probe-sol1m`, no `model` argument; returned `ISSUE915_SOL1M_RECEIPT` (3.4 s).
- Proxy log in that window:
  - `21:25:36 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol` (the `[1m]` suffix is stripped before logging)
  - `21:25:38 RESPONSE backend served model=gpt-6.1-sol`
  - `21:25:38 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0`

Reading: the observed discovery rule is "a file written in a turn is not callable in that turn, and is listed from the next turn on", not "never loads in a running session". The `[1m]` suffix on a named id in an agent file is accepted and served as the requested model. Attribution is by time order only.

## Further observations (2026-11-30, same session)

- Environment check, 21:49: `env | grep -c -E '^CLAUDE_CODE_SUBAGENT_MODEL'` printed 0 in the parent session, so no subagent-model override was set there. The child sessions inherit that environment; they were not inspected separately.
- Type removal, 21:49 turn boundary: after the seven scratch agent files were deleted from `.claude/agents/` in the previous turn, the harness notice at the next turn said the seven `issue915-probe-*` types "are no longer available". So listing follows files at turn boundaries in both directions.
