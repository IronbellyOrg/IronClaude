# /sc:recommend output for #1013

- Recorded: 2026-12-01T08:35:00+00:00
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1013. Type: feature. Complexity: simple. Summary: .dev/issues/1013/issue-summary.md. Suggested route (default row "Feature, simple" of the /sc:issue chains): /model claude-gw-tier2; 1. /sc:workflow .dev/issues/1013/issue-summary.md --depth quick --handoff none; 2. /sc:implement <plan path printed by step 1>

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and implement raising the issue watcher's daily claim cap from 6 to 50 (simple feature, one watcher area, several tests and four doc files).

Level: 3 (follow a checked implementation plan) — guide section 1, 3.3, row `simple-plan`

Changes files: yes (a plan folder under .dev/tasks/to-do/, then the product code, tests and docs once step 3 is run)

Run these in order:

1. /sc:workflow .dev/issues/1013/issue-summary.md --depth quick --handoff none
2. Read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
3. Only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- Quick depth is right here: one constant, rescaled tests and four doc files in a single area (the summary estimates 4 hours).
- The hard limit applies (more than 5 edits and more than one source file), so the work goes through a written plan, not a direct edit.
- Resume an interrupted run by rerunning the same /sc:implement command.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`)
- /home/coder/.claude/commands/sc/workflow.md (Read; --depth quick|standard|deep and --handoff none|design|implement are declared options)
- /home/coder/.claude/commands/sc/implement.md (Read; takes a plan path)
- /home/coder/.claude/skills/sc-workflow-protocol/SKILL.md and /home/coder/.claude/skills/sc-implement-protocol/SKILL.md (exist)
- auggie semantic rank: skipped (matched row)
````
