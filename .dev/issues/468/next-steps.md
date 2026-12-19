/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #468

Plan boundary: after step 1
Stage: debug
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists" --fix --context .dev/issues/468/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`
   - Input: `@.dev/issues/468/issue-summary.md`
2. Last step: write `.dev/issues/468/result.md` with three lines: `outcome`, `artifacts`, `pull_request`. Only the coordinator writes to an issue, a label or a Project.

- Effort estimate: 24 hours
