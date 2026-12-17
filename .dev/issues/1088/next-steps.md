/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1088

Plan boundary: after step 1
Stage: plan
Level: full --submit
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1088/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1088/issue-summary.md`
   - The plan covers every file the accuracy check lists (`.dev/issues/1088/accuracy-check.md`), keeps the `src/superclaude/` and `plugins/superclaude/` copies byte-identical, and coordinates with open issue 1053 on `docs/designs/sc-closeout.md`.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: bug, complex (`/sc:troubleshoot --depth deep --fix`): the cause is already known and the owner already chose the fix (drop the entry step), so the work is a planned multi-file removal, not a diagnosis.
