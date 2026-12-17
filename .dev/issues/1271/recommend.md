# /sc:recommend output for #1271

- Recorded: 2026-12-11T13:21:30Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1271. Type: feature. Complexity: medium. Summary: .dev/issues/1271/issue-summary.md. Suggested route (default row "Feature, medium" of the /sc:issue chains): `/model claude-gw-tier1b`; 1. `/sc:brainstorm "Lifecycle-matrix test for the shipped ask-relay automation @.dev/issues/1271/issue-summary.md" --blind`; 2. `/sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md`; 3. the criteria append onto the design file; 4. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`; 5. `/sc:implement <plan path>`. The issue body's Fix approach is an agent's proposal, not an approved plan. Note from the summary: the issue is already specified in detail and its central premise is out of date because PR 1274 fixed issue 1263; effort 15 hours, medium; the claim runs at level full with submit.

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and build the free lifecycle-matrix test and its document for issue 1271, re-decided around the fact that PR 1274 already fixed issue 1263.

Level: 3 (follow a checked implementation plan) — guide section 1, 3.2, row `feature-existing`

Changes files: yes. /sc:brainstorm and /sc:design write report and design files under .dev/brainstorms/; /sc:workflow writes a plan package under .dev/tasks/to-do/ and an advisory pre-review report; /sc:implement edits the files named by the plan (new tests/lifecycle/ files, docs/developer-guide/lifecycle-matrix.md, .dev/issues/1271/ eval report) and writes its progress ledger beside the package. Nothing is committed, pushed or merged by these steps.

Run these in order:

1. /sc:brainstorm "Lifecycle-matrix test for the shipped ask-relay automation @.dev/issues/1271/issue-summary.md" --blind
2. /sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1271/criteria.md --to <brainstorm dir>/design-spec.md   (project copy .claude/skills/sc-issue-protocol/scripts/issue_criteria.py when the installed one is missing; on failure print "criteria handoff unchecked" and continue)
4. /sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none
5. read the actual printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result
6. only when execution is requested: /sc:implement <actual printed plan path>

Notes:
- The guide's row `feature-existing` would write one agreed spec and plan from it. Steps 1 and 2 are kept because the claim's route floor requires /sc:brainstorm and then /sc:design before the first /sc:workflow for a medium feature; they are also where the stale premise is re-decided.
- The brainstorm and design must settle: the zero- and several-Run rows pass on today's code, so the expected-failure marks of the issue are dropped; the Run-list shapes become the run-list rows the relay reads; the eval arms exclude the one that predates the relay (PR 977); the real-host check is limited to read-only lookups, because `asks relay --check` writes reports and ledgers.
- Explicit choices kept: --blind for the brainstorm; standard depth and no executing handoff for the plan.
- Existing approved plan: none found, so none is reused.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- src/superclaude/commands/brainstorm.md (Read; --blind and the topic form verified; activation Skill sc:brainstorm-protocol)
- src/superclaude/commands/design.md (Read; --type, --format and --output verified in its Usage; installed copy identical)
- src/superclaude/commands/workflow.md and implement.md (Read earlier in this session; --depth standard, --handoff none and the path argument verified)
- auggie semantic rank: skipped (matched row)
````
