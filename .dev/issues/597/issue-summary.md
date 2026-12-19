# Summary: #597 [BUG] Research routing bypasses available Context7 and Tavily MCP tools

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/597
- Type: bug
- Complexity: simple (rubric: `refs/claim.md`; up to 4 hours in one area: research-routing instructions and their verification)
- Effort estimate: 3 hours
- spec-route: design — Simple issue with explicit acceptance criteria: Context7-first documentation lookup, Tavily-first current-information lookup, capable delegation or direct orchestrator lookup, and valid native-tool fallback.

## What the issue asks for

Make ordinary research questions use the available research MCP tools (the connected documentation and web-search services), rather than bypassing them through an unsuitable delegated agent. Use Context7 for library/framework documentation and Tavily for current online information, confirming a likely answer's page before searching more; keep native web tools and local code search as valid fallbacks when appropriate. Before delegating research, check that the agent has the needed tools, or do the MCP lookup in the orchestrator itself. The issue records one interrupted historical lookup, not a measured default failure rate; the old guide-agent tool list and broader root cause are Not known yet.

The accuracy check is `out_of_date` for the recorded environment/current source citation, not because the substantive bug is resolved. Existing MCP-capable research agents predate the issue; a narrow core routing rule and focused verification are the smallest supported change, rather than a new agent or an installer/server change.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/CLAUDE.md` | Main framework instruction entry point. Names Context7/Tavily roles and advisory flag hints, but its ten core rules lack an explicit research-delegate capability check. Primary candidate for the bounded instruction fix. |
| `src/superclaude/core/RULES.md` | Already requires MCP > Native > Basic and Context7 for docs; preserve this existing preference rather than treating it as absent. The issue's old line citation shifted. |
| `src/superclaude/agents/deep-research.md` | Existing research destination with proxy/direct Tavily and Context7 tools, MCP-first guidance and disclosed fallback. |
| `src/superclaude/agents/deep-research-agent.md` | Another existing capable destination; selected by the research command. Neither agent needs a new MCP allowlist merely to satisfy this issue. |
| `src/superclaude/commands/research.md` | Explicit research command already points to deep-research-agent and Tavily. The incident concerns conversational delegation, not absence of this command. |
| `src/superclaude/commands/explain.md` | Already declares Context7 integration and supports delegation; useful documentation-routing regression surface. |
| `src/superclaude/mcp/MCP_Context7.md` and `src/superclaude/mcp/MCP_Tavily.md` | Existing documentation/web selection guidance and native fallback. Do not turn the preference into a blanket native-tool ban. |
| `src/superclaude/core/RESEARCH_CONFIG.md` | Defines research depth profiles, extraction routing and fallback. Quick research currently enables search only; avoid accidentally redesigning these profiles for a small routing fix. |
| `tests/agents/test_tavily_tool_parity.py` | Existing static tool-declaration/parity test pattern. Does not demonstrate a live orchestrator's first-tool or delegate choice. A focused instruction guard plus observed manual scenarios is appropriate. |
| Host-provided `claude-code-guide` agent | No repository-owned definition/reference found by scoped search. Current host tool list is Not known yet; route around an unsuitable delegate rather than assume its definition is editable here. |
| `pyproject.toml` | Current package version is 6.1.0; the issue's 5.0.0 environment is historical incident context, not today's checkout. |
| Installed and development copies | Edit canonical distributable source, not installed/global or generated `.claude/` copies. Existing synchronization/install workflows can distribute an approved instruction change. |

Effort breakdown: 0.5 hour to pin the narrow routing wording and fallback conditions, 0.5 hour for the instruction change, 0.5 hour for a focused static guard, and 1.5 hours for documentation/web/delegation/fallback manual checks and recording evidence. This estimates implementation and verification; no tests or live MCP sessions were run during this accuracy pass. It does not assume changes to multiple runtime subsystems, permissions or server configuration. If verification establishes a separate host/runtime defect, rescope and re-estimate before implementation.

## Analysis

- [Research-routing analysis](analysis/analyze-core.md) — standard `/sc:analyze` source-text pass, no `--depth`; includes current evidence, relevant history, prioritized instruction-boundary findings and verification guidance. Codegraph MCP/Auggie tools were unavailable to this worker; the guarded CLI index check was fresh, but analysis used Glob/Grep/Read as required for CLI-only access.
- [Accuracy check](accuracy-check.md) — claim-by-claim evidence and merged-PR relevance. All 95 scout candidate rows were screened; 83 follow the exact issue-creation timestamp, while 12 are earlier that same day. No post-creation research-agent or research/explain/MCP-reference fix was found in the checked default-branch history.
