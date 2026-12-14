# /sc:recommend output for #1330

- Recorded: 2026-12-12T21:12:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1330. Type: feature. Complexity: complex. Summary: .dev/issues/1330/issue-summary.md. Suggested route (default row "Feature, complex" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Run Sweep Engine modules from a trusted working directory with an explicit root argument @.dev/issues/1330/issue-summary.md" --depth deep --research deep --codebase --blind; 2. /sc:design <merged-requirements.md> --type architecture --format spec --output <brainstorm dir>/design-spec.md; 3. issue_criteria.py append --criteria .dev/issues/1330/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Plan and build issue 1330 (run every Sweep Engine module from a trusted working directory outside the scanned checkout and pass the checkout root explicitly), a complex feature in an existing system.

Level: 3 — guide section 3.2, row `feature-existing`

Changes files: yes. Steps 1-2 write a brainstorm folder and a design spec under .dev/; step 3 appends the issue's acceptance criteria to that spec; step 4 writes a tasklist package under .dev/tasks/; step 5 edits source, tests and docs (src/superclaude/cli/engine/, tests/engine/, docs/developer-guide/sweep-engine.md, the FR-012 source).

Run these in order:

/model claude-gw-tier1b
1. /sc:brainstorm "Run Sweep Engine modules from a trusted working directory with an explicit root argument @.dev/issues/1330/issue-summary.md" --depth deep --research deep --codebase --blind
2. /sc:design <merged-requirements.md printed by step 1> --type architecture --format spec --output <brainstorm dir>/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1330/criteria.md --to <brainstorm dir>/design-spec.md
4. /sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none
   Read its printed plan and advisory check result.
5. /sc:implement <plan path printed by step 4>

Notes:
- The row's step 2 (write and agree a spec file) is carried out by steps 1-3: the issue changes a stated requirement (FR-012) and leaves decision D1 to be recorded, so a brainstorm then an architecture spec is the spec route for this complex feature.
- The issue body's Fix approach is a proposal, not an approved plan; no adequate approved plan exists, so the workflow step is not skipped.
- Step 1 (the optional /sc:analyze) is not needed: .dev/issues/1330/analysis/analyze-engine.md already holds a deep analysis of src/superclaude/cli/engine.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- /home/coder/.claude/commands/sc/brainstorm.md (Read: --depth quick|standard|deep, --research light|deep|none, --codebase, --blind)
- /home/coder/.claude/commands/sc/design.md (Read: --type architecture, --format spec, --output <file>)
- /home/coder/.claude/commands/sc/workflow.md (Read: --depth quick|standard|deep, --handoff none)
- /home/coder/.claude/commands/sc/implement.md (Read: path argument)
- auggie semantic rank: skipped (matched row)
````
