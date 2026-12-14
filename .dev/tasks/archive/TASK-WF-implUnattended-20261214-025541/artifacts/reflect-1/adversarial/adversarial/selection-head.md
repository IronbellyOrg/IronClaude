# Base Selection Report

## Quantitative Scoring (50% weight)

Source requirements for RC: the output-contract keys each reviewer's brief named (the source has no formal requirement IDs, so section-level topic matching applies). Computed by `quant-scores.json` (script run on the saved variant files; deterministic). Because both cards are structured YAML that follows its brief, every metric saturates; the quantitative layer does not separate the variants.

| Metric | Weight | Variant A (variant-1-original: reviewer 1, haiku, analyzer) | Variant B (variant-2-original: reviewer 2, opus, qa) |
|--------|--------|-----------------------------|-----------------------------|
| requirement_coverage | 0.30 | 1.00 (9 of 9 contract keys; every finding has id, grade, claim, consequence, citations, tag) | 1.00 (10 of 10 contract keys, including matrix_gaps) |
| internal_consistency | 0.25 | 1.00 (0 contradictions in 4 claims) | 1.00 (0 contradictions in 7 claims) |
| specificity_ratio | 0.15 | 1.00 (27 concrete statements incl. citations, 0 vague) | 1.00 (62 concrete statements incl. citations, 0 vague) |
| dependency_completeness | 0.15 | 1.00 (4 of 4 internal finding references resolve) | 1.00 (7 of 7 resolve) |
| section_coverage | 0.15 | 1.00 (11 top-level keys of max 11) | 1.00 (11 of 11) |
| **quant_score** | | **1.00** | **1.00** |

Contradiction scan (IC): both cards were scanned for opposing claims, requirement-constraint conflicts and impossible sequences within the card; none found (each card's grades, verdict and calibration agree with its findings).

## Position-Bias Mitigation

Pass 1 evaluated variant-1-original then variant-2-original; pass 2 evaluated variant-2-original then variant-1-original, by separate evaluators that had not seen each other's output. Disagreements were re-evaluated by the orchestrator with both passes' evidence; the re-evaluation is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| COMP-4 | A | MET | NOT MET | DISAGREE | MET |
| CLR-4 | A | NOT MET | MET | DISAGREE | NOT MET |
| RISK-4 | A | MET | NOT MET | DISAGREE | MET |
| STR-5 | B | NOT MET | MET | DISAGREE | NOT MET |

Disagreements re-evaluated: 4 (of 60 criterion-variant pairs)
Final verdicts changed relative to pass 1: 0. Relative to pass 2: 4 (A COMP-4, A CLR-4, A RISK-4 and B STR-5 all took the pass 1 verdict). The two passes agreed on 56 of 60 pairs.

