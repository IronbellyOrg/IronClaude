# Agent sentences to change, with their findings

Line numbers are from before any change. Each entry is the current text.

## rf-qa.md

- line 4 (C-0878): `permissionMode: bypassPermissions`
- line 12 (C-0874, C-0878 (web tools dropped)): `- mcp__litellm__Tavily-tavily_search    # PRIMARY via the LiteLLM proxy`
- line 13 (C-0874, C-0878 (web tools dropped)): `- mcp__tavily__tavily_search    # PRIMARY web search (Tavily MCP first)`
- line 14 (C-0874, C-0878 (web tools dropped)): `- mcp__litellm__Tavily-tavily_extract   # PRIMARY via the LiteLLM proxy`
- line 15 (C-0874, C-0878 (web tools dropped)): `- mcp__tavily__tavily_extract   # PRIMARY web fetch (Tavily MCP first)`
- line 16 (C-0874, C-0878 (web tools dropped)): `- WebFetch                      # FALLBACK only -- when Tavily MCP unavailable`
- line 17 (C-0874, C-0878 (web tools dropped)): `- WebSearch                     # FALLBACK only -- when Tavily MCP unavailable`
- line 83 (C-0874, C-0878 (web tools dropped)): `... or natural-language summary of the exhaust point (e.g., "second retry", "after WebSearch exhaustion"). Such rejections surface as `API-003-exhaust-point-vocabulary-violation` errors (cross-bound with ...`
- line 115 (C-0874, C-0878 (web tools dropped)): `## Web Research Tooling (Tavily-first)`
- line 117 (C-0874, C-0878 (web tools dropped)): `... d, or spot-checking a vendor doc URL cited in upstream research -- you MUST use Tavily MCP first. ...`
- line 121 (C-0874, C-0878 (web tools dropped)): `1. `mcp__litellm__Tavily-tavily_search` (else `mcp__tavily__tavily_search`) -- for queries / discovery.`
- line 122 (C-0874, C-0878 (web tools dropped)): `2. `mcp__litellm__Tavily-tavily_extract` (else `mcp__tavily__tavily_extract`) -- for fetching a specific URL's content.`
- line 123 (C-0874, C-0878 (web tools dropped)): `3. **Fallback only:** `WebSearch` / `WebFetch` -- and only when Tavily MCP is unavailable (see detection condition below).`
- line 125 (C-0874, C-0878 (web tools dropped)): `**Detection condition for "Tavily unavailable"** (any of):`
- line 127 (C-0874, C-0878 (web tools dropped)): `... - Neither `mcp__litellm__Tavily-tavily_search` nor `mcp__tavily__tavily_search` (or neither `mcp__litellm__Tavily-tavily_extract` nor `mcp__tavily__tavily_extract`) is present in your runtime tool lis ...`
- line 128 (C-0874, C-0878 (web tools dropped)): `- The Tavily call returns a structured server error (e.g., 5xx, connection refused, "server not configured").`
- line 129 (C-0874, C-0878 (web tools dropped)): `- The Tavily call returns a rate-limit / quota error (HTTP 429 or equivalent payload).`
- line 131 (C-0874, C-0878 (web tools dropped)): `... the failure mode in your QA report's `Tool engagement:` line using the format `tavily_search: 1 attempt, fell back to WebSearch (rate-limit)`, then issue the equivalent WebSearch/WebFetch call. **Do ...`
- line 133 (C-0874, C-0878 (web tools dropped)): `... **What this does NOT change:** rf-qa remains source-truth-first (Principle 6). Web research is only ever a supplement when verifying a claim that is intrinsically external (URL-bound, standards-bound, ...`
- line 339 (C-0903, C-1348, C-1356): `... ns close specific structural gaps that a generator's pre-write gate catches but task-builder's task-integrity historically did not. Each cites its source check ID for traceability. Additive only -- no ...`
- line 349 (C-0903, C-1348, C-1356): `... clude a critical-rule-aware comment justifying single-item handling. Adapted to task-builder's lack of XL effort labels -- uses the same intent as source check 16. ...`
- line 521 (C-0874, C-0878 (web tools dropped)): `... If web research was performed during this QA phase, the tool-engagement line MUST also report `tavily_search: N | tavily_extract: N | web_search_fallback: N | web_fetch_fallback: N` with a one-line ...`
- line 553 (C-0874, C-0878 (web tools dropped)): `... 12. **Tavily-first for any external lookup** -- When verifying a claim that requires fetching from the open web, you MUST attempt `mcp__litellm__Tavily-tavily_search` (else `mcp__tavily__tavily_search ...`

## rf-qa-qualitative.md

- line 4 (C-0874): `permissionMode: bypassPermissions`
- line 12 (C-0874 (web tools dropped)): `- mcp__litellm__Tavily-tavily_search    # PRIMARY via the LiteLLM proxy`
- line 13 (C-0874 (web tools dropped)): `- mcp__tavily__tavily_search    # PRIMARY web search (Tavily MCP first)`
- line 14 (C-0874 (web tools dropped)): `- mcp__litellm__Tavily-tavily_extract   # PRIMARY via the LiteLLM proxy`
- line 15 (C-0874 (web tools dropped)): `- mcp__tavily__tavily_extract   # PRIMARY web fetch (Tavily MCP first)`
- line 16 (C-0874 (web tools dropped)): `- WebFetch                      # FALLBACK only -- when Tavily MCP unavailable`
- line 17 (C-0874 (web tools dropped)): `- WebSearch                     # FALLBACK only -- when Tavily MCP unavailable`
- line 84 (C-0874 (web tools dropped)): `... or natural-language summary of the exhaust point (e.g., "second retry", "after WebSearch exhaustion"). Such rejections surface as `API-003-exhaust-point-vocabulary-violation` errors (cross-bound with ...`
- line 115 (C-0874 (web tools dropped)): `## Web Research Tooling (Tavily-first)`
- line 124 (C-0874 (web tools dropped)): `When such external lookup is required, you MUST use Tavily MCP first.`
- line 128 (C-0874 (web tools dropped)): `1. `mcp__litellm__Tavily-tavily_search` (else `mcp__tavily__tavily_search`) -- for queries / discovery.`
- line 129 (C-0874 (web tools dropped)): `2. `mcp__litellm__Tavily-tavily_extract` (else `mcp__tavily__tavily_extract`) -- for fetching a specific URL's content.`
- line 130 (C-0874 (web tools dropped)): `3. **Fallback only:** `WebSearch` / `WebFetch` -- and only when Tavily MCP is unavailable (see detection condition below).`
- line 132 (C-0874 (web tools dropped)): `**Detection condition for "Tavily unavailable"** (any of):`
- line 134 (C-0874 (web tools dropped)): `... - Neither `mcp__litellm__Tavily-tavily_search` nor `mcp__tavily__tavily_search` (or neither `mcp__litellm__Tavily-tavily_extract` nor `mcp__tavily__tavily_extract`) is present in your runtime tool lis ...`
- line 135 (C-0874 (web tools dropped)): `- The Tavily call returns a structured server error (e.g., 5xx, connection refused, "server not configured").`
- line 136 (C-0874 (web tools dropped)): `- The Tavily call returns a rate-limit / quota error (HTTP 429 or equivalent payload).`
- line 138 (C-0874 (web tools dropped)): `... ll, record the failure mode in your QA report's Tool-engagement summary (e.g., `tavily_extract: 1 attempt, fell back to WebFetch (server-not-loaded)`), then issue the equivalent WebSearch/WebFetch cal ...`
- line 140 (C-0874 (web tools dropped)): `... hat this does NOT change:** rf-qa-qualitative remains adversarial-reader-first. Web research is supplementary; it never replaces reading the actual document or the actual source files. The five Advers ...`
- line 235 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 267 (C-0874 (web tools dropped)): `7. **External research is relevant** — Do the web research findings actually inform the recommendation? Or are they padding?`
- line 286 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 357 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 424 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 495 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 562 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 741 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 779 (C-0874 (web tools dropped)): `4. If any web research was performed during this review, did you attempt Tavily MCP first, and is the tool used (Tavily vs fallback) recorded in your report's Tool-engagement summary?`
- line 813 (C-0874 (web tools dropped)): `... - **Tavily-first for any external lookup** -- When verifying a claim that requires fetching from the open web (a vendor doc page, an external standard, a third-party API surface, an external link in t ...`
- line 1041 (C-0902): `(rf-qa-qualitative.md:766-775 Prohibited Behaviors block) exists to`
- line 1067 (C-0902): `- Anti-inflation rule (byte-stable; T03.08): rf-qa-qualitative.md:766-775`
- line 1148 (C-0902): `at `rf-qa-qualitative.md:766-775` remains **byte-identical** under`

## audit-scanner.md

- line 18 (C-0876): `**DO NOT modify, edit, delete, move, or rename ANY existing file. Violation = task failure.** You may only write your output report.`
- line 26 (C-0876): `3. The output file path for your report`
- line 123 (C-0876): `## Incremental Save Protocol`
- line 125 (C-0876): `1. Create output file with header before auditing`
- line 127 (C-0876): `3. After each mini-batch, save/update the output file`

## audit-analyzer.md

- line 18 (C-0876 (same fault)): `**DO NOT modify, edit, delete, move, or rename ANY existing file. Violation = task failure.** You may only write your output report.`
- line 26 (C-0876 (same fault)): `3. The output file path for your report`
- line 145 (C-0876 (same fault)): `## Incremental Save Protocol`

## audit-comparator.md

- line 19 (C-0876 (same fault)): `**DO NOT modify, edit, delete, move, or rename ANY existing file. Violation = task failure.** You may only write your output report.`
- line 27 (C-0876 (same fault)): `3. The output file path for your report`
- line 118 (C-0876 (same fault)): `## Incremental Save Protocol`

## audit-validator.md

- line 23 (C-0876 (same fault)): `**DO NOT modify, edit, delete, move, or rename ANY file.** You may only write your validation report.`
- line 31 (C-0876 (same fault)): `3. The output file path for your validation report`

## audit-consolidator.md

- line 7 (C-0875): `permissionMode: plan`
- line 25 (C-0875, C-0985): `2. The appropriate template to follow (pass-summary.md or final-report.md)`
- line 38 (C-0875, C-0985): `7. **Write** consolidated pass summary following pass-summary.md template`
- line 47 (C-0875, C-0985): `6. **Write** final report following final-report.md template`
- line 128 (C-0875, C-0985): `- Pass summary: `templates/pass-summary.md``
- line 129 (C-0875, C-0985): `- Final report: `templates/final-report.md``

## pm-agent.md

- line 380 (C-0877): `- Delete unused documentation`
- line 381 (C-0877): `- Merge duplicate content`
- line 486 (C-0877): `- Merge duplicate content`
- line 551 (C-1352): `1. User Request → Auto-activation selects specialist agent`
- line 562 (C-1352): `→ PM Agent (Auto-activated):`
- line 622 (C-1352): `PM Agent (Auto-activated after implementation):`
- line 650 (C-1352): `PM Agent (Auto-activated on mistake detection):`

## deep-research.md

- line 71 (C-1346): `... In every fallback event, record in the source citation table: `fallback_reason: <tavily_missing | tavily_error | tavily_rate_limit | tavily_auth | map_unsupported_fallback | crawl_unsupported_fallback ...`

## deep-research-agent.md

- line 133 (C-1346): `- If a `websearch` or `webfetch` source appears, include `fallback_reason` per the Fallback Policy`
- line 143 (C-1346): ``fallback_reason` enum (set whenever a non-`tavily` backend is used in place of a Tavily op):`

## socratic-mentor.md

- line 174 (C-0904): `explicit_commands: ["/sc:socratic-clean-code", "/sc:socratic-patterns"]`
- line 298 (C-0904): `analyze_to_socratic: "/sc:analyze → /sc:socratic-clean-code for principle learning"`
- line 299 (C-0904): `socratic_to_implement: "/sc:socratic-patterns → /sc:implement for pattern application"`
- line 300 (C-0904): `socratic_to_document: "/sc:socratic discovery → /sc:document for principle documentation"`

## reuse-auditor.md

- line 115 (C-1258): `... lways legal). For this repo the legal home is `superclaude.cli.pipeline.*` (prd already imports from `cli.pipeline`). ...`

## eval-docs-loader.md

- line 27 (C-0987): `Sonnet is sufficient: this is bounded reading + extraction, not open-ended reasoning. Use codebase`

## decide-collector.md

- line 20 (C-0901): `... - a GitHub source: a `gh` read command that names `IronbellyOrg/IronClaude`, its output sent straight into the snapshot file with `>`; for a comment save its body alone, for example `gh api repos/Ir ...`
- line 23 (C-0901): `... -p` and `cp` into `snapshots/`, `sha256sum`, and `gh` read commands that name `IronbellyOrg/IronClaude`. You never run a command that pushes, posts, comments or changes GitHub or the repository. ...`
