/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #703

Plan boundary: after step 1
Stage: plan
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/703/issue-summary.md` (stop at the tasklist package; do not run `/sc:implement` or `/task`)
   - Input: `@.dev/issues/703/issue-summary.md`
   - Also read: `@.dev/issues/703/accuracy-check.md` and `@.dev/issues/703/analysis/analyze-sc-workflow-protocol.md`. The issue's base branch (master) is stale: use `integration`. Edit `src/superclaude/` and the four existing plugin mirrors, never `.claude/`.
2. Write `.dev/issues/703/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

- Effort estimate: 6 hours
