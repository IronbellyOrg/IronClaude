# /sc:recommend output for #1414

- Recorded: 2026-12-16T15:30:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1414. Type: feature. Complexity: medium. Summary: .dev/issues/1414/issue-summary.md. Suggested route (default row "Feature, medium" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "make remediate.py enforce the same-blocker stop with a checked repeat_of link @.dev/issues/1414/issue-summary.md" --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md; 3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1414/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: choose the next-step chain for issue 1414 (make remediate.py enforce the same-blocker stop through a checked repeat_of link), a medium feature of about 6 hours across the workflow script, its protocol text, the shared review-card prompt, the plugin twins and tests.

Level: 3 — guide section 3.2, row `feature-existing`

Changes files: steps 1 and 2 write brainstorm and design artifacts under .dev/brainstorms/; step 3 appends the criteria block to the design file; step 4 writes a plan package under .dev/tasks/to-do/; step 5 (only when execution is approved) edits source, tests and plugin twins.

Run these in order:

1. /sc:brainstorm "Make remediate.py enforce the same-blocker stop of the /sc:workflow plan review: the re-reviewer writes a repeat_of link per open or regressed blocker (owner answer D1-a) and route answers escalate when the same blocker is open or regressed in two reviews in a row (owner answer D2-a); settle how repeat_of relates to the existing findings-v1 prior lines and whether the first review counts @.dev/issues/1414/issue-summary.md" --blind --output .dev/brainstorms/issue-1414-same-blocker/
2. /sc:design .dev/brainstorms/issue-1414-same-blocker/merged-requirements.md --type component --format spec --output .dev/brainstorms/issue-1414-same-blocker/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1414/criteria.md --to .dev/brainstorms/issue-1414-same-blocker/design-spec.md
4. /sc:workflow .dev/brainstorms/issue-1414-same-blocker/design-spec.md --depth standard --handoff none
5. only when execution is approved: /sc:implement <the plan path printed by step 4>

Notes:
- The row's "write and agree a spec file" is met by steps 1 to 3; the route floor for a medium feature claimed without --stage requires /sc:brainstorm then /sc:design before /sc:workflow, so the default "Feature, medium" row is kept as suggested.
- Existing approved plans keep their executor directly (none exists for this issue).

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- src/superclaude/commands/brainstorm.md (Read: --blind, --output declared)
- src/superclaude/commands/design.md (Read: --type, --format, --output declared; the guide's focused-design note "no declared output flag" is out of date)
- src/superclaude/commands/workflow.md (Read: --depth, --handoff declared)
- src/superclaude/commands/implement.md (Read)
- auggie semantic rank: skipped (matched row)
````
