# Merge Log

- Base: Variant 2 (`reviewer-cards/reviewer-2-card.md`)
- Other variant: Variant 1 (`reviewer-cards/reviewer-1-card.md`)
- Plan: `refactor-plan.md` (4 planned changes)
- Output: `merged-output.md`
- Merge date: 2026-12-08

## Changes Applied

| Change | Result |
|---|---|
| 1. V2 F1 + V2 F2 + V1 F1 into merged F1 (Blocking) | APPLIED. The merged claim says the human record after the padding stays in any tail, so case 2 cannot pass and case 1 reproduces R1 only on `tail_complete`; the fix gives the human-first order and drops the "or". |
| 2. V2 F3 plus A-002 into merged F2 (Medium) | APPLIED. 2 MiB is the lowest fallback; Task 6 stops as blocked if 2 MiB still exceeds the budget; Task 6 records transcript byte sizes. |
| 3. V2 F4 into merged F3 (Medium) | APPLIED, text unchanged. |
| 4. V2 F5, F6, F7, F8 and V1 F2 into merged F4, F5, F6 (Notes) | APPLIED. F5 groups the baseline, the unscanned-sources case and the cap-variable check. |

## Validation

| Check | Result |
|---|---|
| One card, one `verdict:` line | PASS (`verdict: FAIL`) |
| Grades: 1 Blocking, 2 Medium, 3 Note | PASS |
| Ids contiguous F1 to F6 | PASS |
| Verdict follows from grades | PASS |
| Each finding has id, grade, plan_ref, evidence, claim, fix | PASS |

## Summary

Planned 4, applied 4, failed 0, skipped 0. Deviation: the merge was written by the orchestrator directly (no merge-executor sub-agent) because the output is one short card; the content follows `refactor-plan.md` only.
