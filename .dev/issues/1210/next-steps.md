/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1210

Plan boundary: after step 4
Stage: spec
Level: worktree
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Sweep Engine: one engine for run frequency and central functions, with the sweep and the ask net as modules @.dev/issues/1210/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1210/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type architecture --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1210/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`
5. `/sc:implement <plan path printed by step 4>`

- Effort estimate: 6.74 hours
- Sequencing note: the paused ask-coverage plan (issue 1285, package `TASK-WF-remediationSourc-20261210-214456`) edits the same `sweep/` and `asks/` modules; Stage 1 should be sequenced with it.
