# Base selection

Scored inline by the orchestrator, not with the full 30-criterion rubric (shortcut, recorded). Both variants are short cards (39 and 37 lines).

| Variant | Quant (coverage, consistency, specificity) | Qual (verification depth, format, fix quality) | Combined |
|---|---|---|---|
| 1 (analyzer) | 0.80 | 0.78 | 0.79 |
| 2 (qa) | 0.70 | 0.70 | 0.70 |

Reasons for variant 1: requested block format, 9 verified anchors, finds the `-k` gap, concrete fixes. Reasons against: it misses the "proves intact" overclaim and its F1 claim and consequence disagree. Variant 2's table grades (MEDIUM) disagree with its prose ("Blocking"), and it ran no check.

Edge-case floor: both variants name edge cases (patched copies, `-k` zero-selection), so neither is ineligible. Gap 0.09 is above the 5% tiebreak band. Position-bias pass: the order was reversed in the advocates' reading (each steelmanned the other first) and the verdict held.

Base: variant 1.
