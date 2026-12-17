/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1081

Plan boundary: after step 1
Stage: plan
Level: full
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1081/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1081/issue-summary.md`
   - The plan must leave the confirmation of REQ-1081002 (a person re-reads gaps 13, 14, 16, 17 and the three corrections) to the owner, and keep frozen lines (verdicts, states, owners, slots) out of any wording-fix change.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 7.5 hours
- Default row not used: bug, medium (`/sc:troubleshoot --fix`): the cause is already known (the task package moved from to-do to done), and the work is planned review and document edits, not diagnosis.
