/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1252

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1252/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1252/issue-summary.md`
2. `/sc:implement <tasklist path from the tasklist locator: the one package in .dev/tasks/to-do/ whose source.md has a line starting "# Summary: #1252 " within its first five lines>`

- Effort estimate: 6.74 hours
