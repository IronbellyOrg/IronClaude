# /sc:recommend output for #1188

- Recorded: 2026-12-04T05:22:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1188. Type: feature. Complexity: medium. Summary: .dev/issues/1188/issue-summary.md. Suggested route (default row "Feature, medium" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Remove six unused agents @.dev/issues/1188/issue-summary.md" --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type <architecture|api|component|database> --format spec; 3. /sc:workflow <design doc> --depth standard --handoff none; 4. /sc:implement <plan path>

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and then carry out the removal of six unused agents (issue 1188), whose fix approach, mention list and acceptance checks are already written in the issue and the accuracy check.

Level: 3 — guide section 1, 3.3, row `simple-plan`

Changes files: yes (step 1 writes a plan package under .dev/tasks/to-do/; step 3 deletes six agent files and their plugin copies and edits agents, templates, tests and docs)

Run these in order:

1. /sc:workflow @.dev/issues/1188/issue-summary.md --depth standard --handoff none
2. read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- standard depth and no executing handoff are the defaults.
- The suggested brainstorm and design steps are not needed: the requirements are concrete (six named files, a written fix approach, a grep, a pytest run and make verify-sync as pass conditions), so nothing is left to explore or design.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md on origin/integration (routing table, row `simple-plan`)
- /home/coder/.claude/commands/sc/workflow.md (Read; --depth quick|standard|deep, --handoff none|design|implement)
- /home/coder/.claude/commands/sc/implement.md (Read)
- /home/coder/.claude/skills/sc-workflow-protocol/SKILL.md, /home/coder/.claude/skills/sc-implement-protocol/SKILL.md (present)
- auggie semantic rank: skipped (matched row)
````
