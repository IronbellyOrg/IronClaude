/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #698

Plan boundary: after step 2
Stage: spec
Level: worktree

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm` on the open choices (how `release-worker` is protected, and how approvers are decided), because the summary's `spec-route` is `brainstorm`: the issue is Complex and the owner must first choose between four release-protection options and decide the approver rule.
   - Input: `@.dev/issues/698/issue-summary.md`
2. `/sc:design` on the option the brainstorm settles, using the brainstorm output path printed by step 1.
   - Input: `@.dev/issues/698/analysis/analyze-issue_pipeline.md`
3. Write `.dev/issues/698/result.md` (three lines: `outcome`, `artifacts`, `pull_request`). It is the last step; only the coordinator writes to the issue.

The stage command never runs `/sc:implement` or `/task`.

- Effort estimate: 20 hours
