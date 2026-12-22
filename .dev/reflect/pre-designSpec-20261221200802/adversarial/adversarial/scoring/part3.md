
## Position-Bias Mitigation

Two independent evaluators scored every criterion for both cards: pass 1 in input order (variant 1, variant 2), pass 2 in reverse. They disagreed on 7 criterion-card pairs (variant 1: COMP-3, CORR-1, STR-5, RISK-3, INV-4; variant 2: COMP-1, INV-1). Each was re-evaluated with both passes' evidence side by side (reconciliation rows in `scoring-record.json`). Outcome: verdicts changed from pass 1 for variant 1 CORR-1 and INV-4 and for variant 2 COMP-1 and INV-1 (4 changes); COMP-3, STR-5 and RISK-3 for variant 1 stayed MET. The pass 2 evidence for variant 2 CORR-4 was reworded from "No evidence found - searched" to "Contradiction scan, none found - searched" because the validator forbids a MET row that uses the no-evidence phrase; its verdict was not changed.

## Combined Scoring

| Candidate | quant (0.50) | qual /30 (0.50) | combined | eligible |
|-----------|--------------|-----------------|----------|----------|
| variant-2-original | 0.907500 | 25 = 0.8333 | 0.870417 | yes (invariant 4/5) |
| variant-1-original | 0.760000 | 23 = 0.7667 | 0.763333 | yes (invariant 3/5) |

Margin 0.107083 (10.7 points), above the 5% tiebreaker band: no tiebreaker applied. Edge case floor: not suspended.

Process note: `candidate-inputs.json` was written after the two evaluators finished, not before; its two IDs are the file names of the two `--compare` inputs, fixed when the variant copies were made, so it does not depend on the scoring record.

## Selected Base: variant-2-original (reviewer 2, qa lens, opus class)

**Rationale.** It raised 9 of the 10 findings the debate carried (against 2 of 10), its 38 checked citations held except two off-by-line cites in Q9, and the calibrator scored it 0.89 against 0.74. Its losses were narrow: a wrong mechanism in Q2, a constants-pin sub-point, and a "passes before" sub-point, all conceded in Round 1, and it missed the Task 10 versus Task 11 paging conflict.

**Strengths to preserve (base):** Q1, Q3, Q4, Q6, Q7, Q9, Q10 as written; the `checked`, `findings`, `inferred` structure; the fix text per finding.

**Strengths to incorporate from variant 1:** A2 (paging conflict) with the agreed fix (single template, higher `--limit`, exact-limit means unscanned, no paging) and A1's note that Task 1's protected process-check test is tied to Task 5. **Regrades to apply to the base:** Q2 to Medium with the narrowed mechanism, Q4 split by task (2 and 8 blocking, 12 medium), Q5 narrowed to Tasks 2-12 and 15 without the Task 10 sub-point, Q8 moved to the report's coverage notes, Q9 split (two Medium, two Note), Q10 Medium, Q1 without the `:650` pin. **New from the invariant probe:** INV-001 (HIGH).
