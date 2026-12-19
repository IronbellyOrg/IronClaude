/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #881

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/881/issue-summary.md`
   - Input: `@.dev/issues/881/issue-summary.md`
   - Stage `plan`: stops at the tasklist package; it never runs `/sc:implement` or `/task`.

- Effort estimate: 24 hours
