# /sc:recommend output for #1077

- Recorded: 2026-12-17T03:45:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1077. Type: feature. Complexity: complex. Summary: .dev/issues/1077/issue-summary.md. Suggested route (default row "Feature, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "<topic> @.dev/issues/1077/issue-summary.md" --depth deep --research deep --codebase --blind; 2. /sc:design <merged-requirements.md> --type <...> --format spec --output <brainstorm dir>/design-spec.md; 3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1077/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: choose the next-step chain for issue 1077 (the issue watcher starts an unattended /sc:implement at Pipeline level none when a tasklist exists), a complex feature across the watcher, the worker brief, the worker contract and the design documents, with one open owner decision on plan-review proof.

Level: 3 — guide section 3.2, row `feature-existing`

Changes files: steps 1 and 2 write brainstorm and design artifacts under .dev/brainstorms/; step 3 appends the criteria block to the design file; step 4 writes a plan package under .dev/tasks/to-do/; step 5 (only when execution is approved) edits source, tests, docs and plugin twins.

Run these in order:

1. /sc:brainstorm "Issue watcher: start a level none worker that runs /sc:implement --unattended to completion (no commit, no push) when a tasklist exists, instead of ending the claim with implement_level_none; keep the no-tasklist path and the other levels unchanged; settle how the run supplies plan-review proof (PR 1371) per the owner's decision recorded in the summary @.dev/issues/1077/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/brainstorms/issue-1077-level-none-implement/
2. /sc:design .dev/brainstorms/issue-1077-level-none-implement/merged-requirements.md --type component --format spec --output .dev/brainstorms/issue-1077-level-none-implement/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1077/criteria.md --to .dev/brainstorms/issue-1077-level-none-implement/design-spec.md
4. /sc:workflow .dev/brainstorms/issue-1077-level-none-implement/design-spec.md --depth deep --handoff none
5. only when execution is approved: /sc:implement <the plan path printed by step 4>

Notes:
- The row's "write and agree a spec file" is met by steps 1 to 3; the route floor for a complex feature claimed without --stage requires /sc:brainstorm then /sc:design before /sc:workflow, so the default "Feature, complex" row is kept.
- The owner's decision on plan-review proof (summary, "Decision the owner must make before any build") must be recorded before step 2 settles the design.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- src/superclaude/commands/brainstorm.md (Read: --depth, --research, --codebase, --blind, --output declared)
- src/superclaude/commands/design.md (Read: --type, --format, --output declared)
- src/superclaude/commands/workflow.md (Read: --depth, --handoff declared)
- src/superclaude/commands/implement.md (Read)
- auggie semantic rank: skipped (matched row)
````
