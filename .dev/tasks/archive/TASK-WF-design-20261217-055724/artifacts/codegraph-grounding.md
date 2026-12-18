# Codegraph grounding (TASK-WF-design-20261217-055724)

## Run state

- index_state: error (the status answer carried "Changes since index: unknown", classified as the catch-all error by the readiness guide); token graph:parse_failed
- checked_at: 2026-12-17T04:29:30Z (the one readiness check of this run, made for the plan this one replaces; the same worktree and head)
- worktree_root and projectPath: the issue worktree, head origin/integration acc38359b
- access: mcp listed; no lookup tool was called because the index is not fresh; every lookup used Grep, Glob and Read of live files

## Resolved symbols

The same files and symbols as the replaced plan (see its grounding note in `.dev/tasks/archive/TASK-WF-design-20261217-042930/artifacts/`), re-read for the review findings: `scripts/release_prep.py` `_dirty` (434), `_committed` (449), `_tree_step` (464; `_dirty` at 503, `not_from_development` at 510-518, `_committed` at 538), `_leg_scope` (805), `cmd_check` (886), check parser (985-994); `resolve.py` `emit` (53-62), `COMMANDS` (649); prep skill Waves (36-60); `tests/release_prep/conftest.py` fake world (86-119); `tests/skills/test_release_prep_recovery.py` `pin_problems` (153).

## Dependents

Same as the replaced plan. New in this plan: Task 10 (a scripted scratch exercise) depends on Task 9; Task 7 depends on Task 1; Task 12 depends on Tasks 5, 9 and 11.

## Pre-check

Floor only. All files named by Tasks 1 to 15 exist at the head except the three new test files, which the plan creates. Dependents of touched symbols that no task names: none new.
