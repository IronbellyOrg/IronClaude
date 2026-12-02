# Base Selection: issue 772 stage flow

Scoring was done by the orchestrator by hand from the variant text, with the counts shown. It is an estimate, not a script result.

## Quantitative Scoring (50% weight)

Source requirements used for RC: the five success criteria of `seed-brief.md` (four owner questions with options and a recommendation; every issue claim marked still true, changed or gone; one meaning of Full; a place and shape for the stage-claim check with the Spec route kept; the relaunch fix per Status).

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 | Computation |
|---|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 1.00 | 1.00 | 0.70 | V1 5 of 5; V2 5 of 5; V3 3 of 5 plus 2 half (no per-claim table, no concrete check shape) = 3.5 of 5 |
| Internal consistency (IC) | 0.25 | 0.96 | 0.97 | 0.96 | About 30 claims each; V1 one conflict (R-T1 sounds unconditional, section 9 hedges it); V2 one; V3 one (cites a file header as test evidence) |
| Specificity (SR) | 0.15 | 0.93 | 0.92 | 0.80 | Exact replacement text and file:line (V1, V2); more "shall" statements, fewer exact sentences (V3) |
| Dependency completeness (DC) | 0.15 | 0.95 | 0.95 | 0.90 | V3 mixes A1/B1 labels with numbers 3 to 7 |
| Section coverage (SC) | 0.15 | 1.00 | 0.50 | 0.80 | H2 sections: V1 10, V2 5, V3 8 (max 10) |
| **quant_score** | | **0.972** | **0.898** | **0.825** | RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15 |

## Qualitative Scoring (50% weight): additive binary rubric

Counts met per dimension, with the deciding evidence:

| Dimension (5 criteria each) | Variant 1 | Variant 2 | Variant 3 | Evidence |
|---|---|---|---|---|
| Completeness | 5 | 4 | 3 | V2 has no Plan-clash fix; V3 has no Full Submit definition and no stale-text finding |
| Correctness | 3 | 3 | 4 | V1: check site skipped for kept prompts and level none, unconditional continuation; V2: "start a new claim by hand" is false (`WORKER-CONTRACT.md:341,364`); V3: fewest wrong facts |
| Structure | 5 | 4 | 3 | V1 sections 1 to 10 with tables; V3 mixed numbering |
| Clarity | 5 | 4 | 3 | V1 and V2 give exact sentences; V3 gives goals |
| Risk coverage | 4 | 4 | 5 | V3 states the store, adoption key and operational limits |
| Invariant and edge-case coverage | 3 | 3 | 5 | V3 separates record states, replay and collision; V1 and V2 each missed one bypass path |
| **Total met of 30** | **25** | **22** | **23** | |
| **qual_score** | **0.833** | **0.733** | **0.767** | |

Edge-case floor (at least 1 of 5): all three variants pass.

## Position-Bias Mitigation

Not run as two independent passes. The scoring above is one pass in input order by one evaluator. This is recorded as a limitation. The lead of Variant 1 is 8.7 points, above the 5-point tiebreak band, so a position flip is unlikely to change the base.

## Combined Scoring

| Variant | Quant (x 0.50) | Qual (x 0.50) | Final |
|---|---|---|---|
| Variant 1 (opus:architect) | 0.486 | 0.417 | **0.903** |
| Variant 2 (sonnet:analyzer) | 0.449 | 0.367 | 0.816 |
| Variant 3 (haiku:backend) | 0.413 | 0.383 | 0.796 |

Margin between the top two: 8.7 points. Tiebreaker: not applied.

## Selected Base: Variant 1 (opus:architect)

- Rationale: highest score, the only spec with exact replacement text for every wording fix, a closed list of failure reasons, a per-requirement file and test list, and the complete section structure.
- Strengths to preserve: the facts table (section 1, extended with Variant 2's root causes), the option tables, exact sentences for the relaunch line, the Plan clash and Full, the chain-table coupling test, the out-of-scope list.
- Strengths to incorporate from the others, and corrections to the base that the debate forced: listed in `refactor-plan.md`.
