# /sc:recommend output for #998

- Recorded: 2026-12-02T05:12:59Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/998. Type: feature. Complexity: medium. Summary: .dev/issues/998/issue-summary.md. Suggested route: default row "Feature, medium" (brainstorm, design, workflow, implement).

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and then deliver the one docs-only reference document of issue 998 (caller map and ledger glossary) with checked file and line references.

Level: 3 (follow a checked implementation plan) - guide section 1, 3.3, row `simple-plan`

Changes files: yes. The plan step writes a new package under .dev/tasks/to-do/<id>/. The implement step writes the one new document docs/reference/review-panel-callers.md.

Run these in order:

1. /sc:workflow "Implement issue 998 (RP-2, caller map, entry-point document and ledger glossary) as scoped in @.dev/issues/998/issue-summary.md and the issue's Done when list. Docs-only: one new file docs/reference/review-panel-callers.md, no code, prompt, skill or test edits." --depth standard --handoff none
2. Read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
3. Only when execution is requested: /sc:implement <the actual printed plan path>

Notes:
- The requirements are already stated with acceptance criteria in the issue, so the brainstorm and design steps of the default row add nothing here (the summary's spec-route line says design, and the issue body is that design).
- /sc:workflow and /sc:implement were read in the source checkout and their flags (--depth standard, --handoff none) match the formal interface.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`)
- src/superclaude/commands/workflow.md (Read)
- src/superclaude/commands/implement.md (Read)
- auggie semantic rank: skipped (matched row)
````
