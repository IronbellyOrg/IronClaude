# Merge Log

## Metadata
- Base variant: V1 (reviewer 1 card, analyzer), `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/adversarial/adversarial/variant-1-original.md`
- Other variant: V2 (`variant-2-original.md`, same folder)
- Refactoring plan: `refactor-plan.md` (same folder), 9 planned changes
- Executor: merge-executor
- Output: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/adversarial/merged-output.md`
- Changes applied: 9 of 9
- Status: Success (all validation checks passed, no fix needed)
- Timestamp: 2026-12-22

## Changes Applied

### Change 1: verdict line
- Status: Applied
- Before: base card V1 had no verdict word. After: first line `verdict: FAIL` (3 blocking findings).
- Provenance: `<!-- Source: Variant V2 opening verdict line, merged per Change #1 -->`
- Validation: `grep -c 'verdict: FAIL'` returns 1, and it is line 1.

### Change 2: MF-1
- Status: Applied
- Before: V1 F1 (four tests, no gate-timing move). After: MF-1 with five tests (budget test added), insertion-only repair, per-list rows, gate moved after Task 17; corrected plan lines 24, 240, 243, 253, 258.
- Provenance: Base (original, modified), V1 F1 plus V2 F1, advocate budget-test finding, probe INV-002.
- Validation: severity BLOCKING, blocking true, 13 citations; wording tightened only; no fact changed.

### Change 3: MF-2
- Status: Applied
- Before: V1 F2 with wrong plan lines (76, 97). After: MF-2 with repair options, count sites (PLAN:40, 66, 67, 196, 309; PLAN:53 unchanged), in-memory call undefined, corrected ranges.
- Provenance: Base (original, modified), V1 F2 plus probe INV-005, INV-006.
- Validation: severity BLOCKING, 7 citations.

### Change 4: MF-3
- Status: Applied
- Before: not in either card. After: MF-3 (worker-contract pins), marked verified by static reading, not run; listed under Unaddressed invariants as INV-004.
- Provenance: invariant probe INV-004.
- Validation: severity BLOCKING, 11 citations. Risk noted by the plan (Medium, not run) is stated in the claim and in "Not verified".

### Change 5: MF-4
- Status: Applied
- Before: V2 F2 (Task 12 only, label MAJOR non-blocking). After: MF-4, Task 12 and Task 13 dependency lists, severity MEDIUM.
- Provenance: Variant V2 F2 plus V2 advocate extension.
- Validation: blocking false, 6 citations.

### Change 6: MF-5
- Status: Applied
- Before: V2 F3 said Tasks 16-17 carry the requirement. After: MF-5 states the case-insensitive Project option clause is missing from PLAN:240 (the V2 "carried" claim is false for this item), with the INV-003 refinement.
- Provenance: Variant V2 F3 (corrected) plus probe INV-003.
- Validation: severity MEDIUM, blocking false, 5 citations.

### Change 7: MF-6
- Status: Applied
- Before: not in either card. After: MF-6 (call count timing at Task 16).
- Provenance: V2 advocate Round 2 plus probe INV-007.
- Validation: severity MEDIUM, 5 citations.

### Change 8: MF-7, MF-8, MF-9
- Status: Applied
- Before: V2 F3 matrix half, V1 F3, probe items. After: three Notes (MF-7 matrix rows, MF-8 line range one wide, MF-9 two unspecified Task 16 behaviours).
- Provenance: V2 F3 (matrix half), V1 F3, probe INV-008 and INV-009.
- Validation: severity NOTE, blocking false; 3, 2 and 4 citations.

### Change 9: provenance table, withdrawn list, deviation words
- Status: Applied
- After: "Provenance" table (one row per MF plus the verdict line and V1 F4), "Rejected and withdrawn findings" (V1 F4 plus items not made), deviation word per finding (Drift for MF-1, MF-2, MF-5; none for MF-3, MF-4, MF-6; "not classified (Note)" for MF-7 to MF-9, since the plan gives no word for Notes).
- Provenance: debate transcript and V2 labels.
- Validation: all 9 MF ids present in the table.

## Post-Merge Validation

### Structural integrity
- Heading levels: one H1, then H2 sections in order (What was checked and found true, Merged findings, Rejected and withdrawn findings, Not verified, Unaddressed invariants, Findings block, Provenance, Blind calibration); no gaps, no H3 skips.
- The `findings-v2` block extracts and parses: 9 objects (`jq -c .` succeeded on every line).
- No TODO placeholder remains in the card.
- Calibration blocks: a diff of the two `calibration:` blocks against the cards printed no difference.

### Internal references
- Every id MF-1 to MF-9 appears once in the Provenance table and once in the findings-v2 block, and in the prose list.
- Counts hold: blocking 3 (MF-1, MF-2, MF-3), medium 3 (MF-4, MF-5, MF-6), note 3 (MF-7, MF-8, MF-9).
- Exactly one `verdict: FAIL` line.
- No reviewer model name appears in the card (grep for the model, vendor and alias names printed none; the copied calibration blocks contain none).

### Contradiction re-scan
- Verdict line (FAIL) agrees with the 3 blocking findings in the prose and the block.
- Prose "Blocking: yes/no" flags and block `blocking` values agree for all 9 findings.
- Severity words in prose (BLOCKING, MEDIUM, NOTE) match the block.
- No new contradiction found. One scope choice, with no effect on facts: no verbatim quotes are included in the block, because none was re-checked against the file by this merge; citations carry path and lines only.

## Summary
- Planned: 9 changes
- Applied: 9
- Failed: 0
- Skipped: 0
- Items not applied: none
