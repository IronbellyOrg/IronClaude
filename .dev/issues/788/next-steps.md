/model claude-gw-tier2

# Next steps for #788

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/788/issue-summary.md --depth quick --handoff none`
   - Input: `@.dev/issues/788/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 3 hours
