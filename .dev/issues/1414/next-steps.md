/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1414

Plan boundary: after step 4
Stage: spec
Level: worktree
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Make remediate.py enforce the same-blocker stop of the /sc:workflow plan review: the re-reviewer writes a repeat_of link per open or regressed blocker (owner answer D1-a) and route answers escalate when the same blocker is open or regressed in two reviews in a row (owner answer D2-a); settle how repeat_of relates to the existing findings-v1 prior lines and whether the first review counts @.dev/issues/1414/issue-summary.md" --blind --output .dev/brainstorms/issue-1414-same-blocker/`
   - Input: `@.dev/issues/1414/issue-summary.md`
2. `/sc:design .dev/brainstorms/issue-1414-same-blocker/merged-requirements.md --type component --format spec --output .dev/brainstorms/issue-1414-same-blocker/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1414/criteria.md --to .dev/brainstorms/issue-1414-same-blocker/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow .dev/brainstorms/issue-1414-same-blocker/design-spec.md --depth standard --handoff none`
5. `/sc:implement <the plan path printed by step 4>`

- Effort estimate: 6 hours
