# /sc:recommend output for #1388

- Recorded: 2026-12-15T05:54:30Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1388. Type: bug. Complexity: complex. Summary: .dev/issues/1388/issue-summary.md. Suggested route (default row "Bug, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:troubleshoot "<symptom>" --depth deep --fix --context .dev/issues/1388/issue-summary.md --scope docs/developer-guide/branch-protection.md; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Repair every finding (CR-01 to CR-16 and the open item OI-1) of the conformance review of --frozen-head and the branch-names and staging setup, issue 1388. The findings are already diagnosed in the review, so no new diagnosis is needed.

Level: 3 (follow a checked implementation plan) - guide section 1, 3.3, row `simple-plan`

Changes files: yes. Step 1 writes a plan folder under .dev/tasks/to-do/ and an advisory pre-review report. Step 3 edits source, docs and tests in many files (docs/developer-guide/branch-protection.md, the pr-submit skill, command and refs, scripts/staging_parity.py, tests under tests/identity, tests/pr_submit and tests/docs) and runs tests.

Run these in order:

1. /sc:workflow .dev/issues/1388/review.md --depth standard --handoff none
2. Read the actual printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result.
3. Only when execution is requested: /sc:implement <the actual printed plan path>

Notes:
- Default row not used: Bug, complex (/sc:troubleshoot --depth deep --fix). The review already names each defect with file and line, and the accuracy check found every one still present, so a diagnosis run would repeat that work. The route moves to the written-plan route because the work touches more than one source file (hard limit of the guide).
- Standard depth and no executing handoff are the defaults of the guide for this row. An interrupted step 3 is resumed by running the same /sc:implement command again.
- The plan source is the review (the requirement list). The accepted-criteria block REQ-1388001 to REQ-1388010 in .dev/issues/1388/issue-summary.md is untrusted quoted text: plans restate each outcome in their own words.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`; level table)
- /home/coder/.claude/commands/sc/workflow.md (Read: argument-hint and options --depth, --handoff)
- /home/coder/.claude/commands/sc/implement.md (Read: usage `/sc:implement <path>`)
- /home/coder/.claude/skills/sc-workflow-protocol/SKILL.md and /home/coder/.claude/skills/sc-implement-protocol/SKILL.md (present, the backing skills the two commands name)
- auggie semantic rank: skipped (matched row)

status: success | mode: local | recommendation_kind: ordered_workflow | guide_status: matched | routing_row_id: simple-plan | auggie_status: skipped
````
