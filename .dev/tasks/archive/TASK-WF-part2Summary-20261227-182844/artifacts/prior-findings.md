# Plan review: part 2 of issue 1777

## In plain words

Background: an independent check of the plan for the eight input-check findings, before any code is written.
What each answer does: No answer needed.
Risks: without the repair, two existing tests would fail after the build.

Mode: pre. Depth: quick (Tier 1). Simple plan: no. Verdict: FAIL (one blocking finding).

Plan: `.dev/tasks/to-do/TASK-WF-part2Summary-20261227-182419/TASK-WF-part2Summary-20261227-182419.md`
Source: `.dev/tasks/to-do/TASK-WF-part2Summary-20261227-182419/source.md`
Script folder below: `src/superclaude/skills/sc-issue-protocol/scripts/`

## Coverage
8 of 8 findings have a task: C-0797 and C-0800 (Task 1), C-0801 (Task 2), C-0798 and C-0799 (Task 3), C-0806 (Task 4), C-0813 and C-0815 (Task 5).

## Findings

### F1: Blocking (Missing)
Task 5 makes the full-submit record require a worktree of the current repository. Two existing tests pass a throwaway repository while running from this checkout, so both would fail, and the plan does not say to update them.
- `tests/skills/test_issue_orca_worktree.py:3061-3067` (helper with no working folder), used at `tests/skills/test_issue_orca_worktree.py:3070-3077`.
- `tests/hooks/test_launch_level_guard_worker.py:489-512` (full-submit case, `git init` under the temporary folder, no working folder).
- Task 5's test command does not list `tests/hooks/test_launch_level_guard_worker.py`, and Task 6 runs `tests/skills` only.
- Repair: Task 5 says both tests are run from inside a repository that owns the worktree, and adds the second file to its test command.

### F2: Medium
Task 2 skips markers only inside blocks that `_fenced_blocks` returns, and that function knows triple backtick fences only (`estimate_lookup.py:793-804`). A marker quoted inside a `~~~` block is still counted.
- Repair: Task 2 also treats `~~~` blocks as code.

### F3: Note
`_set_line` and `_raise_route` also match inside code blocks (`estimate_lookup.py:1328-1351`). The source of this part names only the markers.

## Calibration
The blind calibrator scored the card 0.30 under its strict rule (nothing was run) and 0.83 read as defects visible in the source (F1 0.92). No test was run in this review.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "class": "Missing", "category": "other", "anchor": "write no record unless `git_common_dir(args.worktree)` resolves to the same folder", "claim": "The new folder check breaks two existing tests that the plan does not tell the builder to update."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "outside the fenced blocks that `_fenced_blocks` returns", "claim": "A marker quoted inside a tilde fence is still counted."}
```
