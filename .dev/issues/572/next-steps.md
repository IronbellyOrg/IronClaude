/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #572

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/572/issue-summary.md`
   - Input: `@.dev/issues/572/issue-summary.md`, `@.dev/issues/572/accuracy-check.md`, `@.dev/issues/572/analysis/analyze-agents.md`
   - Scope the plan to recording one disposition per agent (all 54) and to the first removals with no command or skill caller (rf-task-executor, rf-team-lead, rf-task-builder), plus the two stale-text fixes in rf-task-builder and rf-qa. Stops at the tasklist package.
2. `/sc:implement <the tasklist package path printed by step 1>`

- Effort estimate: 24 hours
