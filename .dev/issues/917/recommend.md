# /sc:recommend output for #917

- Recorded: 2026-12-17T14:30:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/917. Type: feature. Complexity: complex. Summary: .dev/issues/917/issue-summary.md. Suggested route: the "Feature, complex" default row (brainstorm, design, criteria append, workflow, implement). Note: `.dev/issues/917/owner-direction-20261217.md` holds the owner's direction and overrides the steps where they disagree.

The block below is the skill's output, copied verbatim.

````text
Goal: Take issue 917 (Decide skill, taken over by the owner) from an out-of-date spec to a plan built from scratch, following the owner's direction file.

Routing guide: ~/.claude/HOW-WE-WORK.md read; guide_status: no_match. No single routing row fits the whole outcome (a refactor of an existing spec by brainstorm, then design, then a plan). The nearest rows are shape-idea (/sc:brainstorm), focused-design (/sc:design) and simple-plan (/sc:workflow); the caller's default "Feature, complex" chain strings the same three commands together, so it is kept.

Recommended delegation: the default chain, with the owner's Track A scope on step 1 and the plan stopping at the plan boundary (level worktree). The owner direction file adds a Step 0 (spec catch-up, native Read, Grep and Edit work, no command) before step 1, and a merge phase plus a second plan after Tracks B and C come back; those are not commands the claim can run today, so they are named as notes, not steps.

Paste-ready prompt:

```text
Step 0, native tools, before anything else: follow "Step 0: spec catch-up" in .dev/issues/917/owner-direction-20261217.md (copy the spec from Clay's branch into .dev/issues/917/spec/, review it against git log --oneline 14a72a60c..origin/integration, fix the shared contract, write .dev/issues/917/spec/step0-done.md, print STEP 0 DONE).
/sc:brainstorm "Decide skill, Track A: the v0 baseline command and the 30-case eval pipeline @.dev/issues/917/spec/decide-spec.md @.dev/issues/917/owner-direction-20261217.md @.dev/issues/917/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/issues/917/tracks/track-a
/sc:design .dev/issues/917/tracks/track-a/merged-requirements.md --type architecture --format spec --output .dev/issues/917/design-spec.md
/sc:workflow .dev/issues/917/design-spec.md --depth deep --handoff none
```

Sources verified:

- /home/coder/.claude/HOW-WE-WORK.md (routing table: no row for the whole outcome)
- /home/coder/.claude/commands/sc/brainstorm.md (--depth, --research, --codebase, --blind, --output: Read)
- /home/coder/.claude/commands/sc/design.md (--type, --format, --output: Read)
- /home/coder/.claude/commands/sc/workflow.md (--depth, --handoff: Read)
- /home/coder/.claude/commands/sc/implement.md (path argument: Read)
- auggie semantic rank: skipped (the caller fixed the route and the owner direction names the commands; no ranking was run, so no cache lookup either)
````
