/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1062

Plan boundary: after step 3
Stage: spec
Level: full
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable @.dev/issues/1062/issue-summary.md" --blind`
   - Input: `@.dev/issues/1062/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1062/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)

- Effort estimate: 5 hours
- Default row not used: feature, medium (the issue asks for a recorded live test on a separately approved disposable issue and the owner's build-or-drop decision before any code, so the chain stops at the design; /sc:workflow and /sc:implement wait for that decision).
