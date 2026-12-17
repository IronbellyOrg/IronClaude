/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1091

Plan boundary: after step 4
Stage: spec
Level: full --submit
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Peer coordinator question: record the four research points and the real-prompt check @.dev/issues/1091/issue-summary.md" --blind`
   - Input: `@.dev/issues/1091/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type architecture --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1091/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`
5. `/sc:implement <plan path printed by step 4>`
   - No check may start a second coordinator session (REQ-1091005), and no rule text may state a fixed wait, wake-up guarantee, discovery command or permission-mode behaviour before its check is recorded (REQ-1091006).

- Effort estimate: 6.5 hours
