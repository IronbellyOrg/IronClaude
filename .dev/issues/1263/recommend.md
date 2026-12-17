# /sc:recommend output for #1263

- Recorded: 2026-12-10T07:17:01Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1263. Type: bug. Complexity: complex. Summary: .dev/issues/1263/issue-summary.md. Suggested route: default row "Bug, complex" (/sc:troubleshoot --depth deep --fix, then /sc:implement). The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Fix the ask relay so a fresh, unbound session finds the project's Orca Run (issue 1263).

Level: not on the six-level scale (a supporting task) - guide section 3.4, row `bug`

Changes files: yes - the planning step writes a plan package under .dev/tasks/to-do/; the implement step edits src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/commands.py, src/superclaude/core/WORKER-CONTRACT.md and adds tests/asks/test_run_discovery.py.

Run these in order:

1. /sc:workflow .dev/issues/1263/issue-summary.md --depth standard --handoff none
   (guide step 3b: ordinary planned fix; the supported diagnosis is already in the issue body and the summary, so guide steps 1 and 2, /sc:troubleshoot and reading its REPORT.md, are not repeated)
2. /sc:implement <plan path printed by step 1>
   (only because execution was requested; guide step 3b)

Notes:
- Default row not used: the guide row asks for /sc:troubleshoot first; the diagnosis already exists (issue body and summary) and the owner asked to go straight to workflow, implement and submit.
- Planning never authorizes execution; the launch level (full with --submit) is what lets the agent run step 2, then the regression gate, one commit, a push and /sc:pr-submit --monitor 3. It never merges.
- Guide flag `--type <kind>` (step 1 of the row) does not apply because /sc:troubleshoot is not run.

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md (routing table, row `bug`; identical to src/superclaude/core/HOW-WE-WORK.md)
- /home/coder/.claude/commands/sc/workflow.md (argument-hint and options table: --depth, --handoff)
- /home/coder/.claude/commands/sc/implement.md (argument-hint)
- auggie semantic rank: skipped (matched row)
````
