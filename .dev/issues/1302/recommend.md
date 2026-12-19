# /sc:recommend output for #1302

- Recorded: 2026-12-12T01:27:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1302. Type: bug. Complexity: complex. Summary: .dev/issues/1302/issue-summary.md. Suggested route (default row "Bug, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:troubleshoot "WC-18 in the worker contract, the working guide and its plugin mirror states a peer discovery route and a reasonable reply wait that issue 1091's merged evidence could not verify" --depth deep --fix --context .dev/issues/1302/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: plan and then carry out the WC-18 wording correction of issue 1302 (two rule clauses in three rule files, four exact-text test pins), with no change to messaging behaviour.

Level: 3 — guide section 1, 3.3, row `simple-plan`

Changes files: yes (step 1 writes a plan package under .dev/tasks/to-do/; step 3 edits src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/core/HOW-WE-WORK.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, tests/skills/test_worker_contract.py and tests/core/test_how_we_work_routing_table.py)

Run these in order:

1. /sc:workflow .dev/issues/1302/issue-summary.md --depth standard --handoff none
2. read the actual printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result
3. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- The `bug` row (troubleshoot first) was not chosen: nothing fails or errors here. The defect is two unverified clauses in rule text, the evidence is already merged (#1303, docs/designs/peer-coordinator-*.md) and the summary names every file, so a diagnosis pass adds nothing; this is ordinary checked implementation planning across five files, which is above the guide's hard limit for a direct change.
- Standard depth and no executing handoff are the defaults; an adequate approved plan goes directly to its executor without rebuilding.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`; row `bug` read and not chosen)
- /home/coder/.claude/commands/sc/workflow.md (Read: argument-hint, --depth standard default, --handoff none default; backing skill ~/.claude/skills/sc-workflow-protocol/SKILL.md present)
- /home/coder/.claude/commands/sc/implement.md (Read: argument-hint <path-or-prompt>; backing skill ~/.claude/skills/sc-implement-protocol/SKILL.md present)
- auggie semantic rank: skipped (matched row)
````
