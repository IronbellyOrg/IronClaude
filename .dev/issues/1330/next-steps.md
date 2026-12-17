/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1330

Plan boundary: after step 4
Stage: spec
Level: full --submit
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Run Sweep Engine modules from a trusted working directory with an explicit root argument @.dev/issues/1330/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1330/issue-summary.md`
2. `/sc:design <merged-requirements.md printed by step 1> --type architecture --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1330/criteria.md --to <brainstorm dir>/design-spec.md`
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`
5. `/sc:implement <plan path printed by step 4>`

- Effort estimate: 6.74 hours
