/model claude-gw-tier1b

# Next steps for #1263

Plan boundary: after step 1
Stage: plan
Level: full
Route floor: not applicable

Run these in order, after the `/model` line (use `/model claude-gw-tier2` when tier1b is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does, to the last step at level `full` (no commit, no push, no pull request; the coordinator does those).

1. `/sc:workflow .dev/issues/1263/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1263/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: Bug, complex (the diagnosis already exists in the issue body and summary; the owner asked to go straight to workflow, implement and submit).
