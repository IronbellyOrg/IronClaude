# Base Selection Report

Judge/orchestrator class: sonnet (recorded here and in return-contract.yaml). Advocates: V1 haiku, V2 opus.

## Quantitative Scoring (50% weight)

Requirement set = the 13 rows of the final register (merged-findings.md). V1 covers MF-1 to MF-5 (5 of 13). V2 covers MF-3, MF-4, MF-6 to MF-13 (10 of 13).

| Metric | Weight | V1 (haiku:analyzer) | V2 (opus:qa) |
|--------|--------|---------------------|--------------|
| requirement_coverage | 0.30 | 0.38 (5/13) | 0.77 (10/13) |
| internal_consistency | 0.25 | 0.60 (2 of 5 claims graded wrongly: R1-1, R1-4) | 0.80 (2 of 10: R2-2, R2-3 over-graded) |
| specificity_ratio | 0.15 | 0.95 | 0.97 |
| dependency_completeness | 0.15 | 1.00 (cited lines resolve) | 0.95 (R2-7 pin range partly imprecise) |
| section_coverage | 0.15 | 1.00 (3 sections) | 1.00 (3 sections) |
| **quant_score** | | **0.707** | **0.869** |

## Qualitative Scoring (50% weight)

| Dimension | V1 | V2 | Evidence (CEV, short) |
|-----------|----|----|-----------------------|
| Completeness | 3/5 | 4/5 | V1 misses 8 final rows (R2-3, R2-4, R2-5, R2-6 and four notes); V2 misses MF-1, MF-2 and MF-5 |
| Correctness | 3/5 | 4/5 | V1 over-grades R1-1, R1-4 (calibrator and its own advocate concede); V2 over-grades R2-2, R2-3, and labels R2-1 Missing (judge keeps it) |
| Structure | 4/5 | 4/5 | Both use id, grade, claim, citations; both add a verdict section |
| Clarity | 4/5 | 5/5 | V2 gives per-finding file:line quotes and a fixable action |
| Risk Coverage | 3/5 | 3/5 | V1 finds the two safety/decision blockers; V2 finds the test regression and the exit-code and no-text conflicts |
| Invariant & Edge Case Coverage | 3/5 | 3/5 | V1: two-step CODEOWNERS bypass; V2: stale-fetch-time and exit-code edges |
| **qual_score** | **20/30 = 0.667** | **23/30 = 0.767** | |

Edge-case floor (>= 1/5 on Invariant & Edge Case Coverage): both eligible.

## Position-Bias Mitigation
At depth quick with two variants and a 13-point margin, the qualitative layer was scored in one pass in input order (V1, V2). The reverse-order pass was not run as a separate pass. This is a stated limitation, not a claim of a completed two-pass protocol.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (haiku:analyzer) | 0.354 | 0.333 | **0.687** | n/a |
| V2 (opus:qa) | 0.435 | 0.383 | **0.818** | n/a |

**Margin**: 13.1 points (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 2 (opus:qa)

### Selection Rationale
V2 covers 10 of the 13 final findings against V1's 5 and has fewer over-graded rows. Selection of a base is only a starting point: V1's two Blocking findings (MF-1, MF-2) are the most consequential rows in the register and are carried into the merge in full.

### Strengths to Preserve from Base
1. Coverage of the test, exit-code and no-text conflicts with file:line evidence.
2. Cheap, specific Notes (R2-7 to R2-10).

### Strengths to Incorporate from Non-Base Variant
1. From V1: R1-3 (apply route cannot install), as Blocking (Decision).
2. From V1: R1-2 (CODEOWNERS self-protection), as Blocking (Safety).
3. From V1: R1-4, as a Note.
