# /sc:recommend output for #1324

- Recorded: 2026-12-12T21:16:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1324. Type: bug. Complexity: complex. Summary: .dev/issues/1324/issue-summary.md. Suggested route (default row "Bug, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:troubleshoot "Seven Sweep Engine edge-case defects left by issue 1210 in asks relay, probes, precheck timing, harness enumerator and run ledger" --depth deep --fix --context .dev/issues/1324/issue-summary.md --scope src/superclaude/cli/asks; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan. Note: the issue holds seven independent known defects (a) to (g), each with a located cause in .dev/issues/1324/accuracy-check.md, plus two owner decisions (D1, D2); it is built after issue 1330 merges.

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and then fix the seven known Sweep Engine defects (a) to (g) of issue 1324, each with a test that fails before the fix, and record the owner's D1 and D2 answers in the guide.

Level: 3 — guide section 1, 3.3, row `simple-plan`

Changes files: yes. Step 1 writes a tasklist package under .dev/tasks/to-do/; step 3 edits src/superclaude/cli/asks/, src/superclaude/cli/sweep/, src/superclaude/cli/engine/allowlist.py, tests/asks/, tests/sweep/, tests/engine/, tests/paid/harness.py and docs/developer-guide/sweep-engine.md.

Run these in order:

/model claude-gw-tier1b
1. /sc:workflow .dev/issues/1324/issue-summary.md --depth standard --handoff none
2. Read the printed plan .dev/tasks/to-do/<id>/<id>.md and its advisory check result.
3. /sc:implement <plan path printed by step 1>

Notes:
- Row `simple-plan` is chosen over row `bug`: every one of the seven defects already has a located cause with file and line evidence in .dev/issues/1324/accuracy-check.md, so a /sc:troubleshoot diagnosis (the bug row's step 1, and the default "Bug, complex" chain) would repeat finished work; /sc:troubleshoot is also built around one symptom, and this issue holds seven independent ones. What remains is ordinary checked implementation planning across several files.
- Standard depth and no executing handoff are the row's defaults.
- Build the plan only after issue 1330 has merged into integration: items (a), (c), (e) and D1/D2 sit in code 1330 changes (see the "Order and dependency" section of the summary).
- D1 and D2 are owner decisions; the plan records them as open until the owner answers and never assumes an answer.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table, rows `simple-plan` and `bug`)
- /home/coder/.claude/commands/sc/workflow.md (Read: --depth quick|standard|deep, --handoff none)
- /home/coder/.claude/commands/sc/troubleshoot.md (Read: --depth, --fix, --context, --scope; considered and not used)
- /home/coder/.claude/commands/sc/implement.md (Read: path argument)
- auggie semantic rank: skipped (matched row)
````
