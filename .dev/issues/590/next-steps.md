/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #590

Plan boundary: after step 2
Stage: plan
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/590/issue-summary.md` (stops at the tasklist package; do not run `/sc:implement` or `/task`)
   - Input: `@.dev/issues/590/issue-summary.md`
   - Note: validate against `origin/integration`, not the older local source; the accuracy check (`@.dev/issues/590/accuracy-check.md`) says the fixed-50 cap and single-page collector are already fixed by PRs #937, #945 and #948. The remaining work is the unread-result wording decision, bounds documentation and a matched live before/after comparison.
2. Write `.dev/issues/590/result.md` with three lines: `outcome`, `artifacts` (the path of the tasklist package from step 1), `pull_request` (none).

- Effort estimate: 8 hours
