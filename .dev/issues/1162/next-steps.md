/model claude-gw-tier2

# Next steps for #1162

Plan boundary: after step 1
Stage: debug
Level: full --submit
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "A completed swarm result contract can leave its manifest, state and two event-log references blank even when those files exist; PR #1265 (src/superclaude/cli/swarm/reduce.py:644-660) is meant to fix this, so confirm it against the issue's acceptance criterion" --type bug --fix --context .dev/issues/1162/issue-summary.md --scope src/superclaude/cli/swarm`
   - Input: `@.dev/issues/1162/issue-summary.md`
   - Read `.dev/troubleshoot/<name>-<timestamp>/REPORT.md` and keep its status and blockers; with no confirmed change needed, stop here.
2. `/sc:implement <plan path printed by step 1>` (only when the report confirms a change, such as a missing regression test)

- Effort estimate: 2 hours
