# /sc:recommend output for #1062

- Recorded: 2026-12-11T02:11:47Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1062. Type: feature. Complexity: medium. Summary: .dev/issues/1062/issue-summary.md. Suggested route (default row "Feature, medium" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:brainstorm "Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable @.dev/issues/1062/issue-summary.md" --blind; 2. /sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md; 3. uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1062/criteria.md --to <brainstorm dir>/design-spec.md; 4. /sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none; 5. /sc:implement <plan path>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: pick the chain of next steps for issue 1062 (the watcher makes its own operation id on the first launch). The issue says it is not a code request yet. It first needs a recorded live test on a separately approved disposable issue, then your decision in chat to build it or drop it.

Level: 3, guide section 3.2, routing row `feature-existing`. The chain stops at step 2 of that row, the agreed spec, because the issue's only acceptance criterion (REQ-1062001) is the live test plus your decision, not code.

Changes files: only the brainstorm and design files under `.dev/`. No source, tests or GitHub writes. The live test itself needs your separate approval of a disposable issue and is not part of this chain.

Run these in order:

1. `/sc:brainstorm "Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable @.dev/issues/1062/issue-summary.md" --blind`
2. `/sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output <brainstorm dir>/design-spec.md`
3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/1062/criteria.md --to <brainstorm dir>/design-spec.md`

Notes:
- The design should cover both the live-test procedure (the three checks, with counts of sessions and prompts) and the build design, so you can decide right after the test.
- `/sc:workflow` and `/sc:implement` from the default row are left out on purpose. They come only after the test is recorded and you decide to build.
- The issue body's Fix approach is an agent's proposal, not an approved plan.

Sources verified:
- `src/superclaude/core/HOW-WE-WORK.md` (routing table, row `feature-existing`)
- `~/.claude/commands/sc/brainstorm.md`, `design.md` (Read; `--blind`, `--type component`, `--format spec` and `--output` are declared there)
- auggie semantic rank: skipped (matched row)
````
