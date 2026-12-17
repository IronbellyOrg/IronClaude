# Refactoring Plan

## Overview

- Base variant: Variant 3 (variant-3-original.md, reviewer 3, refactorer)
- Incorporated variants: Variant 2 (2 changes), Variant 1 (2 changes), invariant probe (1 change)
- Planned changes: 6 · Rejected: 3 · Overall risk: Low (all changes add or regrade findings in a review card; no code)

## Planned Changes

### Change #1: Add the worktree-against-branch-ref argument to R3-F2
- Source: Variant 2, R2-F1 (and Round 2 hybrid wording by Variants 1, 2, 3)
- Target: variant-3 R3-F2
- Integration approach: append to the finding's claim and fix
- Rationale: `git branch -a` lists branches, not worktrees, and source.md:15 says "worktree removal is not branch deletion"; Round 2 agreed the fix must take `git branch -a` and `orca worktree list` after the fetch at the start and end of Task 1, list every command run (none a delete, move or worktree command) and explain differences (final wording in round-2.md, Variant 3 section). 3 of 3 advocates, C-001, confidence 60 to 75.
- Risk: Low

### Change #2: Regrade R3-F6 from Note to Medium and fold in the empty-range argument
- Source: Variant 2, R2-F3 (graded Medium by Variants 1, 2 and 3 in Round 2)
- Target: variant-3 R3-F6
- Integration approach: replace
- Rationale: source.md:22 allows an empty range; lines 55 and 60 require "the 13 hashes"/"exactly 13", forcing a false sentence if the range changes; fix: "the hashes the captured range lists, count stated". C-004/X-001, 3 of 3 picked Variant 2, confidence 70 to 80; grade Medium (not Blocking) by 3 of 3 after rebuttals.
- Risk: Low

### Change #3: Make the diff-check fix compare against HEAD and cover the whole `.dev/tasks` tree
- Source: invariant probe INV-002 and INV-009; Variant 1 and 3 fix for line 130
- Target: variant-3 R3-F1
- Integration approach: replace the fix
- Rationale: after `git add` of the record and `.dev/tasks`, use `git diff --cached --name-only` (against HEAD, the rebased base) and allow paths under `.dev/tasks/`; do not use `git status --short --untracked-files=all` because `.dev/issues/1011/` and the reflect output folder are untracked.
- Risk: Low

### Change #4: Add Medium finding on inventory size
- Source: Variant 1, R1-F6, regraded by INV-006
- Target: variant-3, new finding after R3-F5
- Integration approach: append
- Rationale: full `git branch -a` and a 13-row table can exceed the "about 150 changed lines" budget (tasklist:78, :131); fix: paste the relevant rows or state the size and reason.
- Risk: Low

### Change #5: Extend R3-F4/R3-F5 with the stale-content and staging-before-rebase points
- Source: invariant probe INV-001 and INV-003 (and INV-008 sufficiency)
- Target: variant-3 R3-F3, R3-F4, R3-F5
- Integration approach: append
- Rationale: Task 7 reconciles only the header hash and PR rows; the range, `orca worktree list` and `git branch -a` blocks of Tasks 2 to 4 stay stale if integration moved; a staged `.dev/tasks` makes `git rebase` refuse; the agreed fixes alone are therefore insufficient unless these are handled.
- Risk: Low

### Change #6: Merge the Notes
- Source: Variant 1 R1-F5, Variant 3 R3-F7, invariant probe INV-004, 005, 007, 009
- Target: variant-3 Notes
- Integration approach: merge into one Notes list
- Rationale: Constraints list omits `git fetch` and `git rev-parse`; range command exit status; Coordinator worktree fallback; personal data in pasted paths; ".dev/tasks paths" wording.
- Risk: Low

## Changes NOT Being Made

- R1-F4 (extra no-posting scan in Task 7): all three advocates agreed it is low value; a prohibition needs no task (C-005, Variant 2, 3 of 3).
- R2-F4 (matrix omissions): concerns the review brief, not the plan (C-010, tie).
- Variant 2's `git status --short --untracked-files=all` and Variant 3's earlier use of it: dropped after Round 2 (untracked `.dev/issues/1011/` and the reflect output folder).

## Risk Summary

Every change edits a review card, so the rollback is to keep variant-3-original.md unchanged.

## Review Status

Auto-approved (non-interactive), 2026-12-02.
