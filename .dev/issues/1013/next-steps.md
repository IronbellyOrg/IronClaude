/model claude-gw-tier2   (simple work; use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #1013

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1013/issue-summary.md --depth quick --handoff none`
   - Input: `@.dev/issues/1013/issue-summary.md`
   - Note: the summary says the issue's test recipe needs correction (48 one-launch cycles cannot prove a ceiling of 50; the dry-run clock arithmetic must change with the cycle count). Plan from the summary and `.dev/issues/1013/analysis/analyze-issue_watch.md`, not the issue's recipe.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 4 hours
