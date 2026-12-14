/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1324

Plan boundary: after step 1
Stage: plan
Level: worktree
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1324/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1324/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: Bug, complex (all seven defects already have located causes in accuracy-check.md, so a /sc:troubleshoot diagnosis would repeat finished work; /sc:recommend chose the simple-plan row).
