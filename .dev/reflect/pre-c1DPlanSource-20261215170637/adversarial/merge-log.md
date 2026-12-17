# Merge Log

## Metadata

- Base: Variant 1 (sonnet:analyzer)
- Executor: the orchestrating session (no `merge-executor` agent was spawned; recorded as a deviation: the merge is a short synthesis of two cards and the debate files, and the debate itself ran in this session)
- Changes applied: 7 of 7 planned (`refactor-plan.md`)
- Status: success
- Timestamp: 2026-12-15T17:50:00Z

## Changes Applied

1. M1 merged from both cards' F1: applied; provenance: Variant 1 F1 and Variant 2 F1.
2. M2 merged from Variant 1 F3, Variant 2 F2, INV-012, INV-015: applied.
3. M3 merged from Variant 1 F2, INV-006, INV-007, INV-021: applied.
4. M4 to M7 added from the fault-finder (INV-001, INV-020, INV-014, INV-018): applied.
5. Notes N1 to N6 written; Variant 1 F4 kept as N1: applied.
6. Variant 1 F5 and Variant 2 F3 (as Blocking) dropped, listed under "Dropped findings": applied.
7. Base line numbers corrected in "Checked and found true": applied.

## Post-Merge Validation

- Structural integrity: heading levels H1, H2 only; one table of findings. Pass.
- Internal references: every finding id M1 to M7 and N1 to N6 appears in the table once, and the findings-v2 block lists F1 to F7 for M1 to M7 in order. Pass.
- Contradiction re-scan: M3 says the wording "nothing written" is false, and the Notes say N6 (row 873 "nothing is sent") is not a defect; the two are about different lines (page 499 against page 873) and do not contradict. Pass.
- Plan line numbers cited in the table were re-read from the plan file by the orchestrator (lines 46 to 130). Pass.

## Summary

Planned 7, applied 7, failed 0, skipped 0. Scoring layers not run: see `base-selection.md` (compact selection).
