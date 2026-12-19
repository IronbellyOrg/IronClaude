# /sc:recommend output for #788

- Recorded: 2026-12-03T22:20:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/788. Type: feature. Complexity: simple. Summary: .dev/issues/788/issue-summary.md. Suggested route (default row "Feature, simple" of the /sc:issue chains): /model claude-gw-tier2; 1. /sc:workflow .dev/issues/788/issue-summary.md --depth quick --handoff none; 2. /sc:implement <plan path printed by step 1>

The block below is the skill's output, copied verbatim.

````text
Goal: plan and build one fault test of the existing worker-start path (lost worker-start reply, then a second wake) for issue 788.

Level: 3 — guide section 1, 3.3, row `simple-plan`

Changes files: yes (step 1 writes a plan package under .dev/tasks/to-do/; step 3 adds a test file under tests/issue_pipeline/ and, only if the test finds a gap, a fix)

Run these in order:

1. /sc:workflow .dev/issues/788/issue-summary.md --depth quick --handoff none
2. read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- quick depth fits: the change is one test in one area with a stated acceptance criterion (the "smaller checked plan" case of the row's notes).
- an adequate approved plan goes directly to its executor, without rebuilding.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`)
- src/superclaude/commands/workflow.md (Read: --depth quick|standard|deep, --handoff none|design|implement)
- src/superclaude/commands/implement.md (Read: <path-or-prompt>)
- auggie semantic rank: skipped (matched row)
````
