# Base Selection (second review)

## Quantitative scoring (layer weight 0.50)

Computed by `quant.py` (output in `quant.json`). RC counts the 6 Tier 1 findings (F1 to F6) answered by a verdict row; IC found 0 contradictions in 15 claims per card; SR is concrete statements over concrete plus vague; DC is internal finding ids that resolve; SC is top-level sections over the maximum.

| Metric | Weight | Variant A (variant-1-original) | Variant B (variant-2-original) |
|--------|--------|--------------------------------|--------------------------------|
| RC requirement coverage | 0.30 | 1.000 | 1.000 |
| IC internal consistency | 0.25 | 1.000 | 1.000 |
| SR specificity ratio | 0.15 | 1.000 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 1.000 |
| SC section coverage | 0.15 | 0.875 (7 of 8) | 1.000 (8 of 8) |
| quant_score | | 0.98125 | 1.00000 |

## Position-bias mitigation

Pass 1 scored A then B; pass 2 scored B then A (separate sonnet-class judges, files `scoring-pass-1.json` and `scoring-pass-2.json`). Disagreements: A CORR-1 (pass 1 MET, pass 2 NOT MET) and B STR-5 (pass 1 NOT MET, pass 2 MET). The orchestrator re-evaluated both with the evidence of both passes side by side: A CORR-1 is MET (every claim the advocates and the orchestrator opened held; the identity mismatch is metadata, not a factual error in a claim); B STR-5 is MET (the card parses with `yaml.safe_load`, 9 findings; the fix values with a colon are double-quoted). Both are in the reconciliation rows below. Nonfunctional note: the first pass wrote `NOT_MET`; the validator needs `NOT MET`, which was corrected mechanically in both files.

