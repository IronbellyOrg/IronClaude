# Issue 916: live proof through the gateway (2026-12-01)

Question: after the 32 agent files carry `model: inherit`, are changed agents still found and served through the gateway when called with `Agent(subagent_type=...)` and no `model` argument?

How: after the files were changed and `make sync-dev` had copied them into the worktree's `.claude/agents/`, two fresh Claude Code sessions were started in this worktree with `orca agent launch --agent claude --surface terminal` (permission mode: bypass). Each session was told to call two changed agents with no `model` argument, and to print three `date -u` stamps (T0 before the first call, T1 between the calls, T2 after the second) and the replies. The proxy log is `~/.cache/ccsession/proxy.log`. Raw files are in this folder.

## Run 1: parent model `claude-gw-tier1b` (the workspace default)

- Agents called: `self-review`, then `socratic-mentor` (both changed to `model: inherit` in Task 2 and Task 3).
- T0 2026-12-01T05:31:07Z, T1 05:31:15Z, T2 05:31:20Z. The session printed replies `LIVE-PROOF-916-A` and `LIVE-PROOF-916-B`. Neither call was refused and both types were found (`session-screen.txt`).
- Proxy lines in the window 05:31:05 to 05:31:22 (`proxy-window.log`, 37 lines): every request is a `TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200` line with `RESPONSE backend served model=claude-sonnet-5-5` (one `tier1a` line served by `claude-opus-5-5` at 05:31:14 came from another session).
- Limit: the parent model and the default model are the same here, and the log is shared by every session in this workspace, so run 1 shows the calls were accepted and served with status 200 on the inherited tier; it does not tell which line belongs to which call.

## Run 2: parent model `claude-gw-tier2` (so the served model is distinctive)

- Agents called: `learning-guide`, then `repo-index` (both changed to `model: inherit`).
- T0 2026-12-01T05:32:36Z, T1 05:32:41Z, T2 05:32:46Z. Replies `LIVE-PROOF-916-C` and `LIVE-PROOF-916-D`; both types found, neither call refused (`run2/session-screen.txt`).
- Proxy lines in the window 05:32:30 to 05:33:00 (`run2/proxy-window.log`, 56 lines): the lines `TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200` with `RESPONSE backend served model=gpt-6.1-sol` occur at 05:32:36, :39, :41, :44, :46, :47 and :49. The other lines in the window are `claude-sonnet-5-5` and `claude-opus-5-5` from other sessions of this workspace (this session's own parent turns also use `gpt-6.1-sol`).
- What this shows: every `gpt-6.1-sol` line in the window falls inside this session's own timestamps (05:32:36 to 05:32:49), and the lines between T0 and T2 include the stretches in which the two agent calls ran (the session reported the `learning-guide` call finished in 9 s and the `repo-index` call in 3 s). Other sessions' lines in the same seconds are `claude-sonnet-5-5` and `claude-opus-5-5`, so the `gpt-6.1-sol` lines are consistent with the child calls being served by the parent's model. This was not proven per call. The `sonnet` alias would have been `claude-gw-tier1b` and served by `claude-sonnet-5-5`; `inherit` kept the parent's model.
- Limit: the proxy log has no request id, so a line cannot be tied to one call with certainty. The match is by time order inside one session's windows, as in the earlier probes recorded in `docs/reference/model-aliases.md` ("Attribution limit").

## Not shown

- Calls to the other changed agents, the `rf-*` agents, and calls in a session started by a Coder Member (tier access) were not made. The 12 `sonnet` agents were not changed.
