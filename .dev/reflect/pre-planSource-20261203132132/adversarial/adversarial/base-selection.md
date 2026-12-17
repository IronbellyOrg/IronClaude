# Base Selection Report

Variants: V1 = reviewer-1 card (analyzer, C=0.78), V2 = reviewer-2 card (qa, C=0.87), V3 = reviewer-3 card (refactorer, C=0.85). The "requirements" for scoring are the 14 findings the caller asked this merge to adjudicate (F-01, F-02, F-03, F-04, R1-01, R2-01, R2-02=R3-01, R2-03, R2-04, R2-05=F-05, R2-06=F-06, R2-07(+F-10), R2-08=F-17, R3-02).

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 |
|--------|--------|----|----|----|
| requirement_coverage | 0.30 | 0.571 (8/14 raised or checked) | 0.857 (12/14; missed R1-01, R3-02) | 0.714 (9 full + 2 partial via F-16/F-19) |
| internal_consistency | 0.25 | 0.97 (one wrong cite, `_NO_CALL` at :173; R1-02 later withdrawn) | 0.85 (six rows tagged "Blocking" with severity MEDIUM) | 0.96 ("four uses" lists six lines) |
| specificity_ratio | 0.15 | 0.90 | 0.85 (some one-line task-table rows) | 0.92 |
| dependency_completeness | 0.15 | 0.85 (calibration citation_grounding) | 0.92 | 0.92 |
| section_coverage | 0.15 | 0.57 (4 of 7) | 1.00 (7 of 7) | 0.57 (4 of 7) |
| **quant_score** | | **0.762** | **0.886** | **0.815** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric (30 criteria, CEV)

| Dimension | V1 | V2 | V3 | Evidence (Claim -> Evidence -> Verdict) |
|-----------|----|----|----|------------------------------------------|
| Completeness (5) | 4 | 5 | 3 | V1 misses FR-024 and `status` (merged:288, :407-411); V2 covers FR-024, `status`, activation, test ownership and the T-REL drop; V3 misses R1-01, R2-03, `status`. |
| Correctness (5) | 4 | 3 | 4 | V1: R1-02 withdrawn in Round 1 (spec:73 is the rejected-alternative column); V2: Blocking/MEDIUM incoherence and R2-07 Safety basis withdrawn, R2-09 is about the matrix not the plan; V3: F-01 crash mechanism verified (`cycle.py:762-767`), minor count slip. |
| Structure (5) | 4 | 4 | 5 | V3 separates verification, findings, simplification, sound checks cleanly; V2 tables are dense but mix grade axes. |
| Clarity (5) | 4 | 3 | 5 | V2's double grading makes its blocking set ambiguous (diff X-003). |
| Risk Coverage (5) | 3 | 4 | 4 | V1 names data loss (R1-01) but not the crash; V2 names authority and operator surfaces but missed R1-01; V3 names crash, truncation (R3-07), two sources of truth. |
| Invariant & Edge Case (5) | 4 | 4 | 4 | V1: R1-01/R1-04 boundary; V2: invalid ids, off rows, credential change; V3: jq row filter, `TypeError` vs `AttributeError`. Edge-case floor (>=1/5) met by all. |
| **qual_score** | **23/30 = 0.767** | **23/30 = 0.767** | **25/30 = 0.833** | |

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 (V1,V2,V3) | Pass 2 (V3,V2,V1) | Agreement | Final |
|-----------|---------|-------------------|-------------------|-----------|-------|
| Correctness | V2 | 3 | 3 | AGREE | 3 |
| Completeness | V3 | 3 | 3 | AGREE | 3 |
| Clarity | V1 | 4 | 4 | AGREE | 4 |

Disagreements re-evaluated: 0. Final verdicts changed: 0.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate tiebreaker (original grade matched final, of 14) |
|---------|---------------|--------------|-----------------|---------------------------------------------------------|
| V1 (analyzer) | 0.381 | 0.383 | **0.764** | 7/14 |
| V2 (qa) | 0.443 | 0.383 | **0.826** | 6/14 (taking its "Blocking" tags as grades) |
| V3 (refactorer) | 0.408 | 0.417 | **0.824** | 7/14 |

**Margin**: V2 vs V3 = 0.002 (0.2%), below the 5% threshold.
**Tiebreaker applied**: Yes. Level 1 (debate performance): V3 7/14 beats V2 6/14. Level 2 (correctness criteria) agrees: V3 4 vs V2 3.

## Calibration weights (per the caller's instruction)

Each finding's original card support is weighted by blind C (total 2.50): a finding raised by all three cards has weight 1.00; V1-only 0.31; V2-only 0.35; V3-only 0.34; V2+V3 0.69. The weights are recorded per finding in merged-verdict.yaml (`card_weight`). Final grades rest on the debate plus the orchestrator's own reads, not on the weight alone: R1-01 (V1-only, weight 0.31) ended BLOCKING because all three advocates verified the code path and the recoverability evidence.

## Selected Base: Variant 3 (refactorer card)

### Selection Rationale
V3 is the most accurate on mechanism (F-01 crash path, R3-01 anchored on AC-024.1), the clearest in grading, and won the tiebreaker on debate performance. V2 scores higher on breadth but its double grading axis makes its own blocking set ambiguous.

### Strengths to Preserve from Base
1. F-01 crash mechanism and the one kind-table fix shape (R3-08).
2. R3-01 FR-024 key mismatch with AC-024.1.
3. R3-02 and the notes R3-03..R3-07.

### Strengths to Incorporate from Non-Base Variants
1. From V1: R1-01 (retry allowance closed on unreadable roster) and R1-04; the corrected F-01 no-time wording.
2. From V2: R2-03 (invalid-id parity), R2-08 (FR-015 `status`), R2-01, R2-04, the owner-answer half of R2-07, the test-id ownership map.
3. From the Round 2 debate: the R1-01 recoverability evidence and the F-01 no-audit-line evidence.
