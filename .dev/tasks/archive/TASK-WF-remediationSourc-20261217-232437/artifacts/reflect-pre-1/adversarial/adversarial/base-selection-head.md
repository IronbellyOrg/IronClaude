# Base Selection Report

Generated: 2026-12-18T00:16:57Z. Candidates (input order, from candidate-inputs.json saved before evaluation): reviewer-1-card (sonnet:analyzer, calibrated 0.82), reviewer-2-card (haiku:qa, calibrated 0.73), reviewer-3-card (opus:refactorer, calibrated 0.89). The variants are three review verdicts about one plan, so the 30-criterion rubric is applied to each card as a review artifact (a criterion is MET only with specific evidence from the card or from the debate record). Scoring record: scoring-record.json (built by build-scoring-record.py from the evaluation table, which holds every pass-1 and pass-2 verdict and its evidence). Validation of the record and of this report is recorded at the end of this file.

## Quantitative Scoring (50% weight)

The quantitative layer is computed from the card text. Two inputs are orchestrator-judged rather than scripted, as the coverage matrix of the reflect run also notes: which source requirements a card references (RC), and the claim and contradiction counts (IC). The other metrics come from counts (grep of file:line citations and vague words in variant-N-original.md; top-level keys).

| Metric | Weight | reviewer-1-card | reviewer-2-card | reviewer-3-card |
|--------|--------|-----------------|-----------------|-----------------|
| requirement_coverage (RC) | 0.30 | 0.80 (8 of 10 spec acceptance lines referenced: 24, 25, 26, 27, 28, 29, 30, 31) | 0.90 (9 of 10: 24, 25, 26, 27, 28, 29, 30, 31, 33) | 0.70 (7 of 10: 24, 26, 27, 28, 29, 30, 32) |
| internal_consistency (IC) | 0.25 | 0.947 (1 contradiction, X-003, in 19 claims = 4 findings + 15 verified_ok) | 1.000 (0 in 7 claims) | 1.000 (0 in 15 claims) |
| specificity_ratio (SR) | 0.15 | 0.967 (29 file:line citations; 1 vague phrase, "can be argued") | 1.000 (6 citations; 0 vague) | 1.000 (38 citations; 0 vague) |
| dependency_completeness (DC) | 0.15 | 1.000 (1 internal reference, "see A1", resolves) | 1.000 (no internal references, none unresolved) | 1.000 (2 internal references, R1 and R2, resolve) |
| section_coverage (SC) | 0.15 | 1.000 (7 top-level keys; max 7) | 1.000 (7) | 1.000 (7) |
| quant_score | | recorded in the validated block below | recorded in the validated block below | recorded in the validated block below |

Formula: quant = RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15. Edge: the spec has no REQ ids in a form a card can grep, so RC uses the ten acceptance lines at source.md:24-33 as the requirements. Limits: RC and IC are judgment counts, not a script; the quantitative layer favours short cards (V2 scores highest on it) which is why the qualitative layer, which needs evidence per criterion, carries equal weight.

## Qualitative Scoring (50% weight), edge-case floor, combined scores and selected base

The block below is the validator's output (scripts/validate_scoring.py --render-report) and is the single authority for every verdict, subtotal, /30 total, component and combined score, floor status and the selected id. It is not edited or repeated elsewhere in this file.

