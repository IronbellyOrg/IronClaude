/model claude-gw-tier1b

# Next steps for #1271

Plan boundary: after step 4
Stage: spec
Level: full
Route floor: held

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your `/model` list). `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Lifecycle-matrix test for the shipped ask-relay automation @.dev/issues/1271/issue-summary.md" --blind`
   - Input: `@.dev/issues/1271/issue-summary.md`
2. `/sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1271/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`
5. `/sc:implement <plan path printed by step 4>`

- Effort estimate: 15 hours
- The issue's premise is out of date: PR 1274 fixed issue 1263, so the zero- and several-Run rows pass today and need no expected-failure marks. Settle that in the brainstorm and design (see `.dev/issues/1271/accuracy-check.md`).
