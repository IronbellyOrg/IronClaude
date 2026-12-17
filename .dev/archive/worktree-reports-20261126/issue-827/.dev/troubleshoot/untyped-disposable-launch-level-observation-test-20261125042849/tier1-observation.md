# Tier 1 observation (issue 827)

Captured 2026-11-25T04:28:49Z (date -u, this turn).

## Grounding (native floor: codegraph index not fresh, "Pending resolution: 124047 references from an interrupted index run", codegraph_status this turn; Augment search not called, see audit.log)

- docs/designs/sc-issue-launch-level-hook.md:318 defines OB-H2 (first prompt, session file, IR-4 refusals) as an observation "after the claim feature ships".
- docs/designs/sc-issue-launch-level-hook.md:319 defines OB-H3 as a "test issue, each level, after all prior gates"; `W` (worktree level) must stop and unlock by both routes.
- docs/designs/sc-issue-launch-level-hook.md:369 states the gate: "no real governed launch until both pass".
- docs/designs/sc-issue-launch-level-hook.md:627 states OB-H2 and OB-H3 are pending, none run.
- src/superclaude/cli/issue_watch/launch.py:48 `GOVERNED_LEVELS_ALLOWED = False` (ship gate closed; only Pipeline None launches from the watcher).

## Observation

No failure, error, stack trace or reproducer exists. No repro available: run-site unobservable. Nothing was executed.
The session itself (launched by `/sc:issue --claim 827` at level worktree) is the OB-H3 W-part test subject; its outcome is not observable from inside the session and was not assessed.

## Behaviour definitions

None needed: no hypothesis asserts what a primitive does.
