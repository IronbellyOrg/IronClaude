# Merge Log

## Metadata

- Base: `variant-2-original.md` (Variant 2, reviewer 2, qa persona, 13 findings)
- Plan: `refactor-plan.md` (8 planned changes)
- Executor: merge-executor
- Output: `merged-reflect-card.md`
- Changes applied: 8 of 8
- Status: Success (all post-merge checks passed)
- Timestamp: 2026-12-12

## Changes Applied

### Change #1: F1 merged with variant 1's F3 and F7
- Status: applied
- Before: F1 said the constraint contradicts Task 18, which deletes two stale files in the .claude mirror; verify-sync stays red if read literally.
- After: F1 says Task 18 runs make sync-dev and deletes stale copies, but no skill mirror exists here, so there is nothing to delete; name the exception and add "if present".
- Provenance: `<!-- Source: Base (original, modified) -->` entry for F1 in the comment block above the findings fence, citing Variant 1 F3 and F7, Change #1.
- Validation: line copied from the plan's fenced block; valid JSON, same id and position; claim length about 250.

### Change #2: F8 merged with variant 1's F1 and F2
- Status: applied
- Before: F8 listed Task 12 missing Task 7 and Task 13 listing only Task 11; "Harmless if run in numeric order".
- After: F8 adds that Task 13 also needs Task 12's tests, and says it is harmless because /sc:implement works in document order.
- Provenance: Base (original, modified), merged with Variant 1 F1 and F2, Change #2.
- Validation: valid JSON, same id and position; claim length about 226.

### Change #3: F10 reworded
- Status: applied
- Before: the git diff check "works only if HEAD sits at that ref's tip"; mentioned make lint.
- After: the check is right today (HEAD equals the ref) but the shared ref moves on any fetch; a merge-base form is stable; the branch is never named (INF-006).
- Provenance: Base (original, modified), reworded per Change #3.
- Validation: valid JSON, same id and position; claim length about 248.

### Change #4: F12 merged with variant 1's F6
- Status: applied
- Before: red-first checks name "git show HEAD: copies" and "a scratch copy" but the tests read fixed paths.
- After: adds that one planted string proves one of about 15 patterns; plant one hit per pattern (revert or add a string, then restore).
- Provenance: Base (original, modified), merged with Variant 1 F6, Change #4.
- Validation: valid JSON, same id and position; claim length about 270 (under 300, no shortening needed).

### Change #5: F13 relabelled
- Status: applied
- Before: category `missing-requirement`; claim said section 9's do-not-add list and 4.3 PR-body checks are not carried.
- After: category `other`; claim says coverage gap only, section 9 is "Cut or deferred" and carries no edit. Severity and grade unchanged (MINOR, not blocking).
- Provenance: Base (original, modified), category relabelled per Change #5.
- Validation: valid JSON, same id and position; claim length about 205.

### Change #6: add F14 and F15 after F13
- Status: applied
- Before: findings block ended at F13.
- After: F14 (MAJOR, no baseline test run before the edits) and F15 (MINOR, the "### Breaking:" heading form in Task 17) appended in that order.
- Provenance: Invariant probe INV-013 (F14) and INV-005 (F15), merged per Change #6.
- Validation: both lines valid JSON; claim lengths about 190 and 269.

### Change #7: Summary body replaced
- Status: applied
- Before: base summary (main weaknesses: the .claude constraint, two acceptance lists, one overstated coverage claim).
- After: the plan's summary text, with the debate outcome, the baseline-run gap, and the note that both reviewers ran on one model class.
- Provenance: `<!-- Source: Variant 1, Section Summary - merged per Change #7 -->` placed before the Summary body.
- Validation: text copied from the plan's fenced block.

### Change #8: Checks run bullets appended
- Status: applied
- Before: 8 base bullets.
- After: the 8 base bullets kept unchanged, followed by the plan's 5 new bullets (13 in total).
- Provenance: `<!-- Source: Base (original) -->` before the base bullets and `<!-- Source: Variant 1, Section Checks run ... - merged per Change #8 -->` before the new bullets.
- Validation: bullets copied from the plan's fenced block.

## Post-Merge Validation

| Check | Result | Evidence |
|---|---|---|
| (a) Fence label is exactly `findings-v2`; every line is valid JSON with id, severity, blocking, category, lens, claim, refs, citations | PASS | Fence opens at line 58 with `findings-v2` and closes at line 74. A regex check (Grep) matched all 15 lines against the full shape: id, severity (MAJOR or MINOR), `blocking:false`, category, lens, claim (escaped quotes allowed), refs array, citations array of objects with role, path, line_start, line_end. I also read each line for balanced braces and brackets. No comments or text inside the fence. |
| (b) Ids F1 to F15 in order, no gaps | PASS | Lines 59 to 73 hold F1, F2, ..., F15 in order. |
| (c) No claim longer than 300 characters | PASS | A regex check found no claim over 270 characters. Counted: F1 about 250, F8 about 226, F10 about 248, F12 about 270, F13 about 205, F14 about 190, F15 about 269. No claim was shortened. |
| (d) `## Findings block` present exactly once | PASS | One match, line 38. |
| (e) Structure Summary, Checks run, Findings block | PASS | `## Summary` line 11, `## Checks run` line 17, `## Findings block` line 38. |
| Untouched base findings F2 to F7, F9, F11 | PASS | Copied from the base lines without change. |
| `reviewer_model_self_report` line after the fence | PASS | Kept as in the base. |
| Header lines | PASS | Four header lines set as instructed; comment line updated; provenance comments (Provenance, Base, Merge date) added after it. |
| No en or em dashes in new text | PASS | Grep for those characters found none. |

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 8 | 8 | 0 | 0 |

No claim needed shortening. No plan text was changed. Rollback for any change: restore the base finding line from `variant-2-original.md`.
