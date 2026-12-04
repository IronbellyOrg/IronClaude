# Base Selection Report

Reference set for requirement_coverage: the five defects the debate verified as real (C-001, C-002, C-003, C-004, C-006).

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (haiku) | Variant 2 (opus) |
|--------|--------|-------------------|------------------|
| requirement_coverage | 0.30 | 0.60 (3/5: C-001, C-002, C-004) | 0.80 (4/5: C-002, C-003, C-004, C-006) |
| internal_consistency | 0.25 | 0.875 (1 contradiction in 8 claims: Drift MEDIUM label next to Blocking) | 0.833 (2 in 12: R2-6 "omits ... plan covers all three"; "raises first" vs plan:59 order) |
| specificity_ratio | 0.15 | 0.90 | 0.92 |
| dependency_completeness | 0.15 | 0.67 (C1 and C3 used without definition: 4 of 6 resolve) | 0.95 |
| section_coverage | 0.15 | 1.00 (4 H2-level parts, the max) | 0.75 (3 of 4) |
| **quant_score** | | **0.784** | **0.841** |

## Qualitative Scoring (50% weight) - Additive Binary Rubric (CEV applied per criterion; evidence in the notes below)

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 4/5 (not met: covers all real defects; V1 lacks C-003, C-006) | 4/5 (not met: lacks C-001) |
| Correctness | 1/5 (met: claims carry evidence; not met: factual errors (F1 "everywhere", "cannot coexist"), terminology (Drift label), contradictions, feasibility of F2 fix after Pass 2) | 3/5 (met: feasible fixes, terminology, evidence; not met: factual error "8 files" and "raises first", contradiction R2-6) |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 (not met: unambiguous language, acronyms C1/C3) | 4/5 (not met: R2-6 muddled) |
| Risk Coverage | 3/5 (not met: 3+ graded risks, external dependency failures) | 5/5 |
| Invariant & Edge Case | 5/5 | 5/5 |
| **qual_score** | **21/30 = 0.700** | **26/30 = 0.867** |

Edge-case floor: both 5/5, both eligible.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Correctness 2, fixes are feasible | 1 | MET | NOT MET (F2 fix needs a recorded baseline; V1 advocate conceded in Round 2) | DISAGREE | NOT MET |
| Clarity 1, unambiguous language | 2 | MET | NOT MET (R2-6 is self-contradictory) | DISAGREE | NOT MET |

Disagreements re-evaluated: 2. Final verdicts changed: 2 (V1 qual from 22/30 to 21/30; V2 counted as NOT MET from the start of this tally).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| 1 (haiku) | 0.392 | 0.350 | **0.742** | not needed (5 points won) |
| 2 (opus) | 0.421 | 0.433 | **0.854** | not needed (6 points won) |

**Margin**: 11.2 points (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 2 (opus alias, reviewer-2 card)

### Selection Rationale
Variant 2 covers four of the five verified defects against three for Variant 1, holds the finding that needs the most reasoning (C-003, plan:82), and lists the checks it ran. Its faults are label-level (R2-6, "8 files", "raises first").

### Strengths to Preserve from Base
1. C-003 / R2-1 with its fix options.
2. The "Checked and found sound" list with line numbers.
3. One-line fixes per finding and the Note list for C-004 and C-006.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 1: F1 (C-001), the only card to find it, with the SKILL.md:105, test:234-244 and command test:83-90 citations.
2. From Variant 1: the reading that a recorded baseline is the safer test of stray edits, kept as the alternative to the exclude-.dev fix.
3. From Variant 1: dropping deviation-class labels from a pre-execution review.
