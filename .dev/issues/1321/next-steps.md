/model claude-gw-tier1b

# Next steps for #1321

Plan boundary: after step 1
Stage: plan
Level: none
Route floor: violated on purpose, owner order (the brainstorm and the design are already done and approved, so no brainstorm or design step is listed; the check cannot see them)

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do after `--pipeline none`. The brainstorm is `.dev/brainstorms/20261211-release-packaging/` and the design is `.dev/designs/20261211-release-packaging/design.md` (with `summary.md` and `review/`). Do not run `/sc:brainstorm` or `/sc:design` again.

1. `/sc:workflow @.dev/designs/20261211-release-packaging/design.md --depth standard --handoff none`
   - Input: `@.dev/issues/1321/issue-summary.md`; name the brainstorm folder, `.dev/designs/20261211-release-packaging/summary.md` and the sibling designs for 1267 to 1270 in the prompt. Then read the printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result.
2. `/sc:implement <plan path printed by step 1>`
3. `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`

- Effort estimate: 6.74 hours
- Default row not used: Feature, complex (brainstorm and design already done for this issue).
