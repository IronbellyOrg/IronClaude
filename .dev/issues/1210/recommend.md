# /sc:recommend output for #1210

- Recorded: 2026-12-11T02:00:16Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1210. Type: feature. Complexity: complex. Summary: .dev/issues/1210/issue-summary.md. Suggested route (default row "Feature, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Sweep Engine: one engine for run frequency and central functions, with the sweep and the ask net as modules @.dev/issues/1210/issue-summary.md" --depth deep --research deep --codebase --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type architecture --format spec --output <brainstorm dir>/design-spec.md; 3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1210/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: pick the chain of next steps for issue 1210, the Sweep Engine feature. It is a complex feature with open design questions: how one module reads another's output, the process model, where config and state live, and whether `issue_watch` becomes a module.

Level: 3, guide section 3.2, routing row `feature-existing`. The row's step 2, "write and agree a spec file", is done with brainstorm then design, because the issue's design questions are still open (requirement REQ-1210004).

Changes files: steps 1 to 4 write only the brainstorm, design and plan files under `.dev/`. Step 5 changes source and tests.

Run these in order:

1. `/sc:brainstorm "Sweep Engine: one engine for run frequency and central functions, with the sweep and the ask net as modules @.dev/issues/1210/issue-summary.md" --depth deep --research deep --codebase --blind`
2. `/sc:design <brainstorm dir>/merged-requirements.md --type architecture --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1210/criteria.md --to <brainstorm dir>/design-spec.md`
4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`
5. Only when execution is requested: `/sc:implement <the plan path step 4 printed>`

Notes:
- Read the plan that step 4 prints, and its review result, before step 5.
- The issue body's Fix approach is an agent's proposal, not an approved plan.
- Do Stage 1 in sequence with the paused ask-coverage plan (issue 1285), because both edit `sweep/` and `asks/`.

Sources verified:
- `src/superclaude/core/HOW-WE-WORK.md` (routing table, row `feature-existing`)
- `~/.claude/commands/sc/brainstorm.md`, `design.md`, `workflow.md` (Read; every flag above is declared there)
- auggie semantic rank: skipped (matched row)
````
