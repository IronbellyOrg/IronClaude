# Base Selection Report

The three variants are review cards, so "requirements" are the 13 reviewer-raisable standing findings of the merge (M1-M9, M11-M14; M10, M15 and M16 were found only by the Round 2.5 probe and are not counted against any card).

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (sonnet:analyzer) | V2 (haiku:qa) | V3 (opus:refactorer) |
|--------|--------|----------------------|---------------|----------------------|
| requirement_coverage | 0.30 | 0.54 (7 of 13: M1,M3,M4,M5,M6,M9,M14) | 0.31 (4 of 13: M2,M4,M8,M13) | 0.46 (6 of 13: M1,M3,M4,M7,M11,M12) |
| internal_consistency | 0.25 | 0.75 (2 of 8 claims wrong: F4 "holds on the fixture", F5 "not practical") | 0.50 (2 of 4: F2 and F4 grade contradicts its own severity label; F4 overstated) | 0.67 (2 of 6: F2 lists fid, F4 sub-claim conditional) |
| specificity_ratio | 0.15 | 0.95 | 0.80 (admits quotation-only reading) | 0.95 |
| dependency_completeness | 0.15 | 0.90 (one wrong cite, stoprule.py:1580-1588) | 0.85 | 1.00 |
| section_coverage | 0.15 | 1.00 (10 sections) | 0.60 (6) | 0.80 (8) |
| **quant_score** | | **0.777** | **0.556** | **0.718** |

## Qualitative Scoring (50% weight), additive binary rubric (counts per dimension, evidence is the debate transcript and the code reads cited in it)

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4/5 | 2/5 | 3/5 |
| Correctness | 3/5 | 3/5 | 4/5 |
| Structure | 4/5 | 3/5 | 4/5 |
| Clarity | 4/5 | 3/5 | 5/5 |
| Risk Coverage | 4/5 | 3/5 | 3/5 |
| Invariant & Edge Case Coverage | 3/5 | 1/5 | 3/5 |
| **qual_score** | **22/30 = 0.733** | **15/30 = 0.500** | **22/30 = 0.733** |

Edge-case floor (1/5): V2 scores exactly 1/5, so it is not ineligible. Per-criterion CEV rows were not written out; the counts are the orchestrator's summary of the transcript (a deviation from the full 30-row template, recorded here).

## Position-Bias Mitigation
A single scoring pass by the orchestrator was run; no independent reverse-order second pass was run (deviation, recorded). The quantitative metrics are deterministic counts and are order-independent. The qualitative tie between V1 and V3 (0.733 each) is the part this leaves exposed, and the tiebreaker below does not rely on it.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet:analyzer) | 0.389 | 0.367 | **0.755** | 7 points won |
| V2 (haiku:qa) | 0.278 | 0.250 | **0.528** | 3 points won |
| V3 (opus:refactorer) | 0.359 | 0.367 | **0.725** | 6 points won |

**Margin**: 4.0% between V1 and V3 (below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance: points won on the scoring matrix, shared points counted for each winner). V1 7, V3 6.

## Selected Base: Variant 1 (sonnet:analyzer)

### Selection Rationale
V1 covers the most standing findings (7 of 13), and found the only mechanism-level finding about stoprule verdicts versus ledger rows (M5). The margin over V3 is thin (4.0%) and settled by the tiebreaker; V3 is the more accurate card (it made fewer wrong sub-claims) and V2 alone found the blocking M2.

### Strengths to Preserve from Base
1. M3, M5, M6, M9 and M14 are V1-only or V1-led and carry file:line proof.
2. The "Tasks 1 and 3: nothing found" statement with the checked dependents.

### Strengths to Incorporate from Non-Base Variants
1. From V2: M2 (the count equality that fails on the fixture; the only other Blocking finding), M8 and M13.
2. From V3: M7, M11, M12, and the precise live7:44-47 reading in M1.
