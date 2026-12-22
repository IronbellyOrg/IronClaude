# Merge Log

## Metadata

- Base: Variant 1 (reviewer-1-analyzer-sonnet), `variant-1-original.md`
- Executor: merge-executor
- Plan: `refactor-plan.md` (9 changes)
- Changes applied: 9 (1, 2, 3, 4, 5, 6, 7, 8, 9)
- Status: complete
- Timestamp: 2026-12-20T16:42:59Z
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/reflect/pre-issue1479Release-20261220160450/adversarial/merged-output.md`

## Row map (final)

| Final row | Source |
|---|---|
| 1, 2, 4, 7 | Base rows 1, 2, 4, 6 (original) |
| 3 | Base row 3 (modified: part (c) dropped) |
| 5 | Change 2 (Variant 2 row 4) |
| 6 | Change 1 (Variant 2 row 3, replaces base row 5) |
| 8 | Base row 7 (modified, Change 6) |
| 9 | Base row 8 (modified, Change 5) |
| 10 | Change 3 (Variant 2 row 2) |
| 11 | Change 7 |
| 12 | Change 8 |
| 13-21 | Change 9 (INV-002 to INV-009, then INV-016) |

## Change entries

### Change 1: Fold V1 row 5 into V2 row 3
- Status: applied
- Rows produced: 6
- Base row 5 (save-location only) replaced by the one-end-to-end-proof row, graded Blocking (Missing), with the commands/outputs `.dev/issues/1479/proof/` and the `./artifacts/` point. Added the debate's remark that Tasks 8-10 run while the script may still change (V2 advocate, C-002). Label MEDIUM kept from Variant 2.

### Change 2: Add V2 row 4 with the debate's addition
- Status: applied
- Rows produced: 5 (placed right after base row 4)
- Blocking (Decision). Includes both Part 3 PRECONDITION counts, Part 2's validated judge ruling, `shim writes refused: 0`, and the Tasks 8/9 "meets the step's expected result" contrast (plan lines 125, 136).

### Change 3: Add V2 row 2 as a Note
- Status: applied
- Rows produced: 10
- Note, label LOW. Added `design.md:77`, `:84` (from the debate) as the reason it is not blocking.

### Change 4: Drop base row 3(c)
- Status: applied
- Rows produced: 3 (modified), 21 (replacement evidence)
- Part (c) removed from row 3. The `test_release_testing_promote.py:448,469-477` citation moved out of row 3 into row 21 (Change 9, INV-016).

### Change 5: Downgrade base row 8 to Note with exact phrases
- Status: applied
- Rows produced: 9
- Now Note. Cites `test_release_testing_step_files.py:53`, `:55` and the two phrases "with no session, the row stays MISSING" and "never SKIP and never PASS". The base's third phrase ("parts 2 and 3 need an interactive session", cited `:61`) is not in the plan's wording and was left out.

### Change 6: Correct base row 7
- Status: applied
- Rows produced: 8
- Kept "no rule for a script defect found in Tasks 8-10" and "no `ready` before them"; dropped "does not say where `--version` comes from"; kept "how to obtain it is missing" (plan line 166 names the version).

### Change 7: Add the A5 SKIP vs never-SKIP contradiction
- Status: applied
- Rows produced: 11
- Blocking (Decision). Evidence: plan `:86`, `:143`, `design.md:93`, `XC-cross-cutting.md:236` (the plan's cites), plus `test_release_testing_step_files.py:55` and `refs/run.md:17` from the debate text. No source gave a severity label for this row; MEDIUM was taken from the label scale (`reflect-reviewer.md:71`).

### Change 8: Add INV-001
- Status: applied
- Rows produced: 12
- Blocking (Safety), label HIGH, evidence copied from the probe row. Notes section records that the debate ended BLOCKED_BY_INVARIANTS on this row.

### Change 9: Add MEDIUM invariant findings and INV-016
- Status: applied
- Rows produced: 13 (INV-002, Medium), 14 (INV-003, Blocking Decision), 15 (INV-004, Blocking Missing), 16 (INV-005, Blocking Decision), 17 (INV-006, Medium), 18 (INV-007, Blocking Decision), 19 (INV-008, Medium), 20 (INV-009, Medium), 21 (INV-016, Medium)
- Grades are the plan's. Labels are the probe's severity (INV-002 to INV-009 MEDIUM, INV-016 LOW). Category: Drift, except row 18, set to Regression because, like base row 3, it names existing tests that break (the plan gave no category).

## Adjustments the plan did not spell out

- Adherence summary "Fully adherent" list: the base listed Tasks 1, 2, 3, 7, 11. Row 18 faults Task 1 and row 10 faults Task 3, so the list is now Tasks 2, 7, 11 (3). This avoids a contradiction between the summary and the rows.
- Header field "Reviewer persona" and "Total deviations" updated to say the card is merged and to give the new count.
- The base's calibration note on its own row 5 / row 7 (YAML calibration block) is not carried: the merged card keeps only the card body shape the task asked for.
- Source comments are placed in one group before the table (one per row), so the table is not broken by comment lines.

## Not done (plan "Changes NOT Being Made")

- Variant 2's MEDIUM-for-all severity labelling: not adopted; grades are in each row's text.
- Variant 2 row 1 as a single row: not added (base rows 1 and 2 stay).
- INV-010 to INV-013 and INV-018 to INV-020: not rows; named in the Notes.

## Post-merge validation

- Heading structure: title (`#`), then `## Deviations`, `## Adherence summary`, `## Notes`, `## Correctness gaps (advisory, non-gating)`. One Deviations table, 21 rows numbered 1-21, no heading level skipped. Provenance header comments are lines 1-3.
- Grades: every "What diverged" cell starts with `Blocking (Decision):`, `Blocking (Missing):`, `Blocking (Safety):`, `Medium:` or `Note:`.
- Recount from the final rows: Blocking 12 (rows 1, 2, 3, 4, 5, 6, 11, 12, 14, 15, 16, 18; Decision 7, Missing 4, Safety 1), Medium 7 (rows 7, 8, 13, 17, 19, 20, 21), Note 2 (rows 9, 10). 12 + 7 + 2 = 21. Header, Adherence summary and this log agree. Category counts: Drift 19, Regression 2 (rows 3, 18).
- "Row N" references: the Adherence summary lists rows 1-21 by grade and every number resolves to an existing row; row 21's text refers to "row 3" and row 3 exists; the Notes refer to "row 12" and it exists. The provenance comments reference rows 1-21 only.
- Contradictions: the old base claim "Blocking: rows 1-5, header 4 blocking" is gone. The base header said "4 blocking" and the summary said "rows 1-5"; both now say 12. Row 8 no longer claims the `--version` source is missing. Rows 9 and 11 both cite "never SKIP and never PASS" without conflict. Row 3 no longer cites the promote test, which now appears only in row 21.
- Citations: copied from the variant cards, the debate transcript and the invariant probe; none invented. Short-form citations from the probe (`D05`, `D09`, `D14`, `proof/typing-2.txt`) are copied as written and were not re-opened.
- Not re-verified on disk: the line numbers in sources were not re-read in this merge (the executor applies the plan only).

## Summary

- Planned: 9
- Applied: 9
- Failed: 0
- Skipped: 0
- Final counts: Blocking 12, Medium 7, Note 2 (21 rows)
