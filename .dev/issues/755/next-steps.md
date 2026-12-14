/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #755

Plan boundary: after step 1
Stage: debug
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Coordinator created several Orca Runs by default, so a worker's question sat unread for hours; find why and set a Run rule" --depth deep --fix --context @.dev/issues/755/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`
   - Input: `@.dev/issues/755/issue-summary.md`
   - Stage command only: it never runs `/sc:implement` or `/task`.
2. Last step: write `.dev/issues/755/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

- Effort estimate: 24 hours
