/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #891

Plan boundary: after step 1
Stage: plan
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/891/issue-summary.md --depth deep --handoff none`
   - Input: `@.dev/issues/891/issue-summary.md`
   - Stops at the tasklist package; this stage never runs `/sc:implement` or `/task`.
2. Write `.dev/issues/891/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

- Effort estimate: 24 hours
