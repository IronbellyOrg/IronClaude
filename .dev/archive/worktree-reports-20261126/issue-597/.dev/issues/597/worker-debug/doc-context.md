# Documentation Context Card

**Generated**: 2026-11-23T22:35:08Z
**Wave**: 1.5
**Scope**: inferred research-routing instruction boundary; no explicit --scope

## Release context
- **Release**: None found in the scoped current/complete release lookup.
- **Artifacts**: None.
- **Summary**: No applicable release contract returned by Branch A; do not infer runtime routing from release history.
- **Confidence**: no scored release hit.

## Architectural docs consulted
- `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`: current by mtime/header heuristic; agent selection and MCP use are instruction-driven, not a framework-wide executable router.
- `docs/developer-guide/technical-architecture.md`: current by heuristic; instructions differ from executable CLI/hooks.
- `CLAUDE.md`: current by heuristic; MCP preference does not ban native fallbacks.
Currency metadata: document and affected-source epoch mtimes equal 1795473075. Checkout mtimes are a weak freshness signal, not proof of semantic currency. Branch discovery used native fallback because Augment was unavailable to restricted analysts.

## Restrictions / decisions that constrain the fix
- `src/superclaude/agents/deep-research.md:41`: Tavily-first search/extraction, Context7-first documentation, native fallback only when unavailable.
- `src/superclaude/agents/deep-research.md:63`: missing tools, repeated transport failure, quota or authentication failure permit fallback; never silent fallback.
- `src/superclaude/core/RESEARCH_CONFIG.md:112`: preserve native handling of local files and simple explanations.
- `src/superclaude/core/RESEARCH_CONFIG.md:137`: preserve documented fallback destinations.
- `src/superclaude/agents/deep-research.md:5`: source tool declarations do not establish launched runtime availability.
- `src/superclaude/mcp/MCP_Tavily.md:74`: preserve advanced-depth overrides, do not flatten to basic.

## Re-frame signals
- This is a conversational delegation instruction gap consistent with a historical report, not evidence that research agents lack tool declarations.
- Source checks cannot establish first-tool choice, effective delegate tools, fallback reasons or historical frequency.
- Keep any routing proposal narrow; preserve native/local fallbacks and avoid installer/server or depth-profile redesign.
