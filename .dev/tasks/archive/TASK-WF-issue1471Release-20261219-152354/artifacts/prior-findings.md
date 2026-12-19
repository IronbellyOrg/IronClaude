# Reflect report (UC-1, pre-execution, Tier 1)

Spec: `.dev/tasks/to-do/TASK-WF-issue1471Release-20261219-151718/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-issue1471Release-20261219-151718/TASK-WF-issue1471Release-20261219-151718.md`
Run mode: Tier 1, one agent. The blind calibrator and the evidence-validator agents were NOT run (cost); every citation below was re-Read by this session instead (`evidence_validator_ran: false`, so `status: partial`).

## Coverage

The source has no labelled requirement IDs, so Pass 1 found none; Pass 2 read the issue text and found 24 requirement-shaped rows (5 "what to do" items, 5 acceptance criteria, corrections 2.1 to 2.8 with 3.1, 3.2, 4 and the security correction, and the build-small rules). Every row maps to at least one task (preflight: Tasks 1, 2; unassigned: 3, 4; waits: 5, 7, 8; Medium issues: 6, 7, 8; GO: 7, 8; release stage in words: 7, 8, 9; routing rows: 10; changelog: 11; build-small rules: Constraints). Coverage by the union count: 24 of 24 rows have a task. The gaps are below, and none is a missing requirement of the issue.

## Findings

### F1. Blocking (Missing): two pinned files that the change breaks are in no task

The plan changes script lines (Task 1 moves `check_prep`, Task 2 adds `preflight.sh`, Tasks 3, 5 and 6 delete and shift lines) and adds `git` and `gh` lines to skill files (Task 8 puts `gh pr view` and `gh pr list` into `refs/promote.md` and `refs/fix.md`). Two existing checks key on exactly those lines and no task names them:

- `tests/skills/test_worker_contract.py` classifies every git and gh write-verb line of the skill files by its exact text (the block that starts at line 4819, with `_RT_DIR` and its file constants at lines 3349 to 3355). A new line with no row, or a row for a deleted line, fails it.
- `docs/testing/release/a6-baseline.md` lists the unscoped `gh` lines by `path:line`, and `tests/skills/test_release_testing_baselines.py` fails on any moved line (the document says so in its own words: "copy the new `path:line` from the failure message").

Evidence that this is real, not hypothetical: commit `fa61d5f93` (PR 1483) had to update exactly these two files, plus the file tests, after it moved lines in `promote.sh`. Task 11's acceptance command (`tests/skills/test_release_testing_*.py tests/commands tests/core tests/recommend`) does not run `test_worker_contract.py`, so the pull request could pass its own acceptance check and fail CI.
Basis: Missing (a step the change needs, and the acceptance check that would catch it, are absent).

### F2. Blocking (Decision): three acceptance criteria forbid text that the plan itself keeps

The plan's Task 5 criterion (plan line 94), Task 7 criterion (line 123) and Task 8 criterion (line 139) say no sentence of `SKILL.md`, the refs or `promote.sh` may ask a person to run the command again. But `SKILL.md` has stop rows that must keep that sentence because a person has to repair something first: `gh_failed` (line 134, "once the cause is gone, run the same command again"), `checks_not_green` (157), `pr_head_moved` (158) and `candidate_open` (the row at line 100, "run the same script again with `--commit <X>`"), and `promote.sh` keeps `pr_head_moved` ("Close that pull request and run again"). The issue's own wording is narrower ("waiting for approval, run me again", and its acceptance line "No message asks a person to tell the session to run again" is about the approval and slow-CI waits). An implementer who follows the criteria literally must delete the repair-then-rerun advice of real stops; one who keeps it fails the criterion.
Basis: Decision (correcting the criteria changes what the implementer does to four stop rows).

### F3. Medium: the Task 4 grep-style criterion cannot hold

Plan line 83 says the word `assignee` appears in the test files only in `--no-assign` and one new test. Test files also quote the helper's own item names and the `--no-assign` helper output. A real weakness, blocks nothing named above.

### F4. Medium: the fix agent's branch name is taken from output not shown to exist

Task 8 says to take the fix branch from "the branch name the worktree create call printed". `refs/fix.md` and the code read in this run show `orca worktree create` only by its flags; the verified way to read a worktree's branch is `orca worktree list`. UNVERIFIED that the create call prints it.

### F5. Note: `propose` runs from the development tip

Task 2 runs `propose` from a checkout of `origin/<development>` (or `--commit`), not from the merged prep commit, because that commit is not known yet; the cut note says so. Wording only.

## Verdict

Tier 1 stop is not claimed: F1 and F2 are Blocking. Route this plan to Wave 4R (repair the two blocking findings, then one Medium pass).
