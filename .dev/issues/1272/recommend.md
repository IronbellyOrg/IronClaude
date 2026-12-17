# /sc:recommend output for #1272

- Recorded: 2026-12-12T03:08:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1272. Type: feature. Complexity: complex. Summary: .dev/issues/1272/issue-summary.md. Suggested route: the default row "Feature, complex" (brainstorm, design, criteria append, workflow, implement). The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Take the complex feature issue 1272 (launch-context matrix carried through spec, design, plan, QA and PR template) from an unshaped idea to an implemented change.

Level: 3 (checked written plan before any implementation), reached through the shape-idea step of guide section 3.1 and the planning and implementation rows `feature-existing` / `simple-plan` of section 3.2 / 3.3. Guide match: ordered combination of rows `shape-idea`, `focused-design`, `feature-existing`; no single row covers it, so the default row of the /sc:issue chains stands.

Changes files: yes. Brainstorm and design write under .dev/brainstorms/; workflow writes a package under .dev/tasks/to-do/; implement edits product files, tests and mirrors and writes its ledger.

Run these in order:

/model claude-gw-tier1b

1. /sc:brainstorm "Launch-context matrix carried from spec to PR for issue 1272 @.dev/issues/1272/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/brainstorms/1272-launch-context-matrix
2. /sc:design .dev/brainstorms/1272-launch-context-matrix/merged-requirements.md --type architecture --format spec --output .dev/brainstorms/1272-launch-context-matrix/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1272/criteria.md --to .dev/brainstorms/1272-launch-context-matrix/design-spec.md
4. /sc:workflow .dev/brainstorms/1272-launch-context-matrix/design-spec.md --depth deep --handoff none
5. /sc:implement <the plan path printed by step 4, .dev/tasks/to-do/<id>/<id>.md>

Notes:
- The brainstorm comes first because the summary's spec-route is brainstorm: the placement of the decision record, how the PR table is filled and the plugin mirror scope are still open.
- Step 5 stays conditional on the actual printed plan path and its advisory check result; read them before running it.
- The issue's Evaluation requirement (eval points, baseline versus treatment on the six historical artifacts, one-line alternatives, read-only real-host run) belongs in the plan; the plan step carries it through the REQ-1272 criteria block.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table, rows shape-idea, focused-design, feature-existing, simple-plan)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/brainstorm.md (Read; --depth, --research, --codebase, --blind, --output verified; installed copy identical)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/design.md (Read; --type, --format, --output <file> verified; installed copy identical)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/workflow.md (Read; --depth deep, --handoff none verified; installed copy identical)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/implement.md (Read; path argument verified; installed copy identical)
- auggie semantic rank: skipped (guide matched)
````
