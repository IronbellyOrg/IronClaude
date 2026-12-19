/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1319

Plan boundary: after step 4
Stage: spec
Level: full --submit
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration @.dev/issues/1319/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1319/issue-summary.md`
   - Note: the owner decisions in the issue are settled; the brainstorm explores how to build them, and does not reopen them.
2. `/sc:design <merged-requirements.md> --type component --format spec --output <brainstorm dir>/design-spec.md` (`<brainstorm dir>` and `<merged-requirements.md>` are the paths step 1 prints)
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1319/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`
5. `/sc:implement <plan path>` (the plan path step 4 prints)

- Effort estimate: 6.74 hours
