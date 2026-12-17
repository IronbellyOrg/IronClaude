# /sc:recommend output for #1088

- Recorded: 2026-12-11T02:57:40Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1088. Type: bug. Complexity: complex. Summary: .dev/issues/1088/issue-summary.md. Suggested route (default row "Bug, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:troubleshoot "Every /sc:closeout run ends partial because the work report entry step escalates surface_absent for a report-entry command that will never be built" --depth deep --fix --context .dev/issues/1088/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Fix closeout so it settles two items (issue and Orca task) and drops the work report entry step, as the owner decided on 2026-12-02.

Level: 3 — guide section 1, 3.3, row `simple-plan`

Changes files: yes. Step 1 writes a new task package under .dev/tasks/to-do/<id>/ (plan, source, return contract, advisory review). Step 2 edits the closeout script, skill, command, design doc, user guides, routing guide copies and tests, in src/superclaude/ and the plugins/superclaude/ mirror.

Run these in order:

1. /sc:workflow .dev/issues/1088/issue-summary.md --depth standard --handoff none
2. read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. /sc:implement <actual printed plan path>

Notes:
- The bug row (/sc:troubleshoot first) was not used: the cause is already known and stated in the issue (the report-entry command will never be built, issues 795 and 720 closed as not planned), and the owner already chose the fix (drop the entry step). What remains is a planned multi-file removal, not a diagnosis.
- Over the direct-change limit (many files across src/, plugins/, docs/ and tests/), so a written plan comes first.
- Coordinate with open issue 1053, which edits the same section of docs/designs/sc-closeout.md.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`)
- src/superclaude/commands/workflow.md (Read: --depth quick|standard|deep, --handoff none|design|implement)
- src/superclaude/commands/implement.md (accepts a tasklist path)
- auggie semantic rank: skipped (matched row)
````
