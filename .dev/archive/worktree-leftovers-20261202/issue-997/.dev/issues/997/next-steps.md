/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #997

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow "Implement issue 997 (RP-1, baseline gate suite and evidence accounting) as scoped in @.dev/issues/997/issue-summary.md and the issue's Done when list"`
   - Input: `@.dev/issues/997/issue-summary.md`
   - Then read the printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 12 hours
- Default row not used: feature, complex (the requirements are already written in the issue, so no brainstorm or design step is needed; the row `simple-plan` of the routing guide applies).
