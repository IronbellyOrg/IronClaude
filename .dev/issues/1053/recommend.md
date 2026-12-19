# /sc:recommend output for #1053

- Recorded: 2026-12-11T02:16:40Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1053. Type: bug. Complexity: complex. Summary: .dev/issues/1053/issue-summary.md. Suggested route (default row "Bug, complex" of the /sc:issue chains): `/model claude-gw-tier1b`; 1. `/sc:troubleshoot "closeout docs and the task_lookup_failed fixed sentence do not match what settle.sh actually does for not_merged" --depth deep --fix --context .dev/issues/1053/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/`; 2. `/sc:implement <plan path printed by step 1>`. The issue body's Fix approach is an agent's proposal, not an approved plan. Note from the summary: documentation, one fixed sentence in two places, a few regression assertions and plugin mirrors; no behaviour, order or exit code changes; the entry step is excluded (issue 1088); "complex" came from the estimate's subsystem count, the accuracy check and the worker's rubric said medium (about 5 hours).

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and carry out the closeout documentation and fixed-sentence fix of issue 1053 (wording, one fixed sentence in two places, regression assertions, plugin mirrors); no behaviour change.

Level: 3 (follow a checked implementation plan) — guide section 1, 3.3, row `simple-plan`

Changes files: yes. /sc:workflow writes a plan package under .dev/tasks/to-do/ and a pre-review report; /sc:implement edits the files named by the plan and writes its progress ledger beside the package (and archives the package when it finishes). Nothing is committed, pushed or merged by these two steps.

Run these in order:

1. /sc:workflow .dev/issues/1053/issue-summary.md --depth standard --handoff none
2. read the actual printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result
3. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- Why not the default row (`bug`, troubleshoot --depth deep): the cause is already diagnosed. `.dev/issues/1053/accuracy-check.md` cites the wrong sentences and the real order of the checks by file and line at origin/integration, and the work is documentation plus assertions. A deep diagnosis would repeat that and then plan anyway. The hard limit still applies: more than one source file means a written plan, so level 3.
- Standard depth and no executing handoff are the defaults; the command's own "--handoff none" keeps execution as a separate step.
- The plan reads the summary, which already holds the REQ-1053 acceptance criteria block; no design step is in this chain, so no criteria carry step is needed.
- Excluded by the issue: the entry step and everything issue 1088 owns.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `simple-plan`; row `bug` considered and not used)
- src/superclaude/commands/workflow.md (Read; options --depth standard and --handoff none verified; activation Skill sc:workflow-protocol)
- src/superclaude/commands/implement.md (Read; path argument verified; activation Skill sc:implement-protocol)
- auggie semantic rank: skipped (matched row)
````
