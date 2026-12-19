# Merge Log

## Metadata
- Base: variant 1 (reviewer-1, analyzer)
- Executor: orchestrator, inline (no merge-executor agent spawned)
- Timestamp: 2026-11-30T21:09:00Z
- Status: complete

## Changes Applied
| Change | Status | Note |
|---|---|---|
| 1 base list | applied | rows MF-03 to MF-08, MF-14 to MF-18 |
| 2 add R2 F2, F3 | applied | MF-01, MF-02 |
| 3 add R2 F1, F4, F6 | applied | MF-10, MF-11, MF-12 |
| 4 merge F7 with F5 | applied | MF-09 |
| 5 carry D1, D6 | applied | MF-13, MF-20 |
| 6 probe follow-ups | applied | footnote under the table |

## Post-Merge Validation
- Structure: one table, 20 rows, ids MF-01 to MF-20 contiguous. Pass.
- References: every plan line cited in the cards. Not re-read in this step; the calibrators re-read them.
- New contradictions introduced: none.

## Summary
Planned 6, applied 6, failed 0, skipped 0.
