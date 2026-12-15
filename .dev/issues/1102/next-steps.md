/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #1102

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/1102/issue-summary.md --depth standard --handoff none` (stops at the tasklist package)
   - Input: `@.dev/issues/1102/issue-summary.md` and `@.dev/issues/1102/analysis/analyze-pr_submit.md`
   - Note: the issue body asks for direct implementation without a planning pass, but the owner set the Project Status to Plan, which names this step.

- Effort estimate: 6 hours
