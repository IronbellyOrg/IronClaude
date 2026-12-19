/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #820

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/820/issue-summary.md --depth deep --handoff none`
   - Input: `@.dev/issues/820/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 20 hours
