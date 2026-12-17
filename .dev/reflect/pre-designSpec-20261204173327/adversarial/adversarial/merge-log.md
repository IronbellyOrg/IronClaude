# Merge Log

## Metadata

- Base: Variant 1 (`variant-1-original.md`, card 1, opus alias, analyzer lens)
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (8 planned changes, PC-1 to PC-8)
- Changes applied: 8 of 8
- Status: complete, no change skipped or failed
- Merged artifact: `merged-output.md` (same folder)
- Time (UTC): 2026-12-04T17:56:49Z (artifact written; log written a few minutes later)

## Changes Applied

### PC-1: Task 11 finding as B-1

- Status: applied
- Before: R1-1, Blocking, with three fix options and the reference "T1 card F2"; QA-01 separate with an `[INFERRED, not executed]` tag.
- After: B-1 carries R1-1's mechanism, QA-01's extra evidence lines, the probe's four passages to rewrite (TASK:158, :139, :236-238, :23), and "rebuild right after Task 6" as the primary repair; the inferred tag is kept only for the failing run itself, and dropped for the mechanism verified by reading.
- Provenance tag: Base (original, modified); QA-01, INV-002, round 2 repairs.

### PC-2: Task 3 finding as B-2

- Status: applied
- Before: not in the base; QA-02 in card 2 (T-22 only).
- After: B-2 added as Blocking, widened with the two T-21 cases (6 and 4.5), and with the fail-before list (T-20; T-21 cases 5.079722, 6.736667, 4.285, 2.005) and pass-both list (T-22; T-21 cases 6 and 4.5).
- Provenance tag: Variant 2 incorporated per Change #2, widened per Advocate 1 and round 2.

### PC-3: Task 1 finding as B-3

- Status: applied
- Before: not in either card; probe INV-001.
- After: B-3 added as Blocking: T-02, T-03, T-05 and T-06 already pass before the change, T-09 fails only for a missing name; repair: state per test whether it fails before and why.
- Provenance tag: Variant 2 / probe incorporated per Change #3.

### PC-4: Artifacts path as M-1

- Status: applied
- Before: R1-2, Medium.
- After: M-1, Medium, same claim and citations (plus `:238` and `:274` from Advocate 1), repair: write the package path explicitly.
- Provenance tag: Base (original).

### PC-5: Notes N-1 to N-3

- Status: applied
- Before: R1-3, R1-4, R1-5 as Notes.
- After: N-1, N-2, N-3 with claim, evidence and consequence unchanged; short repair cells added from the implied fix.
- Provenance tag: Base (original).

### PC-6: Notes N-4 and N-5

- Status: applied
- Before: QA-03 in card 2; the Task 6 grep that cannot fail only as a note inside probe INV-006.
- After: N-4 (QA-03) and N-5 (INV-006 note) as Notes; neither has a source repair, and the rows say so.
- Provenance tag: Variant 2 incorporated per Change #6; Variant 2 / probe incorporated per Change #6.

### PC-7: Verdict

- Status: applied
- Before: "FAIL: one blocking finding" (card 1).
- After: FAIL with three Blocking findings, one Medium, five Notes, with a one-line summary of each Blocking finding.
- Provenance tag: Base (original, modified), under the Verdict heading.

### PC-8: Unresolvable reference

- Status: applied
- Before: "T1 card F2 suggests this" and "the same red window as T1 F2, but T1 F2 did not name a task".
- After: B-1's claim says Task 6 already expects the shipped-table tests to stay red until Task 13, but only for `tests/estimate/test_estimate_table.py -k shipped` and not for Task 11's record test (diff-analysis X-001); the parenthetical was removed.
- Provenance tag: Base (original, modified).

## Post-Merge Validation

- Structure: pass. Headings present in order: `## Verdict`, `## Findings`, `## Checked and clean`, `## Merge notes`. Provenance header is three HTML comments. Last line is the `reviewer_model_self_report` line as specified. Each finding has a `<!-- Source: ... -->` tag directly before its table. Each finding is its own table because an HTML comment between rows would split a single table.
- References: pass. All nine finding ids (B-1, B-2, B-3, M-1, N-1 to N-5) map to a row in a source file (R1-1/QA-01, QA-02, INV-001, R1-2, R1-3, R1-4, R1-5, QA-03, INV-006 note). Every file:line citation was copied from the source card, advocate or probe; the probe's `TASK:` and `LK:` short forms were kept and defined in a key at the top. I re-read the plan only through the sources and did not open it, so no cited line was re-checked against the plan itself.
- Contradictions: none introduced. The only open disagreement is Advocate 2's remark that card 1 overstates how exclusively Task 11 is exposed; it is recorded under Merge notes and does not change a grade. A scan found no em dashes or en dashes.
- Additions beyond a source: the repair cells of N-1 to N-3 (restating what the claim implies) and the explicit package path in M-1's repair. Both are marked in the Merge notes or follow the plan's PC-4 wording; no finding was added.

## Summary

- Planned: 8
- Applied: 8
- Failed or skipped: 0
- Findings in merged card: 9 (Blocking 3, Medium 1, Note 5)
- Not delivered (harness truncation, not a merge failure): card 1 "Check" section and self-report; card 2 end of "Checked and clean" and self-report; the end of Round 1 Advocate 1.
- Unresolved: INV-001 (B-3) was not debated; INV-002 was only partly debated.
