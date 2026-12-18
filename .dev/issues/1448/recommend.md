# /sc:recommend output for #1448

- Recorded: 2026-12-18T07:41:35Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1448. Type: bug. Complexity: simple. Summary: .dev/issues/1448/issue-summary.md. Suggested route (default row "Bug, simple"): /model claude-gw-tier2; 1. /sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Fix issue 1448 (release prep repeats the pull request tool's readiness command to the person), a bug of simple size.

Level: not on the six-level scale (a supporting task) - guide section 3.4, row `bug`

Changes files: yes. Step 1 writes a report folder under .dev/troubleshoot/. Step 3 writes a plan folder under .dev/tasks/to-do/. Step 4 edits source and test files.

Run these in order:

1. /sc:troubleshoot "Release prep repeats the pull request merge guard's gh pr ready command to the person when submission holds the draft" --type bug --fix --context .dev/issues/1448/issue-summary.md --scope src/superclaude/skills/sc-release-prep-protocol/SKILL.md
2. Read .dev/troubleshoot/<name>-<timestamp>/REPORT.md and keep its status and blockers.
3b. /sc:workflow "<the supported fix from REPORT.md, with a reproducing test>" --depth quick --handoff none
    Then read the printed plan path .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
4. Only when execution is requested: /sc:implement <the actual printed plan path>

Notes:
- No speculative fix for a result that is unconfirmed, failed or blocked.
- /sc:troubleshoot --depth quick with --fix is invalid, so step 1 runs at the default depth.
- Planning never authorizes execution.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `bug`)
- ~/.claude/commands/sc/troubleshoot.md, ~/.claude/commands/sc/workflow.md, ~/.claude/commands/sc/implement.md (Read; --type, --fix, --scope, --context, --depth, --handoff verified)
- auggie semantic rank: skipped (matched row)
````
