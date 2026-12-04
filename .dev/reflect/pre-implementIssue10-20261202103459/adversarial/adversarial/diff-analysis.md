# Diff Analysis: reviewer-card Comparison

## Metadata

- Generated: 2026-12-02T10:43:00Z
- Variants compared: 3 (variant-1 = reviewer 1 analyzer, variant-2 = reviewer 2 qa, variant-3 = reviewer 3 refactorer)
- Subject: three pre-execution reviews of the same tasklist (.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-103232/TASK-WF-implementIssue10-20261202-103232.md) against its spec
- Total differences found: 25
- Categories: structural (2), content (10), contradictions (2), unique (5), shared assumptions (3, promoted 2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card shape | Verdict, Findings, Coverage check, as requested | Same sections after normalization; the reviewer first returned a deviation table with a Category column (Drift) instead of the requested shape | Verdict, Findings, Coverage check, as requested | Low |
| S-002 | Severity labelling | One grade per finding | R2-F1 to R2-F3 carry a Blocking grade in the text and a MEDIUM label in the table | One grade per finding | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Variant 3 approach | Severity |
|---|-------|--------------------|--------------------|--------------------|----------|
| C-001 | Task 1 acceptance, "git branch -a output is the same before and after" (tasklist:42) | Blocking. Replace with "no deleting or moving command was run; differences explained" | Blocking. Branch equality cannot show that no worktree changed; use an action-scoped no-deletion check and record inventories separately | Blocking. Narrow it: four named worktrees stay absent, no local branch ref changes, "before" taken after the fetch | Medium |
| C-002 | Task 7 diff check (tasklist:130) | Blocking. Stage, then `git diff --cached --name-only origin/integration`; name allowed extras | Blocking. Add a tracking step; inspect untracked paths against allowed exceptions | Blocking. `git add` then the cached diff, or `git status --short --untracked-files=all` | Medium |
| C-003 | Integration hash in the header (Task 2, tasklist:55) can differ from the gate's commit (Task 6, :114) | Medium. State both hashes in Task 7 | Not raised | Medium. Re-read `git rev-parse origin/integration` in Task 7, fix header or say so | Medium |
| C-004 | Task 2 fixes "13 hashes" (tasklist:55, :60) while Task 1 allows the range to change (tasklist:39) | Not raised | Blocking (Decision). Build the table from the captured range; 13 is comparison only; spec permits an empty range | Note (R3-F6). Change to "the hashes in the captured range (13 expected)" | High |
| C-005 | Posting ban guard (Constraints, tasklist:21) | Medium. Only Task 3 has an acceptance bullet; add a no-posting-command check to Task 7 | Covered by Constraints; a prohibition need not be a task | Covered; no task posts | Low |
| C-006 | Pull request states read once in Task 1, used by Tasks 5 and 7 | Not raised | Not raised | Medium. Re-read the nine states before the Status line | Medium |
| C-007 | Task 6 step order: fetch and rebase before the PR 951 and 953 re-read (tasklist:114) | Not raised | Not raised | Medium. Order: `gh pr view`, `git fetch`, rebase, five commands | Medium |
| C-008 | Constraints command list omits `git fetch` and `git rev-parse` (tasklist:20, :35) | Note (R1-F5) | Not raised | Note (R3-F7) | Low |
| C-009 | Size of the pasted inventories in Task 4 against the 150-line budget (tasklist:78, :131) | Note (R1-F6) | Not raised | Not raised | Low |
| C-010 | Coverage matrix in the brief omits three requirement spans of source.md:30 | Not raised | Note (R2-F4); concerns the review brief, not the plan | Not raised | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Grade of the Task 2 "exactly 13" assertion | Silent | Blocking (Decision), tasklist:55 and :60 | Note, tasklist:39 and :60 | High |
| X-002 | R2-F1 to R2-F3 grade | n/a | Table label MEDIUM against the text "Blocking (Decision)" in the same row | n/a | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 2 | Worktree removal can leave every branch ref intact, so `git branch -a` equality is the wrong proxy for "no worktree changed" (source.md:15) | High |
| U-002 | 2 | The spec permits an empty shadow-runs range (source.md:22), so a fixed count of 13 can make Task 2 demand a false statement | High |
| U-003 | 3 | Nine chain pull request states go stale during the run; only 951 and 953 are re-read | Medium |
| U-004 | 1 | The posting ban has an acceptance bullet in one task only; the inventory paste may exceed the line budget | Low |
| U-005 | 3 | Task 6's rebase and `make lint` cannot delete or edit source (Makefile:48-50); the ban check was done end to end | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The record and the package are untracked when Task 7 runs, and staging happens outside the plan | All three recommend a staging step before the diff check (C-002) | The diff check is vacuous unless staging happens first | UNSTATED, promoted |
| A-002 | The seven tasks run inside a window short enough that captured state (pull requests, integration hash, branch refs) stays valid, or drift is acceptable | All three accept Task 1's one-time capture as the baseline (C-001, C-003, C-006) | A stale state invariant makes the record and the gate disagree | UNSTATED, promoted |
| A-003 | A criterion that cannot be passed as written is a plan defect, not executor discretion | All three grade the two unpassable checks Blocking | Decides whether the plan needs repair before running | STATED (all three cards), not promoted |

## Summary

- Total structural differences: 2
- Total content differences: 10
- Total contradictions: 2
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-004, X-001, U-001, U-002
- Similarity check: the cards agree on the two Blocking findings (C-001, C-002) and differ on the other eight content points, so the variants are not substantially identical and the debate runs.
