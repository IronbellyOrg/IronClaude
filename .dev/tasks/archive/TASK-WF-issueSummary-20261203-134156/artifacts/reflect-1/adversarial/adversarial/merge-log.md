# Merge Log

Base: variant 3. Incorporated: variants 1 and 2. Output: merged-verdict.md.

## Applied changes

### Change 1 - status: applied
- Before: C-002 (base finding 10) was a Note: "Task 1's hunk list leaves out line 199."
- After: C-002 is Blocking (Decision), claim from variant 1 finding 2 and variant 2 finding 2; evidence plan:31,36; WORKER-CONTRACT.md:199; source.md:25.
- Source: variant 1 finding 2, variant 2 finding 2.

### Change 2 - status: applied
- Before: no row for the "live" wording of Task 6.
- After: C-006 Medium added (variant 1 finding 6), evidence kept as given.

### Change 3 - status: applied
- Before: no row for the cause classes at :201.
- After: C-007 Medium added (variant 1 finding 7).

### Change 4 - status: applied
- Before: no row for Constraints versus test edits.
- After: C-010 Medium added (variant 2 finding 3), with the dissent that variant 2 graded it Blocking and the plan-template reason.

### Change 5 - status: applied
- Before: C-004 Medium (base finding 6) without dissent.
- After: C-004 stays Medium; dissent added that variants 1 and 2 graded it Blocking (Missing). The same dissent sentence was added to C-003 for variant 1, because the diff-analysis and debate record that grade split; this is not a plan item, flagged here for the orchestrator.

### Change 6 - status: applied
- Before: Notes were C-012 and C-013 (and the replaced C-002).
- After: C-014, C-015 (variant 1 findings 9, 8) and C-016 (variant 2 finding 4) added.

### Change 7 - status: applied
- Before: no shared-assumptions section.
- After: "Shared assumptions" section with A-001 and A-002 as QUALIFY, wording from diff-analysis.md and debate-transcript.md.

### Change 8 - status: applied
- Before: base verdict "FAIL with three blocking findings."
- After: "FAIL. Four Blocking findings (C-001, C-002, C-008, C-009), seven Medium, five Note." plus count line `blocking=4 medium=7 note=5`.

## Post-merge validation

- Heading structure: one H1, H2 sections "Shared assumptions" and "Verdict"; no level skips. The findings table has 16 rows, C-001 to C-016, in order.
- Internal references: C-001 fix refers to line 188 (a source line, unchanged); A-002 refers to C-001, which exists; the verdict lists C-001, C-002, C-008, C-009, which are the four Blocking rows. Grades match the required final set (Blocking 4, Medium C-003 to C-007, C-010, C-011 = 7, Note C-012 to C-016 = 5).
- Citations: every file:line citation copied verbatim from the source cards; C-002 evidence combines variant 1/2 evidence (source.md:25 from variant 2). No claims invented.
- Contradictions: none new. C-002 now Blocking, so the base's "three blocking findings" verdict was replaced consistently. The "Sound (checked)" list of the base card was not carried over (the plan does not list it); this is an omission, not a contradiction.
- Provenance: document header names Base: Variant 3; each row and section has a Source comment.

## Summary

Planned 8 changes, applied 8, skipped 0. One addition outside the plan wording: the variant 1 dissent sentence on C-003 (from the debate record).
