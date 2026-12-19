/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #766

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/766/issue-summary.md --depth standard --handoff none` (stage `plan`: stops at the tasklist package; it never runs `/sc:implement` or `/task`)
   - Input: `@.dev/issues/766/issue-summary.md`
   - Note: the summary names two open decisions for the owner (whether incomplete transcript-tail evidence may override a proven finished worker, and how cursor paging fits the ten fixed read-only Orca templates). The plan must carry both as explicit decision items and must not settle them.
2. Write `.dev/issues/766/result.md` with three lines: `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 16 hours
