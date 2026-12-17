# Base Selection

## Quantitative Scoring (50% weight)

The source requirements are the 11 items of source.md "Revision 1": 6 blocking items to fix and 5 medium items the plan must not repeat. They have no formal ids, so coverage is matched by topic. A variant covers an item when it judges that item against the plan.

| Metric | Weight | V1 | V2 | V3 | Computation |
|---|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.91 (10/11) | 0.82 (9/11) | 0.91 (10/11) | All three judge M1-M6. On the medium items: V1 misses the invalid-value item; V2 misses it and the exact-match item (Task 2 marked sound without the `timeout` form); V3 misses the invalid-value item. |
| Internal consistency (IC) | 0.25 | 1.00 | 1.00 | 1.00 | No variant contradicts itself. Factual errors are scored in the qualitative layer. |
| Specificity ratio (SR) | 0.15 | 0.95 | 0.95 | 0.95 | Every finding cites file:line. The few vague items: V1-F6 "consequence: none"; V2 "a valid bounded schedule"; V3-F5 "for example". |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 | 1.00 | All internal F-id references resolve. |
| Section coverage (SC) | 0.15 | 1.00 | 1.00 | 1.00 | Each card has the same 4 H2 sections. |
| **quant_score** | | **0.966** | **0.939** | **0.966** | (RC×0.30)+(IC×0.25)+(SR×0.15)+(DC×0.15)+(SC×0.15) |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

The evidence comes from the cards as written. The debate outcome is used only to judge correctness. Format: criterion: V1 / V2 / V3, with the evidence.

### Completeness (5 criteria)
1. Covers all explicit requirements: NOT MET / NOT MET / MET. V1 and V2 call M1 resolved, which the debate refuted. V3 flags the M1 test-reach gap (F1).
2. Edge cases and failure scenarios: MET / MET / MET. V1-F2 covers the slow-lag FAIL; V2-F2 the failure path; V3-F2 and F5 the rerun and stop rule.
3. Dependencies and prerequisites: MET / MET / MET. V1 shows Task 8 has no cycle; V2 the carry-over inputs (harness.py:526-530); V3 Task 8's order.
4. Success criteria: MET / MET / MET. Every finding has a grade and a consequence.
5. Out of scope stated: MET / MET / MET. Leads L1-L4 are rejected with reasons.
Subtotal: 4 / 4 / 5.

### Correctness (5 criteria)
1. No factual errors: NOT MET / NOT MET / NOT MET.
   - V1: M1 resolved, refuted.
   - V2: M2 open and F1 Blocking, refuted.
   - V3: F3 "bounded by the 600 s delivery limit", conceded wrong; F2 rule (c), withdrawn.
2. Feasible approaches: MET / MET / MET. V2's alternative ordering is one of the source.md:36 options.
3. Terminology consistent: MET / MET / MET.
4. No internal contradictions: MET / MET / MET.
5. Claims supported by evidence: MET / MET / MET.
Subtotal: 4 / 4 / 4.

### Structure (5 criteria)
All MET for all three: logical order, consistent hierarchy, separation of concerns, id-based cross-references, and the card convention. Subtotal: 5 / 5 / 5.

### Clarity (5 criteria)
1. Unambiguous: MET / MET / MET.
2. Concrete: MET / MET / MET.
3. Clear purpose per section: MET / MET / MET.
4. Terms defined: NOT MET / NOT MET / NOT MET. Each card uses lag, tick phase and needle without defining them.
5. Actionable next steps: MET / MET / MET.
Subtotal: 4 / 4 / 4.

### Risk Coverage (5 criteria)
1. At least 3 risks with probability and impact: MET / NOT MET / MET. V2 has only 2 findings. V1-F2 gives a pass-rate probability; V3 has 10 findings with consequences.
2. Mitigation for each risk: MET / MET / MET.
3. Failure modes and recovery: MET / MET / MET.
4. External dependencies: MET / MET / MET. The */5 automation tick and the Bash tool limit.
5. Monitoring or validation mechanism: MET / MET / MET. V1-F3 an autouse fixture; V2-F2 a mailbox-only failure test; V3-F2 results.md cites the attempt.
Subtotal: 5 / 4 / 5.

### Invariant & Edge Case Coverage (5 criteria)
1. Collection boundaries: NOT MET / NOT MET / NOT MET.
2. State across components: MET / MET / MET. V1-F3 environment across tests; V2-F2 notes across the assert; V3-F2 and F6.
3. Guard gaps: MET / MET / MET. V1-F1, V2-F2, V3-F4.
4. Count divergence: MET / MET / MET. V1-F2, V2-F1, V3-F3.
5. Interaction effects: MET / NOT MET / MET. V1-F4 Task 2 against Task 3; V3-F4 Task 3's prompt against Task 2's rule.
Subtotal: 4 / 3 / 4.

### Qualitative Summary
| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 4 | 4 | 5 |
| Correctness | 4 | 4 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 5 | 4 | 5 |
| Invariant and edge | 4 | 3 | 4 |
| **Total / 30** | **26 (0.867)** | **24 (0.800)** | **27 (0.900)** |

### Edge Case Floor Check
All three variants score at least 1/5, so all are eligible.

## Position-Bias Mitigation
- Pass 1 ran in input order (V1, V2, V3). Pass 2 ran in reverse order (V3, V2, V1) and re-checked each MET or NOT MET verdict against the cited evidence.
- Disagreements found: 0. Verdicts changed: 0.
- Limitation: both passes were run by the orchestrator, not by two independent evaluators.

## Combined Scoring
| Variant | quant × 0.5 | qual × 0.5 | Combined |
|---|---|---|---|
| V1 (analyzer, sonnet) | 0.483 | 0.433 | **0.916** |
| V2 (qa, haiku) | 0.469 | 0.400 | **0.869** |
| V3 (refactorer, opus) | 0.483 | 0.450 | **0.933** |

- Margin, V3 over V1: 0.017. That is under 0.05, so the tiebreaker applies.
- Tiebreaker level 1, debate points won (scoring matrix):
  - V3 won 9 points: S-001, S-002, C-004, C-005, C-008, C-009, C-010, X-002 and the X-003 finding.
  - V1 won 4: C-001, C-003, C-006 and X-001 (shared).
  - V2 won 3: C-007 (shared), C-011, X-004.
- V3 wins at level 1. The calibrated confidences (V3 0.84, V2 0.79, V1 0.77) agree.

## Selected Base: Variant 3 (opus:refactorer)

**Selection rationale.** Variant 3 has the widest verified coverage. It is the only card that found the M1 test-reach gap, which the debate then used to settle M1 as OPEN. It also found the `timeout` wrapper repeat (C-004), the rerun evidence overwrite and the BudgetStop message constants. Its M2 grade matched the debate result.

**Strengths to preserve:**
- F1, which becomes the M1-open entry.
- F3, the corrected reasoning for M2.
- F4, F5, F6, F8 and F9.
- The checked-sound list.

**Strengths to incorporate:**
- From V2: F2 (X-004), as a Blocking finding, with the point that `delivered_at` cannot be recovered.
- From V1: F1 (case-fold test), merged with V3-F10 at Medium; F3, merged with V3-F6; F4 ("same arguments" wording); F5, merged with V3-F7 at Note.
- From the fault-finder: INV-006, INV-007 and INV-010, as F13 to F15.
- The INV-001 correction to the M2 arithmetic.

**Base weaknesses to fix:**
- F2 goes from Blocking to Medium (rule (c) withdrawn).
- F7 goes from Medium to Note.
- F10 goes from Note to Medium.
- The F3 claim that the delivery limit bounds the sleep is corrected.
- M1 goes from resolved to OPEN.
