/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #1302

Plan boundary: after step 1
Stage: plan
Level: full
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1302/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1302/issue-summary.md`
   - Then read the printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: bug, complex (nothing fails or errors; the defect is two unverified rule clauses whose evidence is already merged, so /sc:recommend matched the guide's `simple-plan` row and plans directly from the summary instead of running /sc:troubleshoot first).
