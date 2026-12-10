# Quantitative scoring (50% weight), computed by scoring/quant.py

| Metric | Weight | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.000 (10/10) | 1.000 (10/10) | 1.000 (10/10) |
| internal_consistency | 0.25 | 0.994 (1 contradictions / 166 claims) | 0.978 (4 contradictions / 183 claims) | 0.985 (2 contradictions / 136 claims) |
| specificity_ratio | 0.15 | 1.000 (861 concrete (393 numbers, 468 backticked) / 0 vague) | 1.000 (891 concrete (489 numbers, 402 backticked) / 0 vague) | 1.000 (746 concrete (287 numbers, 459 backticked) / 0 vague) |
| dependency_completeness | 0.15 | 1.000 (86/86 refs) | 1.000 (39/39 refs) | 1.000 (40/40 refs) |
| section_coverage | 0.15 | 0.923 (12/13 H2) | 1.000 (13/13 H2) | 0.923 (12/13 H2) |
| **quant_score** | | **0.987** | **0.995** | **0.985** |

Method notes are in the docstring of `scoring/quant.py`. The intra-variant contradiction list is X-008 (V1), X-002, X-003, X-007, X-008 (V2), X-005, X-006 (V3), from `diff-analysis.md`.
