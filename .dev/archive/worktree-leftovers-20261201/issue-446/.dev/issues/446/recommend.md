# /sc:recommend output for #446

- Recorded: 2026-12-01T08:32:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/446. Type: feature. Complexity: simple. Summary: .dev/issues/446/issue-summary.md. Suggested route (default row "Feature, simple"): /model claude-gw-tier2; 1. /sc:workflow @.dev/issues/446/issue-summary.md --depth quick --handoff none; 2. /sc:implement <plan path printed by step 1>

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and implement the WC-9 index.lock bounded retry from the issue summary.

Level: 3 - guide section 1, 3.3, row `simple-plan`

Changes files: yes - step 1 writes a new plan package under .dev/tasks/to-do/<id>/; step 2 edits src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md.

Run these in order:

1. /sc:workflow .dev/issues/446/issue-summary.md --depth standard --handoff none
2. Read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
3. /sc:implement <actual printed plan path>

Notes:
- Standard depth is the guide default. The issue touches three files (contract, test, technical reference), so quick was not used; the default row suggested quick.
- Execution is requested by the claim level (full), so step 3 is included. It stops after implementation: no commit or push unless --submit applies.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`)
- src/superclaude/commands/workflow.md (Read: --depth quick|standard|deep, --handoff none|design|implement)
- src/superclaude/commands/implement.md (Read: /sc:implement <path>)
- installed copies ~/.claude/commands/sc/workflow.md and implement.md match source (diff)
- auggie semantic rank: skipped (matched row)
````
