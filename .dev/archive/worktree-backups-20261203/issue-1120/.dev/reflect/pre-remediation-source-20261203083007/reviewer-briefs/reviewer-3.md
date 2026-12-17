# Reviewer 3 brief (persona: refactorer; model class: opus)

## T1 card excerpt

Structural and ordering risks for the refactorer lens (from the Tier 1 card):

- R3: Task 1 restores a dropped file with `git checkout HEAD -- path`, which fails when the path is absent from HEAD; the Task 2 setups put old.txt in the base first.
- R4: Task 2 asks for pull request numbers "that no existing test uses" and says 41 to 51 are used; 43 appears with `pr_branch(` followed by a newline, so the used set may be larger (the plan says to grep first).
- R5: Task 7 copies the scripts with `cp -p` and runs `make sync-dev`; the plugin mirror test checks byte equality and the executable bit.

The plan is one linear chain of 8 tasks in 4 phases (each task `Depends on:` the previous one): Phase 1 tests (Tasks 1 to 4, written red first), Phase 2 script fixes (Tasks 5 and 6), Phase 3 plugin mirror (Task 7), Phase 4 design doc (Task 8). Judge whether the ordering, the task sizes, the duplicated artifacts (src script, plugin mirror, design doc, tests) and the red-first discipline are sound and whether any task is too large to review alone, hides a dependency, or leaves a stale duplicate behind.

## Grounding hunks

codegraph run state: index_state=unknown checked_at=2026-12-03T08:25:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1120 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1120 (codegraph lookup tools not listed; use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:1-125

The plan under review is the file at that path. Read it in full from disk. The spec is .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md (49 lines).

### src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:358-392

Read this range from disk: line 360 holds `if [[ "$at" > "$MARK_AT" ]]; then MARK_AT=$at; fi` (scan_marker, must not change) and line 387 holds the reopen guard comparison that Task 6 changes.

### Impact (leads only, Grep fallback): files_held, files_merged and same_sets are called only inside the two scripts (branch-landed.sh:167, 168, 183, 191); reopen_guard is called once at settle.sh:829; the plugin copies of both scripts are byte copies pinned by tests/commands/test_closeout_command.py.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-008 plugin copies byte copy same mode | none by containment (0.5714); Task 7 says byte-identical | confirm | source.md:19 |
| INF-009 design doc lines 279, 282, 284, 296, 332 | Task 8 | covered | source.md:21 |
| INF-010 four failing-first regressions, red first | none by containment (0.3636); Tasks 2, 3, 4 | confirm | source.md:26 |
| INF-012 fourth regression (equal-timestamp reopen) | none by containment (0.5); Task 3 | confirm | source.md:26 |
| INF-013 drop helper for squash and merge_commit | Task 1 | covered | source.md:27 |
| INF-017 keep existing tests passing | none by containment (0.4); Tasks 5 and 6 acceptance | confirm | source.md:31 |
| INF-018 run pytest, sync-dev, verify-sync, lint | Task 7 | covered | source.md:32 |
| INF-019 change limited to listed files | none by containment (0.4); Constraint 1 | confirm | source.md:33 |
| INF-020 merge_differs rule stays | none by containment (0.3636); Constraint 3 | confirm | source.md:7 |
| INF-021 out of scope items | Constraint 1 | covered | source.md:7 |
