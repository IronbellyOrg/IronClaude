/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #818

Plan boundary: after step 3
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Issue watcher W10 (#818): how to record the permission mode of the launched session, and whether to block, flag or drop the second-approver check. The summary says the block half conflicts with the generated approver list, #753 and #722."`
   - Input: `@.dev/issues/818/issue-summary.md`
   - Why brainstorm: spec-route is `brainstorm` (complex issue; the owner must choose block, flag or drop before a design).
2. `/sc:design` on the brainstorm result (the path step 1 prints)
3. Write `.dev/issues/818/result.md` (three lines: `outcome`, `artifacts`, `pull_request`)

- Effort estimate: 12 hours
