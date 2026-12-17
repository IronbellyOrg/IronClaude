# /sc:recommend output for #1091

- Recorded: 2026-12-11T03:00:10Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1091. Type: feature. Complexity: medium. Summary: .dev/issues/1091/issue-summary.md. Suggested route (default row "Feature, medium" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Peer coordinator question: record the four research points and the real-prompt check @.dev/issues/1091/issue-summary.md" --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type <architecture|api|component|database> --format spec --output <brainstorm dir>/design-spec.md; 3. issue_criteria.py append --criteria .dev/issues/1091/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: Record five checks (peer discovery, reply wake-up, permission-mode holding, hook enforcement feasibility, and the real-prompt check after image pickup), each in its own evidence file, without stating any unchecked behaviour as a rule.

Level: 3 — guide section 3.2, row `feature-existing` (spec first, then plan, then execute); the spec is shaped with /sc:brainstorm because the method of each live check is still open.

Changes files: yes. Step 1 writes .dev/brainstorms/<ts>-<slug>/; step 2 writes the design spec there; step 3 appends the issue's acceptance criteria to it; step 4 writes a task package under .dev/tasks/to-do/<id>/; step 5 writes the evidence files and any test-pinned contract text. Some checks read live Orca state; none may start a second coordinator session.

Run these in order:

1. /sc:brainstorm "Peer coordinator question: record the four research points and the real-prompt check @.dev/issues/1091/issue-summary.md" --blind
2. /sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type architecture --format spec --output <brainstorm dir>/design-spec.md
3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1091/criteria.md --to <brainstorm dir>/design-spec.md
4. /sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none
5. /sc:implement <plan path printed by step 4>

Notes:
- The default "Feature, medium" row is kept. The route floor requires /sc:brainstorm then /sc:design before any planning step for a medium feature claimed without --stage.
- --type architecture: the checks concern how coordinators find and message each other, not one component or API.
- The real-prompt check (REQ-1091005) must not start a second coordinator session; the accuracy check found the image pickup it waits for has already happened.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `feature-existing`)
- src/superclaude/commands/brainstorm.md (Read: --blind, --output)
- src/superclaude/commands/design.md (Read: --type architecture|api|component|database, --format diagram|spec|code, --output <file>)
- src/superclaude/commands/workflow.md (Read: --depth, --handoff none)
- auggie semantic rank: skipped (matched row)
````
