/model claude-gw-tier1b

(use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1272

Plan boundary: after step 4
Stage: spec
Level: full --submit
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Launch-context matrix carried from spec to PR for issue 1272 @.dev/issues/1272/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/brainstorms/1272-launch-context-matrix`
   - Input: `@.dev/issues/1272/issue-summary.md`
2. `/sc:design .dev/brainstorms/1272-launch-context-matrix/merged-requirements.md --type architecture --format spec --output .dev/brainstorms/1272-launch-context-matrix/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1272/criteria.md --to .dev/brainstorms/1272-launch-context-matrix/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow .dev/brainstorms/1272-launch-context-matrix/design-spec.md --depth deep --handoff none`
5. `/sc:implement <the plan path printed by step 4>`

- Effort estimate: 6.74 hours
