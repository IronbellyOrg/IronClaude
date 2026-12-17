# /sc:analyze — research routing in core

## Discover

- Target: `src/superclaude/core/`, with research agents, research/explain commands, MCP guidance and existing agent tests inspected as dependencies. Standard analysis: no `--depth` supplied.
- Revision: `origin/master` and checkout HEAD both `0dd726d181a15e4cb2c0cf9e4b9fb0ed0f91cfe6` when checked.
- Method: read-only Glob/Grep/Read and git history inspection, following the installed `/sc:analyze` command. Codegraph MCP and Auggie tools are not exposed to this worker. The guarded CLI readiness check reported version 1.6.2 and an up-to-date index; access is CLI only, so the command requires source-text inspection rather than graph lookups. Markdown is not indexed by this installed codegraph guide.
- Codegraph: index_state=fresh, checked_at=2026-11-23T22:15:17Z; degraded: graph:unlisted
- Worktree root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`; access=cli.

## Scan

| Surface | Current evidence | Interpretation |
|---|---|---|
| `src/superclaude/core/CLAUDE.md:18-26` | Context7 is for library/framework documentation; Tavily is for current web information. Only the Flag column is advisory. | Preserve this distinction; do not assume `--c7`/`--tavily` are accepted by every command. |
| `src/superclaude/core/CLAUDE.md:32-43` | Ten core rules, including Auggie-before-significant-edits, but no rule preserving research MCP access across delegation. | The main entry point lacks the specific research-delegation check requested. This is an instruction gap, not proof of runtime default behavior. |
| `src/superclaude/core/RULES.md:188-199` | MCP > Native > Basic; Context7 for documentation; agent delegation for complex work. | Generic preference and delegation guidance coexist without an explicit tool-capability check here. The old line range shifted, not the preference. |
| `src/superclaude/agents/deep-research.md:5-22,27-43,61-74` | Proxy/direct Tavily and Context7 tools; MCP-first research; unavailable-server fallback and disclosure. | A capable repository-owned destination already exists. Equipping a new agent is unnecessary. |
| `src/superclaude/agents/deep-research-agent.md:5-28,126-174` | Research tools, fallback provenance and technical-doc routing to Context7. | Another capable destination; no need to broaden an external agent's permissions. |
| `src/superclaude/commands/research.md:6-7,96-100` | Selects deep-research-agent and Tavily as primary research engine. | Explicit command routing already points at a capable agent. The incident concerns ordinary conversation routing. |
| `src/superclaude/commands/explain.md:6,38-46,54` | Context7 integration and delegation. | Integration already exists; delegation should not silently discard its tools. |
| `src/superclaude/mcp/MCP_Context7.md:13-19` | Context7 over WebSearch for curated/version-specific documentation. | Existing preference remains relevant. |
| `src/superclaude/mcp/MCP_Tavily.md:19-25,328-334` | Structured/current-information searching and native WebSearch fallback. | Preserve valid fallback; this is not a native-tool or local-code-search ban. |
| `src/superclaude/core/RESEARCH_CONFIG.md:66-75,110-117,135-141` | Quick enables search only; standard adds extraction; docs route to Context7; server fallback chains exist. | Confirm-before-more-search is not uniformly imposed by depth profiles. Do not expand a small routing fix into a research-engine rewrite without demonstrated need. |
| `tests/agents/test_tavily_tool_parity.py:1-17,48-84,103-118` | Static declared/referenced Tavily-tool checks and proxy/direct ordering. | Useful test pattern, not evidence of a live orchestrator's first tool choice. |

No repository-owned `claude-code-guide` definition/reference was found by scoped source/test/dev-agent search. The historical allowlist is not independently recoverable from this checkout. Its current host-provided definition and interrupted transcript are Not known yet.

## Evaluate

1. **Medium — research preference is not explicitly carried across ordinary delegation.** Core instructions name preferred tools and dedicated agents support them, but the core rules do not require checking the delegate's actual tools or performing the lookup in the orchestrator. This is consistent with the incident, not a reproduced causal diagnosis.
2. **Low — historical environment and shifted RULES citation.** Package metadata is now 6.1.0 rather than the recorded 5.0.0 session; RULES best-tool wording is at lines 192-199. Keep the old version/branch/OS as incident context. Tavily native-fallback and explain-integration citations still identify the same content; no post-creation change was found in those files.
3. **Low — static checks do not establish routing behavior.** Tool-list parity does not test ordinary question routing, delegate suitability, unavailable-MCP behavior or candidate-page confirmation. Live evidence is necessary before declaring the bug fixed.

### Quality, security, performance and architecture

- Quality: the local instruction-boundary gap is supported; repeated failure frequency is Not known yet.
- Security: no new vulnerability was established by this text inspection. Do not widen permissions or change MCP configuration merely to bypass an unsuitable delegate.
- Performance: latency, tool cost, freshness and answer accuracy were not measured.
- Architecture: reuse capable agents or direct orchestrator lookup. No installer, gateway, registry, new-agent or research-engine change is established as necessary.

## Recommend

Use the smallest complete change: a research-routing rule at the core entry point, a focused static guard and live/manual checks. For documentation choose Context7; for current online information choose Tavily. Inspect a proposed delegate's tools and either select a capable agent or perform the MCP lookup in the orchestrator. Preserve legitimate missing/error/rate-limited/out-of-scope fallback and explain its reason. When a Tavily result suggests an answer, confirm that page before more broad searches.

Validate documentation, current information, an unsuitable research delegate, and missing/failing/out-of-scope MCP scenarios. Observe actual tool calls rather than promises. Do not require Tavily for purely local inspection or eliminate native tools entirely.

Estimated implementation and verification: 3 hours in one research-routing instruction area (simple). Explicit acceptance criteria support a focused design without a separate brainstorming stage.

## Report

- Reviewed the routing instructions, references and existing parity test listed above, package metadata and scoped history. No source changed; no tests or live research sessions ran.
- Screened all 95 scout PR candidate rows and listed paths; searched default-branch changed-file rows for paths omitted from long PR lists. Twelve candidates predate the exact creation timestamp; 83 follow it. The 200-PR cap was not reached.
- Post-creation core changes concern retired commands/workflow routes and coordinator wording, not research-delegation enforcement. Research-agent tool surfaces predate this issue (last shared change `ed6074c47`, PR #458, proxy/direct tool-name support), so they are not a post-issue fix.
- Accuracy verdict: out_of_date for current environment/source citation only. The substantive routing complaint remains open and unreproduced; wider failure frequency and the historical external allowlist are Not known yet.
