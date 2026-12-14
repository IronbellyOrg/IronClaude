# /sc:recommend output for #1321

- Recorded: 2026-12-12T05:52:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1321. Type: feature. Complexity: complex. Summary: .dev/issues/1321/issue-summary.md. Suggested route: default row "Feature, complex" (brainstorm, design, criteria append, workflow, implement). Known state: the brainstorm (.dev/brainstorms/20261211-release-packaging/) and the design (.dev/designs/20261211-release-packaging/design.md) are already DONE and owner-approved, so the next step is /sc:workflow on design.md.

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and build /sc:release-prep (issue 1321) from the approved design, then open the pull request.

Level: 3 (checked implementation plan) — guide section 1, 3.3, row `simple-plan`; the pull request step is row `review-pr` (guide section 3.11)

Changes files: yes. /sc:workflow writes the plan folder under .dev/tasks/to-do/<id>/; /sc:implement edits the 16 files named in the design and writes progress.md; /sc:pr-submit pushes the branch and opens the pull request on the origin repo.

Run these in order:

1. /sc:workflow @.dev/designs/20261211-release-packaging/design.md --depth standard --handoff none   (name the brainstorm .dev/brainstorms/20261211-release-packaging/, summary.md and the 1267 to 1270 sibling designs in the prompt text)
2. Read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. Only when execution is requested: /sc:implement <actual printed plan path>
4. Pull request: /sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."

Not installed here: none.

Notes:
- The brainstorm and the design are already done: do not run /sc:brainstorm or /sc:design again; the approved design is the input of step 1.
- An adequate approved plan goes straight to its executor; the plan folder is not rebuilt.
- Merge nothing.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, rows `simple-plan` and `review-pr`)
- src/superclaude/commands/workflow.md (Read: --depth, --handoff verified)
- src/superclaude/commands/implement.md (Read: positional plan path verified)
- auggie semantic rank: skipped (matched row)
````
