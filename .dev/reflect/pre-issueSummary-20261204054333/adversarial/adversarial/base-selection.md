# Base Selection

Judge: the orchestrating session (sonnet alias), a class different from both debaters (opus alias for Variant 1, haiku alias for Variant 2). The scoring below was done by hand by the judge, one pass in input order and one in reverse order; no criterion changed between passes (disagreements found: 0, verdicts changed: 0). The two cards are not the same kind of document as the roadmaps this scoring was designed for, so the metrics are adapted as stated.

## Quantitative Scoring (50% weight)

Method notes: requirement coverage (RC) is measured against the merged consensus set M1 to M6 of the debate (the "source requirements" of the merged card). Internal consistency (IC) is `1 - (claims later shown overstated, partly false or over-graded in the debate / total claims)`. SR is concrete claims over concrete plus vague claims. DC is cited locations that resolve over all cited locations (calibrators: 35 of 35 and 13 of 13). SC is section coverage of the card shape.

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| RC | 0.30 | 5/6 = 0.83 (has M1 at Medium, M3, M4, M5, M6; lacks M2) | 3/6 = 0.50 (has M1, M2, M5; lacks M3, M4, M6) |
| IC | 0.25 | 6/9 = 0.67 (A1 over-graded, A3 stated too categorically, A4 over-graded) | 1/3 = 0.33 (Q1 over-stated, Q3's artifact reason fails on task order) |
| SR | 0.15 | 0.97 | 0.95 |
| DC | 0.15 | 1.00 | 1.00 |
| SC | 0.15 | 1.00 | 1.00 |
| quant_score | | 0.862 | 0.675 |

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

| Dimension (5 criteria each) | Variant 1 met | Variant 2 met | Evidence anchor |
|---|---|---|---|
| Completeness | 4 | 3 | V1 lacks Q2; V2 lacks A2, A3, A4 |
| Correctness | 4 | 4 | V1: A1 grade, A3 wording; V2: Q1 scope, Q3 reason |
| Structure | 5 | 5 | both follow the brief's card shape |
| Clarity | 5 | 5 | each finding has claim, citations, consequence |
| Risk coverage | 4 | 3 | V1 covers the live-run failure modes; V2 misses them |
| Invariant and edge-case coverage | 4 | 3 | V1: push kinds, fixture cycles; V2: execution-versus-parser gate |
| **Subtotal (of 30)** | **26** | **23** | |
| qual_score | 0.867 | 0.767 | |

Edge-case floor (needs at least 1 of 5): Variant 1 4/5, Variant 2 3/5; both eligible as base.

## Combined Scoring

| | Variant 1 | Variant 2 |
|---|---|---|
| 0.50 x quant + 0.50 x qual | **0.865** | 0.721 |

Margin: 14.4 percentage points, above the 5 percent tiebreaker band; no tiebreaker applied.

## Selected Base: Variant 1 (reviewer 1, analyzer, opus alias)

Selection rationale: it carries five of the six merged findings and the most live-run risk coverage. Strengths to preserve: A2, A3, A4, A6 to A9 and the `inferred` flags.

Strengths to incorporate from Variant 2: Q2 (the Tasks 10 and 11 cap-sensitivity claims), Q3's grade (Blocking (Decision)), and the observation that the coverage extraction has no row for `source.md:11`'s submission sentence (X-002).

Debate outcomes that change base content: A5 raised from Medium to Blocking (Decision); A1 lowered from Blocking (Missing) to Medium; A4 lowered from Medium to Note. From the invariant probe: INV-008 and INV-009 added as Medium; INV-002 added as a Note.
