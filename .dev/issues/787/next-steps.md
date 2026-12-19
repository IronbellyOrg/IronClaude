/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #787

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/787/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/787/issue-summary.md`, `@.dev/issues/787/accuracy-check.md`, `@.dev/issues/787/analysis/analyze-sc-coordinator-protocol.md`
2. `/sc:implement <plan path printed by step 1>`
3. `/sc:pr-submit --monitor 3` (after the scope check; base `integration`)

- Effort estimate: 6 hours
