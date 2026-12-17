<!-- Documentation discovery Branch C schema: sc-troubleshoot-protocol/refs/doc-discovery.md Section 3 -->
[
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/agents/deep-research.md",
    "file_line": 41,
    "quoted_text": "1. **Primary**: `mcp__litellm__Tavily-tavily_search` (else `mcp__tavily__tavily_search`) for all web search queries; `mcp__litellm__Tavily-tavily_extract` (else `mcp__tavily__tavily_extract`) for fetching specific URLs / page content.\n2. **Fallback**: `WebSearch` (search) and `WebFetch` (single-URL fetch) are used **only** when Tavily MCP is unavailable.\n3. **Library docs**: `mcp__litellm__context7-*` or `mcp__context7__*` remains primary for library/framework/SDK documentation (not subject to the Tavily-first rule — Context7 is a separate axis).",
    "applies_to": "Tavily-first web search/extraction and separate Context7-first documentation route."
  },
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/agents/deep-research.md",
    "file_line": 63,
    "quoted_text": "Treat Tavily MCP as unavailable, and fall back to WebSearch/WebFetch, when **any** of the following holds:\n\n- Neither the `mcp__litellm__Tavily-tavily_search` / `mcp__litellm__Tavily-tavily_extract` tools nor the `mcp__tavily__tavily_search` / `mcp__tavily__tavily_extract` tools are present in the available tool surface for this session (not loaded / not configured).\n- A Tavily call returns a transport-level error (timeout, connection refused, 5xx) **twice in a row** for the same query.\n- A Tavily call returns an explicit rate-limit / quota-exceeded error.\n- A Tavily call returns an authentication error (missing/invalid API key).\n\nIn every fallback event, record in the source citation table: `fallback_reason: &lt;tavily_missing | tavily_error | tavily_rate_limit | tavily_auth | map_unsupported_fallback | crawl_unsupported_fallback&gt;`. The Tavily-first rule and these fallbacks apply to all four operations (`tavily-search`, `tavily-extract`, `tavily-map`, `tavily-crawl`). Because `tavily-map` / `tavily-crawl` have no direct WebSearch/WebFetch equivalent, on fallback they degrade to iterative `WebSearch` discovery (losing site-graph / crawl breadth) — flag this fidelity loss with `map_unsupported_fallback` / `crawl_unsupported_fallback`.\n\n### Never silent fallback\n\nAlways state in the report which search backend was used per source. If fallback occurred, note it in the \"Open questions / suggested follow-up\" section so the operator knows Tavily was not exercised.",
    "applies_to": "Fallback eligibility and mandatory backend/fidelity disclosure."
  },
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/core/RESEARCH_CONFIG.md",
    "file_line": 112,
    "quoted_text": "| Tool | Conditions |\n|------|-----------|\n| tavily | Static HTML, simple articles, public access |\n| playwright | JS rendering, dynamic content, auth needed, screenshots |\n| context7 | Tech docs, API refs, framework guides |\n| native | Local files, simple explanations, code gen |",
    "applies_to": "Content-based routing guidance, not literal MUST/MUST NOT: preserve local/native route."
  },
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/core/RESEARCH_CONFIG.md",
    "file_line": 137,
    "quoted_text": "| Server | Role | Fallback |\n|--------|------|----------|\n| tavily | primary search | native websearch |\n| playwright | complex extraction | tavily extraction |\n| context7 | technical docs | tavily search |",
    "applies_to": "Fallback destinations, not additional eligibility conditions."
  },
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/agents/deep-research.md",
    "file_line": 5,
    "quoted_text": "tools:\n  - mcp__litellm__Tavily-tavily_search\n  - mcp__tavily__tavily_search\n  - mcp__litellm__Tavily-tavily_extract\n  - mcp__tavily__tavily_extract\n  - mcp__litellm__Tavily-tavily_map\n  - mcp__tavily__tavily_map\n  - mcp__litellm__Tavily-tavily_crawl\n  - mcp__tavily__tavily_crawl\n  - WebSearch\n  - WebFetch\n  - mcp__litellm__context7-resolve-library-id\n  - mcp__context7__resolve-library-id\n  - mcp__litellm__context7-query-docs\n  - mcp__context7__query-docs\n  - Read\n  - Grep\n  - Glob",
    "applies_to": "Declared tools contain no delegation, shell or mutation tools; source declarations do not prove launched runtime tools."
  },
  {
    "source_file": "/home/coder/workspaces/worktrees/IronClaude/issue-597/src/superclaude/mcp/MCP_Tavily.md",
    "file_line": 74,
    "quoted_text": "- The `/sc:troubleshoot` Tier-2 focused query passes `search_depth: advanced` as a per-call\n  argument, overriding the server baseline `basic` for that one rate-limited query (≤2 queries) —\n  only hard cases reach Tier-2, so the cost is bounded.\n- The deep-research engine raises `search_depth` / `extract_depth` to `advanced` at the deep and\n  exhaustive Depth Profiles (see RESEARCH_CONFIG.md).\n\nThese overrides are the documented exception to the `basic` baseline and MUST NOT be normalized\nback to `basic`.",
    "applies_to": "Preserve advanced-depth exceptions."
  }
]
