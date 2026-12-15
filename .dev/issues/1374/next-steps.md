/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1374

Plan boundary: after step 3
Stage: spec
Level: none
Route floor: held

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do after `--pipeline none`.

1. `/sc:brainstorm "release-prep nests post-release, no tag needed @.dev/issues/1374/issue-summary.md" --depth standard --research none --output .dev/brainstorms/20261214-prep-nests-post-release`
   - Input: `@.dev/issues/1374/issue-summary.md`
2. `/sc:design .dev/brainstorms/20261214-prep-nests-post-release/merged-requirements.md --type architecture --format spec --output .dev/brainstorms/20261214-prep-nests-post-release/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1374/criteria.md --to .dev/brainstorms/20261214-prep-nests-post-release/design-spec.md`

- Effort estimate: 6.74 hours
- Default row not used: Feature, complex (the owner's order for this run asks for standard depth and no research, and stops at the design: no `/sc:workflow` and no `/sc:implement` step).
- Owner's order for the published design: after step 3 the design is also published as `.dev/designs/20261214-prep-nests-post-release/design.md` with a one-page `summary.md` beside it, then one independent review (one reviewer, a mechanical diff check of what the design says is edited).
