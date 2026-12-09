# Base selection

Variants: V1 = analyzer card (1 Blocking, 1 Medium); V2 = qa card (2 Blocking, 6 Medium).

Quantitative layer (weight 0.50, per the scoring protocol, computed on the cards):

| Metric | V1 | V2 |
|---|---|---|
| requirement coverage (spec requirements the card tested R1..R6 and the constraints) | 0.70 | 0.92 |
| internal consistency (1 - contradictions/claims) | 0.95 | 0.95 |
| specificity ratio (concrete path:line statements / substantive statements) | 0.85 | 0.92 |
| dependency completeness (resolved references) | 0.85 | 0.92 |
| section coverage | 0.60 | 0.95 |
| quant_score | 0.78 | 0.93 |

Qualitative layer (weight 0.50, 30-criterion rubric; judge's count): V1 21/30 = 0.70; V2 25/30 = 0.83. The invariant and edge-case floor (at least 1 of 5) holds for both.

Position-bias check: both orders (V1,V2 and V2,V1) selected V2.

Combined: V1 = 0.5 x 0.78 + 0.5 x 0.70 = 0.74; V2 = 0.5 x 0.93 + 0.5 x 0.83 = 0.88.

Base = Variant 2 (margin 0.14, above the 5% tie rule). Non-base strengths to incorporate from V1: the false "41 lines or fewer" correction (C-009) and the verification demand that the old-window fixture is known to read unknown and incomplete (strengthens the F1 fix).
