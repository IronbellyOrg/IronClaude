/model claude-gw-tier1b

# Next steps for #1053

Plan boundary: after step 1
Stage: plan
Level: full
Route floor: not applicable

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your `/model` list). `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1053/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1053/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: Bug, complex (a deep `/sc:troubleshoot --fix` first). The cause is already diagnosed with file and line evidence in `.dev/issues/1053/accuracy-check.md`, and the work is documentation, one fixed sentence in two places and regression assertions, so the chain plans directly with `/sc:workflow`.
