/model claude-gw-tier1b

# Next steps for #917

Plan boundary: after step 4
Stage: spec
Level: worktree
Route floor: held

Owner direction: `.dev/issues/917/owner-direction-20261217.md` overrides these steps where they disagree. Do its "Step 0: spec catch-up" first, with native tools (no command), and print `STEP 0 DONE: <path>` when `.dev/issues/917/spec/step0-done.md` is written. Clay's branch and its plan are disregarded. Tracks B and C are started by the coordinator in child worktrees after Step 0; this agent never starts a session itself.

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Decide skill, Track A: the v0 baseline command and the 30-case eval pipeline @.dev/issues/917/spec/decide-spec.md @.dev/issues/917/owner-direction-20261217.md @.dev/issues/917/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/issues/917/tracks/track-a`
   - Input: `@.dev/issues/917/issue-summary.md`
2. `/sc:design .dev/issues/917/tracks/track-a/merged-requirements.md --type architecture --format spec --output .dev/issues/917/design-spec.md`
   - The design file is `.dev/issues/917/design-spec.md` (the route check accepts only that name or a brainstorm-folder one); it is the Track A section of the design, not the merged spec.
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/917/criteria.md --to .dev/issues/917/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. `/sc:workflow .dev/issues/917/design-spec.md --depth deep --handoff none` (builds plan 1, v0 and the eval pipeline; it runs the plan review)
5. `/sc:implement <plan 1 path printed by step 4>` (after the plan boundary, only when a prompt approves it)

After step 4 and before any merge work: wait for the coordinator to copy the Track B and Track C output into `.dev/issues/917/tracks/`, then follow "Merge" of the owner direction file (`/sc:design` where gaps remain, then `/sc:workflow` for plan 2).

- Effort estimate: 140 hours
