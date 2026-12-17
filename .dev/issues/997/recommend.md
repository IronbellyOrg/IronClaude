# /sc:recommend output for #997

- Recorded: 2026-12-02T04:10:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/997. Type: feature. Complexity: complex. Summary: .dev/issues/997/issue-summary.md. Suggested route: the default "Feature, complex" row (brainstorm, design, workflow, implement).

The block below is the skill's output, copied verbatim.

````text
Goal: pick the next-step chain for issue 997, step 1 of 14 of the Review Panel programme (a baseline gate record, a fate for 13 commits, found or lost marks for two files).

Level: 3, guide section 1 and 3.3, row `simple-plan` (ordinary checked implementation planning; the requirements are already written in the issue, so no brainstorm or design step earns its cost)

Changes files: step 1 writes a plan package under .dev/tasks/to-do/; step 3 would change tests and add .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md.

Run these in order:

1. /sc:workflow "Implement issue 997 (RP-1, baseline gate suite and evidence accounting) as scoped in @.dev/issues/997/issue-summary.md and the issue's Done when list"
2. read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- standard depth and no executing handoff are the defaults.

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md (routing table, row `simple-plan`)
- /home/coder/.claude/commands/sc/workflow.md (Read)
- auggie semantic rank: skipped (matched row)
````
