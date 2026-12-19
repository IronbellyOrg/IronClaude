# Merge Log

## Metadata
- Base: Variant C (reviewer-3 card, `adversarial/variant-3-original.md`)
- Executor: merge-executor
- Plan: `adversarial/refactor-plan.md` (12 changes)
- Changes applied: 12 of 12 (0 skipped)
- Status: complete; 2 plan cross-reference errors corrected, 2 plan statements left open and 2 choices reported under Contradictions
- Merge timestamp: 2026-12-17T21:42:18Z
- Output: `adversarial/merged-output.md`

## Changes Applied

| # | Change | Status | Provenance tag |
|---|---|---|---|
| 1 | Add M-2, no task creates the `asks repair` command | applied | Variant A, F2, merged per Change #1 |
| 2 | Replace R3-1 fix with the merged registration rule (M-1) | applied | Base (original, modified): R3-1 fix replaced per Change #2, with Variant A F1 and probe INV-001, INV-002 |
| 3 | Add M-3, Task 15 has no time check and no `mirror_pending` | applied | Variant A, F3, and Variant B, INF-065, merged per Change #3, with probe INV-006, INV-015 |
| 4 | Keep R3-4 and extend it to every synchronization gate (M-4) | applied | Base (original, modified): R3-4 fix extended per Change #4, with Variant B ACCEPTANCE-01 and probe INV-008 |
| 5 | Replace R3-2 fix with the Round 3 retire fix (M-5) | applied | Base (original, modified): R3-2 fix replaced per Change #5, with probe INV-002, INV-003, INV-004 |
| 6 | Add M-6, Task 20 answer under unrelated ledger damage | applied | Variant B, INF-091, merged per Change #6, with probe INV-017 |
| 7 | Add M-7, test-isolation rule | applied | Variant B, INF-099, merged per Change #7, with probe INV-007 |
| 8 | Add M-8, `asks answer` transcript check | applied | Round 2.5 probe INV-005, merged per Change #8 |
| 9 | M-9 (R3-3 to Medium), insert M-10 and M-11 | applied | M-9 Base (original, modified); M-10 Variant B INF-098; M-11 Variant B ACCEPTANCE-02, merged per Change #9 |
| 10 | Record the six NOTE findings N-1 to N-6 | applied | N-1 to N-3 Base (original, modified) (grade Medium to Note); N-4 Base (original) (already Note); N-5 probe INV-011; N-6 probe INV-014, merged per Change #10 |
| 11 | Rejected list: X-003, X-004, A-001, INV-012 | applied | Section `## Rejected` of the merged output |
| 12 | Form-only points S-001, S-002 | applied (adapted) | Section `## Rejected` of the merged output; see Contradictions below |

## Post-Merge Validation

### Structural
- PASS: headings have no gaps: M-1 to M-11 then N-1 to N-6, under `## Summary`, `## Merged findings`, `## Rejected`, `## Counts`.
- PASS: all 17 findings carry the eight bullet fields (136 field lines = 17 x 8), and one `<!-- Source: ... -->` comment each (17).
- PASS: grade counts match the subsections: Blocking 8 (M-1 to M-8; M-1 and M-5 Decision, the rest Missing), Medium 3 (M-9 to M-11), Note 6 (N-1 to N-6); label_high 0.
- PASS: the three leading HTML comments are present; the merge date is the real `date -u` output.
- PASS: no TODO, TBD or placeholder text; no model names (the only `.claude` hits are repository paths and the `~/.claude/skills/...` path).

### References
- PASS: internal cross-references resolve: M-1 to M-2 and M-5, M-4 to M-10, M-5 to M-1, M-10 to M-4.
- PASS: every citation is copied from a source card, probe row or advocate closure; no line number was added that no source file gave. Full plan path used for plan lines, full path for `source.md` and the requirements file.
- NOTE: citations were not re-read against the live files by this executor, as the task limits sources to the listed files.

### Contradictions
- RESOLVED: Change #2 text says `retire-copy (change #6)`; change #6 is the Task 20 damage finding and retire-copy is change #5. The output reads `retire-copy` (M-5).
- RESOLVED: Change #4 text says "every package gate of change #10"; the per-package gate is change #9 (M-10), change #10 is the Notes. The output reads M-10.
- OPEN, copied verbatim: Change #5 says the design note amends source.md:96 "from four to five new subcommands (six with `repair`, eight names in total)". source.md:96 already lists four including `repair`, so five includes it and the "six" does not match the eight-name list. The fix pass should read the sentence as five new subcommands, eight names.
- OPEN: Change #11 says all three advocates voted REJECT on A-001 in Round 2; `rounds/convergence-round-2.md` shows NOTE, REJECT, REJECT (result REJECT). The Rejected line states only the result.
- CHOICE: Change #8 gives the grade only as BLOCKING; the merged card has Blocking (Missing) for M-8, because the finding is a missing check. Change it to (Decision) if the owner prefers.
- CHOICE: Change #12 puts S-001 and S-002 in "the merged card's header note"; the required structure has no header note, so they are recorded as one line each under `## Rejected`.
- NOTE: for N-5 the plan says Round 2 and 3 graded NOTE; advocate B graded INV-011 MEDIUM in Round 3. The Evidence records that dissent; the grade stays Note per the plan.
- NOTE: the base fix for R3-5 added Tasks 8 and 10 to Task 20; the plan says Task 8 only. The plan text is used.

## Summary
- 12 of 12 planned changes applied; 17 findings (8 Blocking, 3 Medium, 6 Note, label_high 0) and 6 rejected or form-only points.
- Structural, reference and TODO checks pass. Two plan cross-reference errors were corrected to their evident targets; two plan statements (the "six with `repair`" count, the A-001 vote count) remain open for the orchestrator.
