# /sc:recommend output for #1057

- Recorded: 2026-12-02T05:47:39Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1057. Type: feature. Complexity: complex. Summary: .dev/issues/1057/issue-summary.md. Suggested route: default row "Feature, complex" (brainstorm, design, workflow, implement).

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and deliver the Ready status for the issue watcher on top of the Implement status already on integration, including the design change to "Ready triggers nothing".

Level: 3 (follow a checked implementation plan) - guide section 1, 3.2, row `feature-existing`

Changes files: yes. The design step writes a design document, the plan step writes a package under .dev/tasks/to-do/<id>/, and the implement step changes the watcher code, docs and tests.

Run these in order:

1. /sc:design @.dev/issues/1057/issue-summary.md --type component --format spec
2. /sc:workflow <the design document printed by step 1> --depth standard --handoff none
3. Read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
4. Only when execution is requested: /sc:implement <the actual printed plan path>

Notes:
- The requirements are stated in the issue, so the default row's brainstorm step is not used; the design step settles the points the accuracy check found (the "Ready triggers nothing" rule, the no-stage prompt form, completion and Status movement for a Ready claim, Pipeline None and Worktree for Ready).
- /sc:design flags (--type component, --format spec) match its formal usage; /sc:workflow flags (--depth standard, --handoff none) match its formal interface.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- src/superclaude/commands/design.md (Read)
- src/superclaude/commands/workflow.md (Read)
- auggie semantic rank: skipped (matched row)
````
