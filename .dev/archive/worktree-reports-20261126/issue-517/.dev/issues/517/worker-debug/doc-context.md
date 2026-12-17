# Documentation Context Card

Built inline by the orchestrator from the issue's own analysis files (the three parallel discovery branches were not dispatched; see Grounding Gaps in REPORT.md).

## Release context
None found.

## Architectural docs consulted
- `.dev/issues/517/analysis/analyze-local-gateway-alias-proxy.md` and `.dev/issues/517/accuracy-check.md` (issue-pipeline analysis, written 2026-11 on this baseline): currency not checked by mtime, verdict unknown.

## Restrictions / decisions that constrain the fix
- Issue 517 acceptance: the effort rejection must never put the model in `_cooldowns`; a following `effort: high` request must still reach it (issue body, "This 400 must never park a model").
- Other 400s, the oversized-backup rule (proxy:950) and usage/server cooldowns stay unchanged.
- `src/superclaude/agents/issue-worker-t3.md` workaround stays as is (issue summary).

## Re-frame signals
- Today the 400 is NOT parked (it is `kind=request`); the park risk comes only from a naive switch-rule fix.
