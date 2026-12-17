/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #773

Plan boundary: after step 1
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:design @.dev/issues/773/issue-summary.md --type component --format spec --output .dev/issues/773/design.md` (spec-route: design, because the issue is medium and states its acceptance criteria)
   - Input: `@.dev/issues/773/issue-summary.md` and `@.dev/issues/773/analysis/analyze-sc-issue-protocol.md`

- Effort estimate: 14 hours
