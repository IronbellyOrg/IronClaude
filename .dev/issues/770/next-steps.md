/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #770

Plan boundary: after step 1
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:design @.dev/issues/770/issue-summary.md --type component --format spec`
   - Input: `@.dev/issues/770/issue-summary.md`
   - Route: `spec-route: design` (the issue is a medium feature with explicit acceptance criteria and the 2026-12-02 owner answer already selects option (c)); no brainstorm step first.
   - The stage command never runs `/sc:implement` or `/task`.
2. Write `.dev/issues/770/result.md` (three lines: `outcome`, `artifacts`, `pull_request`). Only the coordinator writes to an issue, a label or a Project.

- Effort estimate: 12 hours
