/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #517

Plan boundary: after step 1
Stage: debug
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do, in your own session, after `--pipeline none`.

1. `/sc:troubleshoot "ccsession proxy fails every request when a tier's first model rejects the default medium effort and never falls through to the next model" --type bug --scope src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py --context .dev/issues/517/issue-summary.md`
   - Input: `@.dev/issues/517/issue-summary.md`
   - Writes its report to `.dev/troubleshoot/<name>-<timestamp>/REPORT.md`. Read it and keep its status and blockers. The debug stage is diagnosis only: no `--fix`, no `/sc:implement`.
2. Write `.dev/issues/517/result.md` (three lines: `outcome`, `artifacts`, `pull_request`) when the report is done.

- Effort estimate: 8 hours
- Default row not used: Bug, medium (the stage is debug, so `--fix` and `/sc:implement` are left out).
