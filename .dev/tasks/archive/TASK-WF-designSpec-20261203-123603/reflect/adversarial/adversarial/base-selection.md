# Base Selection (Step 3, second review)

## Quantitative Scoring (50% weight)

Computed by `/tmp/quant706b.py` (deterministic). RC counts the 18 plan tasks a card names.

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage | 0.30 | 0.5000 (Tasks 1 to 9) | 0.5556 (Tasks 8, 10 to 18) |
| Internal consistency | 0.25 | 1.0000 | 1.0000 |
| Specificity ratio | 0.15 | 1.0000 | 1.0000 |
| Dependency completeness | 0.15 | 1.0000 | 1.0000 (the script printed 0.0000 for this card because its finding-id pattern does not match the new card's `N1` ids; the references N6, N10, N11 are defined in the same card, so the value was corrected by hand to 1.0) |
| Section coverage | 0.15 | 1.0000 | 1.0000 |
| **quant_score** | | **0.8500** | **0.8667** (script value 0.7167 before the correction) |

## Qualitative Scoring (50% weight): 30-criterion binary rubric

Scored by a separate sonnet-class scorer in two passes (A: input order, B: reverse order), one re-evaluation per disagreement.

| Dimension | V1 A | V1 B | V1 final | V2 A | V2 B | V2 final |
|---|---|---|---|---|---|---|
| Completeness | 4 | 4 | 4 | 5 | 5 | 5 |
| Correctness | 4 | 4 | 4 | 4 | 4 | 4 |
| Structure | 4 | 4 | 4 | 5 | 5 | 5 |
| Clarity | 4 | 4 | 4 | 5 | 5 | 5 |
| Risk coverage | 2 | 3 | 2 | 5 | 5 | 5 |
| Invariant and edge cases | 3 | 3 | 3 | 5 | 4 | 5 |
| Total (30) | 21 | 22 | 21 | 29 | 28 | 29 |

Disagreements resolved: V1 R1 (3 risks with impact) 0; V1 R3 (failure modes) 1; V2 E5 (interaction effects) 1; V1 K5 (claims supported) 1. Spot-checks the scorer read: `commands.py:155-157,184-198` (R1-01 holds) and `view.py:664-695` (the `_meta` description in N1 holds; its `export.py:76-78` half was not read). Correctness criteria met: V1 4 of 5, V2 4 of 5. Edge-case floor: V1 3 of 5, V2 5 of 5; both eligible.

qual_score: V1 = 21/30 = 0.7000; V2 = 29/30 = 0.9667.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---|---|---|---|
| 1 (analyzer, haiku class) | 0.4250 | 0.3500 | 0.7750 |
| 2 (qa, opus class) | 0.4333 | 0.4833 | 0.9167 |

Margin 14.2 points: outside the 5% band, no tiebreaker.

## Selected Base: Variant 2 (qa persona, opus class)

Rationale: higher combined score (0.9167 against 0.7750) and more debate points won (8 against 4).

Strengths to preserve: its prior-findings table, the gate and order analysis, and the checked-correct list with line numbers.

Strengths to incorporate from Variant 1: R1-01 (grade raised to Blocking after the debate), the status of M-01, M-06, M-07, M-08 as resolved with evidence, and its checked-correct list for Tasks 1 to 9.

Strengths to incorporate from the debate and the probe: N1 narrowed to a Note; N4 and N10 raised to Blocking; the probe's findings INV-002 to INV-008 as Medium or Note.
