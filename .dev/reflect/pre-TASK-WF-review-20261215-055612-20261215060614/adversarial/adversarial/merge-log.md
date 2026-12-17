# Merge Execution Log

## Metadata

- Base: Variant 1 (sonnet:analyzer)
- Non-base: Variant 2 (haiku:qa)
- Executor: merge-executor agent
- Refactoring plan: `adversarial/refactor-plan.md` (13 planned changes, approved automatically at 2026-12-15T06:46:51Z)
- Merged artifact: `merged-verdict.md` (one directory above this log)
- Changes applied: 13 of 13
- Status: Success
- Timestamp: 2026-12-15T06:47:24Z

## Changes Applied

### Change 1: Output form and merge notes (restructure)
- Status: Applied
- Source: caller's instruction and the debate record
- Target: whole merged document, built to the plan's skeleton: provenance header, title, `## Verdict`, `## Merged Findings`, `## Rejected Findings`, `## What the Merge Changed from the Cards`
- Before: no merged artifact existed
- After: `merged-verdict.md` has the three header comments (merge date taken from the system clock, 2026-12-15T06:47:24Z), the title, the Verdict lines (7 bullets, copied verbatim), and the 7 bullets of Change 1 under `## What the Merge Changed from the Cards`
- Provenance tag: section-level comments at the top of the Verdict section and of the changes section
- Validation: PASS. Counts in the Verdict (Blocking 4, Medium 3, Note 2, Rejected 2) match the debate transcript's "Finding Grades After Debate" table; convergence 19 of 19 matches "Convergence Assessment".

### Change 2: Row M1 (base, preserved)
- Status: Applied
- Source: Variant 1, F1
- Target: Merged Findings, row M1
- Before: no row
- After: row M1 with all 7 cells copied from the plan
- Provenance tag: Variant 1 (sonnet:analyzer), F1 -> M1, Change #2, preserved-exact
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.88) matches `variant-1-original.md` findings block and calibration block.

### Change 3: Row M2 (base, modified per debate)
- Status: Applied
- Source: Variant 1, F2
- Target: Merged Findings, row M2
- Before: no row
- After: row M2 with all 7 cells copied from the plan. The two places where a cell contains a pipe in code (the Claim cell and the Repair cell, text `\| Behind base branch`) are escaped as `\|` so the table stays valid; no other change.
- Provenance tag: Variant 1 (sonnet:analyzer), F2 -> M2, Change #3, modified
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.87) matches the card.

### Change 4: Row M3 (from Variant 2)
- Status: Applied
- Source: Variant 2, F1
- Target: Merged Findings, row M3
- Before: no row
- After: row M3 with all 7 cells copied from the plan. The plan's label "Repair (either one):" is a label plus text; the words "(either one):" are kept at the start of the Repair cell so no word of the plan is lost.
- Provenance tag: Variant 2 (haiku:qa), F1 -> M3, Change #4, preserved-exact (incorporated)
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.90) matches the card.

### Change 5: Row M4 (from Variant 2, modified per debate)
- Status: Applied
- Source: Variant 2, F2
- Target: Merged Findings, row M4
- Before: no row
- After: row M4 with all 7 cells copied from the plan; scope is Tasks 4, 11 and 12, with Tasks 6 and 7 named only as keeping their own proof
- Provenance tag: Variant 2 (haiku:qa), F2 -> M4, Change #5, modified
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.85) matches the card. Scope checked against the debate transcript's V2-F2 ruling ("Blocking (Tasks 4, 11, 12)").

### Change 6: Row M5 (base, preserved)
- Status: Applied
- Source: Variant 1, F3
- Target: Merged Findings, row M5
- Before: no row
- After: row M5 with all 7 cells copied from the plan
- Provenance tag: Variant 1 (sonnet:analyzer), F3 -> M5, Change #6, preserved-exact
- Validation: PASS. Source ids cell (MAJOR, non-blocking, 0.80) matches the card.

### Change 7: Row M6 (from Variant 2, modified per debate)
- Status: Applied
- Source: Variant 2, F4
- Target: Merged Findings, row M6
- Before: no row
- After: row M6 with all 7 cells copied from the plan
- Provenance tag: Variant 2 (haiku:qa), F4 -> M6, Change #7, modified
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.75) matches the card; the card's blocking flag is kept in the Source ids cell while the final grade is Medium, as the plan says.

### Change 8: Row M7 (base, modified per debate)
- Status: Applied
- Source: Variant 1, F4
- Target: Merged Findings, row M7
- Before: no row
- After: row M7 with all 7 cells copied from the plan
- Provenance tag: Variant 1 (sonnet:analyzer), F4 -> M7, Change #8, modified
- Validation: PASS. Source ids cell (MINOR, non-blocking, 0.70) matches the card.

### Change 9: Row M8 (base, preserved)
- Status: Applied
- Source: Variant 1, F5
- Target: Merged Findings, row M8
- Before: no row
- After: row M8 with all 7 cells copied from the plan
- Provenance tag: Variant 1 (sonnet:analyzer), F5 -> M8, Change #9, preserved-exact. The plan's Change 9 has no Rationale line, so the decision basis names debate C-007 from the Source line.
- Validation: PASS. Source ids cell (MINOR, non-blocking, 0.85) matches the card.

### Change 10: Row M9 (base, modified per debate)
- Status: Applied
- Source: Variant 1, F6 (count half only)
- Target: Merged Findings, row M9
- Before: no row
- After: row M9 with all 7 cells copied from the plan; only the count half of F6 is carried
- Provenance tag: Variant 1 (sonnet:analyzer), F6 (count half only) -> M9, Change #10, modified. The plan's Change 10 has no Rationale line, so the decision basis names debate C-008 from the Source line.
- Validation: PASS. Source ids cell (MINOR, non-blocking, 0.75) matches the card.

### Change 11: Row M10 (from Variant 2, rejected)
- Status: Applied
- Source: Variant 2, F3
- Target: Merged Findings, row M10
- Before: no row
- After: row M10 with all 7 cells copied from the plan
- Provenance tag: Variant 2 (haiku:qa), F3 -> M10, Change #11, preserved-exact (incorporated). The plan's Change 11 has no Rationale line, so the decision basis names debate C-004 and X-001 from the Source line.
- Validation: PASS. Source ids cell (MAJOR, blocking, 0.80) matches the card.

### Change 12: Row M11 (from Variant 2, rejected)
- Status: Applied
- Source: Variant 2, F5
- Target: Merged Findings, row M11
- Before: no row
- After: row M11 with all 7 cells copied from the plan
- Provenance tag: Variant 2 (haiku:qa), F5 -> M11, Change #12, preserved-exact (incorporated). The plan's Change 12 has no Rationale line, so the decision basis names debate C-009 from the Source line.
- Validation: PASS. Source ids cell (MAJOR, non-blocking, 0.45) matches the card.

### Change 13: Rejected Findings list (insert)
- Status: Applied
- Source: debate transcript "Finding Grades After Debate" and base-selection.md (Correctness 1 of Variant 1), as copied in the plan
- Target: `## Rejected Findings`
- Before: no section content
- After: 2 rejected-finding bullets (reviewer-2:F3 and reviewer-2:F5) plus the bullet "Rejected parts of findings that are otherwise kept" with its 5 sub-bullets, copied verbatim
- Provenance tag: section-level comment at the top of the section naming Change 13
- Validation: PASS. Every M id named in the list (M2, M4, M6, M10, M11) exists as a row.

## Post-Merge Validation

### Structural Integrity: PASS
- Headings in order: H1 title, then `## Verdict`, `## Merged Findings`, `## Rejected Findings`, `## What the Merge Changed from the Cards`. No skipped levels.
- The findings table has 7 columns in the plan's order and 11 rows, M1 to M11 in order, each row with 7 cells (the two escaped pipes in M2 do not add cells).
- The provenance header has three HTML comments before the title. There is one row-level provenance comment per row (11) in a block directly above the table, plus one section-level comment at the top of each of the four sections.
- No stub marker (`TODO`) remains in `merged-verdict.md` (search returned no match).
- No em dash or en dash appears in `merged-verdict.md` (search returned no match).

### Internal References: PASS
- The Verdict names M1, M2, M3, M4 as the Blocking rows; rows M1 to M4 are graded Blocking.
- The Rejected Findings list names M2, M4, M6, M10, M11; each exists as a row.
- The notes name `adversarial/invariant-probe.md` (exists in the run folder; it holds INV-001 to INV-012, which is the 12 items the plan names).
- The plan, spec and brief paths in the Verdict are copied from the plan; the executor did not open them (they are inputs to the reviewed run, not to this merge).

### Contradiction Re-Scan: PASS
- Grade counts: the table has Blocking x4 (M1 to M4), Medium x3 (M5, M6, M7), Note x2 (M8, M9), Rejected x2 (M10, M11); the Verdict line says the same.
- Grades match the debate transcript's "Finding Grades After Debate" table row by row (V1-F1 to F6 and V2-F1 to F5).
- Convergence in the Verdict (1.00, 19 of 19, round 1 15 of 19) matches the transcript's "Convergence Assessment" (19 of 19, 100%, threshold 80%, CONVERGED).
- M4 covers Tasks 4, 11, 12 only and the Rejected list says Tasks 6 and 7 cannot be blocked on the same finding; the two agree.
- M6 is graded Medium while its Source ids cell keeps the card's blocking flag; this is the plan's stated treatment (the card flag is an anchor, the final grade is the ruling), not a contradiction.

### Threshold preservation check: PASS
| Anchor in the plan's table | Value | Present in the merged verdict |
|---|---|---|
| Variant 1 calibration F1 to F6 | 0.88, 0.87, 0.80, 0.70, 0.85, 0.75 | Yes, in the Source ids cells of M1, M2, M5, M7, M8, M9 |
| Variant 2 calibration F1 to F5 | 0.90, 0.85, 0.80, 0.75, 0.45 | Yes, in the Source ids cells of M3, M4, M10, M6, M11 |
| Card severity and blocking flag | as in each findings-v2 record | Yes, in the Source ids cells; checked against both card files |
| Card calibrated_confidence | Variant 1 0.87; Variant 2 0.75 | Not carried, as the plan marks it (a card-level number, not a finding value) |
| Convergence | 1.00 (19 of 19); Round 1 0.789 (15 of 19) as 15 of 19; threshold 0.80 | Yes, in the Verdict section (the Round 1 fraction 15 of 19 and the threshold 0.80 are written; the decimal 0.789 appears only in the plan's table and is not in the Verdict skeleton text) |
| Counts by grade | Blocking 4, Medium 3, Note 2, Rejected 2 | Yes, in the Verdict section |
| Plan line numbers and file:line citations | as written in Changes 2 to 13 | Yes, copied character for character |

### Dropped-anchor audit: PASS
- Variant 1 ids F1 to F6: F1 in M1, F2 in M2, F3 in M5, F4 in M7, F5 in M8, F6 in M9 (count half only; the other half is listed under Rejected parts).
- Variant 2 ids F1 to F5: F1 in M3, F2 in M4, F3 in M10, F4 in M6, F5 in M11.
- All 11 ids appear in a Source ids cell. No anchor is dropped.

### Deviations from the plan text, for the record
- Two pipes inside code in the M2 Claim and Repair cells are written `\|` (as the caller instructed).
- Row-level provenance comments for Changes 9 to 12 cite the debate ids from the Source lines because the plan gives those changes no Rationale line.
- The "Round 1 0.789" decimal is in the plan's anchor table, but the plan's Verdict skeleton line reads "Round 1 was 15 of 19"; the Verdict was built from the skeleton line, as the Overview requires. This is noted so the orchestrator can add the decimal if wanted.

## Summary

- Planned: 13
- Applied: 13
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
