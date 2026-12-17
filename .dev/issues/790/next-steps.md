/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #790

Plan boundary: after step 2
Stage: spec
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Coordinator C9 handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate (issue 790)"`
   - Input: `@.dev/issues/790/issue-summary.md`
   - Why brainstorm first: the summary's `spec-route` line is `brainstorm` (complex issue across the brief template, worker contract, closeout and post-merge audit).
2. `/sc:design <the brainstorm output path printed by step 1>`
   - Input: `@.dev/issues/790/issue-summary.md`
   - Stops at the design. This stage never runs `/sc:implement` or `/task`.

When the steps are done, write `.dev/issues/790/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

- Effort estimate: 24 hours
