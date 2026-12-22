# Base Selection: reviewer-card comparison (reflect Wave 4)

## Quantitative Scoring (50% weight)

Definitions for review cards (the plan is not a spec, so the five metrics are read as follows): RC = share of the ten findings the debate carried (M-B1..M-B4 blocking, M-M1..M-M6 medium) that the card raised; IC = 1 - findings with a debate-refuted sub-claim / findings; SR = concrete / (concrete + vague) statements; DC = resolved internal finding references / all; SC = top-level sections normalised by the larger card. Computed by a deterministic script over the saved card files (`scoring/quant.json`).

| Metric | Weight | variant-1-original (reviewer 1) | variant-2-original (reviewer 2) |
|--------|--------|------|------|
| RC | 0.30 | 0.20 (2 of 10) | 0.90 (9 of 10) |
| IC | 0.25 | 1.00 (0 of 2 refuted) | 0.75 (3 of 12: Q1 `:650` pin, Q2 mechanism, Q5 Task 10 "passes before") |
| SR | 0.15 | 1.00 (32 concrete, 0 vague) | 1.00 (223 concrete, 0 vague) |
| DC | 0.15 | 1.00 | 1.00 |
| SC | 0.15 | 1.00 | 1.00 |
| quant_score | | 0.760000 | 0.907500 |

