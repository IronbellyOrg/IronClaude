/model claude-gw-tier2 (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1448

Plan boundary: after step 2
Stage: debug
Level: none
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Release prep repeats the pull request merge guard's gh pr ready command to the person when submission holds the draft" --type bug --fix --context .dev/issues/1448/issue-summary.md --scope src/superclaude/skills/sc-release-prep-protocol/SKILL.md`
   - Input: `@.dev/issues/1448/issue-summary.md`
2. `/sc:workflow "<the supported fix from the REPORT.md of step 1, with a reproducing test>" --depth quick --handoff none`
3. `/sc:implement <plan path printed by step 2>`

- Effort estimate: 1.75 hours
