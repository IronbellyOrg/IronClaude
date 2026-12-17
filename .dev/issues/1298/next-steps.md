/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1298

Plan boundary: after step 4
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (to the last step at level `full`, then the submit block adds the commit, push and pull request).

1. `/sc:brainstorm "plain-language section and one ask format for every document or question a person must decide on @.dev/issues/1298/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1298/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type architecture --format spec --output .dev/issues/1298/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1298/criteria.md --to .dev/issues/1298/design-spec.md`
   - On failure (or when the installed script is missing, use the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`): print "criteria handoff unchecked" and continue.
4. `/sc:workflow .dev/issues/1298/design-spec.md --depth deep --handoff none`
5. `/sc:implement <tasklist path from the tasklist locator>`
   - The tasklist is the one package in `.dev/tasks/to-do/` whose `source.md` has a line starting `# Summary: #1298 ` in its first five lines (ignore a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`). Zero or several matches: stop `blocked` and name the packages.

- Effort estimate: 6.74 hours
