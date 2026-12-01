# Issue 932: can the proxy tell an agent request from the person's own request?

Date: 2026-12-01. Claude Code 2.1.333, run through the ccsession launcher in an Orca terminal (not headless).

## Method

1. Copied `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` to a temp directory and added a capture function that appends, for every `POST /v1/messages`, the request headers (Authorization, x-api-key and cookies replaced by `<redacted len=N>`) and the body's top-level fields (model, stream, thinking, metadata key names only, the first 160 characters of each system block, tool names, message count). No token or key is written.
2. Started a fresh session in an Orca terminal with `CC_SHIM_SCRIPT` pointing at the logging copy, `CC_SHIM_PORT=4400`, `ccsession cap932-run1 --tier tier2 --claude-args '<prompt>'`. The prompt asked for one plain reply (a main-loop turn) and then an `Agent` call with `subagent_type: Explore`.
3. Saved the capture as `capture-run1.txt` and the shim's own routing log as `proxy-run1.txt` (both here).

## What the capture shows (8 requests: 5 main loop, 3 agent)

| Field | Main-loop request (lines 1, 36, 107, 214, 249 of capture-run1.txt) | Agent request (lines 71, 142, 178) |
|---|---|---|
| header `x-claude-code-agent-id` | absent | present, same value on all three (`ae8e3d7608af80ea3`) |
| `system[0]` | `x-anthropic-billing-header: cc_version=2.1.333.fb0; cc_entrypoint=cli;` | `... cc_version=2.1.333.a04; cc_entrypoint=cli; cc_is_subagent=true;` |
| `system[1]` | `You are Claude Code, Anthropic's official CLI for Claude.` | `You are a Claude agent, built on Anthropic's Claude Agent SDK.` |
| `tools` | 56 (includes `Agent`) | 33 (the agent's own list) |
| `X-Claude-Code-Session-Id`, `metadata.user_id` keys, `User-Agent` | same | same |

Result: yes. Two independent fields mark an agent request: the header `x-claude-code-agent-id` and `cc_is_subagent=true` inside the system block. The header is the cheaper one for the proxy (no body parsing) and is the one the design uses.

## The three open questions of the issue

1. **Can the proxy tell them apart?** Yes, by the header above. Caveat: a header is not authentication. A person who sends their own request with that header would be treated as an agent. That adds no exposure beyond what an agent file already gives: an agent file is plain text anyone can write, and serving the tier an agent file names already lets anyone reach that tier through an agent (owner decision of 28 Nov 2026).
2. **Which repository changes?** This one. The limit is enforced in this repository's proxy (`curation`, `named_fallback`, `Handler._forward_tier`, `Handler._post` in `local-gateway-alias-proxy.py`); Coder only supplies the `CCSESSION_TIER_RULES` string, and nothing in the evidence needs it to change.
3. **What do Members see in the picker?** Unchanged. `/v1/models`, the start tier and the person's own `/model` choice keep the role limit.

## Limits of this evidence

- One session, one agent type (`Explore`). The header is set by Claude Code, not by the agent type, so other types are expected to match, but only `Explore` was observed.
- A newer Claude Code could rename the header. The design fails closed: without the header a request is treated as the person's own, which is today's behaviour. The unit test pins the header name, and the live proof in `.dev/issues/932/` re-checks it on the version that is installed when the change ships.
