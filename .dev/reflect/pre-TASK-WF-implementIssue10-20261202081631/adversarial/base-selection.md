# Base Selection

Limits, stated plainly: the variants are reviewer cards, not specifications, so the 5 quantitative metrics (requirement coverage, internal consistency, specificity ratio, dependency completeness, section coverage) are computed over each card's findings and are orchestrator estimates, not a script run. The 30-criterion qualitative rubric and the dual-pass position-bias check were NOT run; the blind calibrator score C stands in for the qualitative layer. This is a deviation from the adversarial protocol, recorded in merge-log.md.

## Quantitative Scoring (50% weight, estimated)

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|--------|--------|-----------|-----------|-----------|
| Requirement coverage (source rows INF-001..005 touched by a finding or a statement of what was checked) | 0.30 | 0.60 | 0.40 | 0.80 |
| Internal consistency (1 minus self-contradiction) | 0.25 | 1.00 | 0.60 (Blocking grade contradicted by its own evidence) | 1.00 |
| Specificity ratio (cited findings over all findings) | 0.15 | 1.00 | 1.00 | 1.00 |
| Dependency completeness | 0.15 | 0.90 | 0.80 | 0.90 |
| Section coverage (tasks 1 to 6 touched) | 0.15 | 0.50 | 0.17 | 0.83 |
| quant_score | | 0.78 | 0.59 | 0.91 |

## Qualitative Scoring (50% weight, blind calibrator C as stand-in)

| | Variant 1 | Variant 2 | Variant 3 |
|---|---|---|---|
| C | 0.66 | 0.47 | 0.77 |

## Combined Scoring

| | Variant 1 | Variant 2 | Variant 3 |
|---|---|---|---|
| 0.5 quant + 0.5 qual | 0.72 | 0.53 | 0.84 |

Margin between the top two: 0.12 (above the 0.05 tiebreak band; no tiebreaker applied).

## Selected Base: Variant 3 (refactorer, opus class)

- Rationale: widest task coverage (Tasks 1 to 5 audited), four unique findings that survived the debate (C-006 Medium; C-007, C-008, tier-file isolation as Notes), highest calibrated score.
- Strengths to preserve: findings with file:line, the pin analysis of the prompt file.
- Strengths to incorporate from Variant 1: the ledger trace proving exits 10, 10, 11 (C-001 closing evidence), C-005 scope statement, C-003 A_S2 location. From Variant 2: C-001's surface-rule observation as the one-line fixture note.
