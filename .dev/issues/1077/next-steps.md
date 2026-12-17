/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1077

Plan boundary: after step 4
Stage: spec
Level: worktree
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Issue watcher: start a level none worker that runs /sc:implement --unattended to completion (no commit, no push) when a tasklist exists, instead of ending the claim with implement_level_none; keep the no-tasklist path and the other levels unchanged; settle how the run supplies plan-review proof (PR 1371) per the owner's decision recorded in the summary @.dev/issues/1077/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/brainstorms/issue-1077-level-none-implement/`
   - Input: `@.dev/issues/1077/issue-summary.md`
   - Before step 2: the owner's answer on plan-review proof (summary, "Decision the owner must make before any build") must be in `.dev/issues/1077/owner-decision.md`; the coordinator writes it there. Without it, stop after step 1 and ask.
2. `/sc:design .dev/brainstorms/issue-1077-level-none-implement/merged-requirements.md --type component --format spec --output .dev/brainstorms/issue-1077-level-none-implement/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1077/criteria.md --to .dev/brainstorms/issue-1077-level-none-implement/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow .dev/brainstorms/issue-1077-level-none-implement/design-spec.md --depth deep --handoff none`
5. `/sc:implement <the plan path printed by step 4>`

- Effort estimate: 6.74 hours
