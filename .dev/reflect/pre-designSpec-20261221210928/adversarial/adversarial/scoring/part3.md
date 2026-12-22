
## Position-Bias Mitigation

Two independent evaluators scored every criterion for both cards: pass 1 in input order, pass 2 in reverse. They disagreed on 5 criterion-card pairs (variant 1: CORR-3, STR-5, CLR-2, RISK-4; variant 2: CORR-1, STR-5; six pairs counting STR-5 for both). Each was re-evaluated with both passes' evidence side by side (reconciliation rows in `scoring-record.json`). Verdicts changed from pass 1 for variant 1 CORR-3, STR-5 (both to NOT MET) and RISK-4 stays as pass 2; CLR-2 moves to MET; for variant 2 CORR-1 moves to NOT MET and STR-5 to MET. No MET row uses the no-evidence phrase.

## Combined Scoring

| Candidate | quant (0.50) | qual /30 (0.50) | combined | eligible |
|-----------|--------------|-----------------|----------|----------|
| variant-2-original | 0.924196 | 27 = 0.9000 | 0.912098 | yes (invariant 5/5) |
| variant-1-original | 0.623333 | 24 = 0.8000 | 0.711666 | yes (invariant 4/5) |

Margin 0.200432, above the 5% tiebreaker band: no tiebreaker applied. Edge case floor: not suspended. `candidate-inputs.json` was written before either evaluator started.

## Selected Base: variant-2-original (reviewer 2, qa lens, opus class)

**Rationale.** It raised 9 of the 10 findings the debate carried (against 3 of 10), including the two that fail without any judgement call (Q1 four more test files, Q3 a certain ValueError), and its blind calibration was 0.89 against 0.85. It missed only A3, the Task 7 contradiction, and graded F10 fixed.

**Strengths to preserve (base):** Q1, Q3, Q5 to Q9; its `fixed_checks` list; the `inferred` section.

**Strengths to incorporate from variant 1:** A3 (regraded to Blocking (Decision)), A1's empty-baseline framing merged with Q4, A2's accepted-resend trace merged with Q2. **Regrades to apply:** Q4 from Medium to Blocking (Decision) as part of F1; Q1 stays Blocking (Missing) per the advocates; Q2 narrowed; Q10 moved out of the plan findings. **New from the invariant probe:** INV-002 (HIGH, folded into F2 as a FIX), INV-001, 003, 004, 006, 009, 011 (Medium), INV-005, 007, 008, 010, 012 (Low).
