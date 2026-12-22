# Base Selection: reviewer-card comparison (reflect Wave 4, second review)

## Quantitative Scoring (50% weight)

Definitions for review cards: RC = share of the ten findings the debate carried (M-B1..M-B5 blocking, M-M1..M-M5 medium) that the card raised; IC = 1 - findings with a debate-refuted sub-claim / findings; SR = concrete / (concrete + vague) statements; DC = resolved internal finding references / all; SC = top-level sections normalised by the larger card. Computed by a deterministic script over the saved card files (`scoring/quant.json`).

| Metric | Weight | variant-1-original (reviewer 1) | variant-2-original (reviewer 2) |
|--------|--------|------|------|
| RC | 0.30 | 0.30 (3 of 10) | 0.90 (9 of 10) |
| IC | 0.25 | 0.33 (2 of 3 findings had a refuted sub-claim: A1 other-row-kind variant, A2 silent-loss consequence) | 0.91 (1 of 11: Q2 consequence) |
| SR | 0.15 | 1.00 | 1.00 |
| DC | 0.15 | 1.00 | 0.85 |
| SC | 0.15 | 1.00 | 1.00 |
| quant_score | | 0.623333 | 0.924196 |

