# Tier 1 card calibration (Wave 1D), second review

Calibrator: `confidence-calibrator` on the `opus` alias, a class disjoint from the two reviewers (sonnet and haiku): `calibrator_diversity: full`. Card: `.dev/reflect/pre-designSpecRev1-20261211172120/t1-card.md`.

| Dimension | Score |
|---|---|
| Citation grounding | 0.75 |
| Coverage completeness | 0.85 |
| Deviation-classification clarity | 0.60 |
| Risk surface coverage | 0.65 |
| Recommendation actionability | 0.80 |
| **C (mean)** | **0.73** |

Self-reported 0.72; calibrated 0.73. Recommendation ESCALATE (C below 0.85); the tier was already forced to 2 by the parsed-sparse pre-filter and rule 4.

Faults the calibrator found in the card (not acted on beyond noting, because Tier 2 is forced and the card only seeds the reviewer briefs): the SPEC section 13 line range was wrong (the section is at SPEC:428-458, not 429-470); the pre-review self-check bullet and the gate-counts sentence cite no file (the ruff and shellcheck facts were observed by running the commands in this session, and are recorded in the plan's Task 13 and in SPEC correction 8); the `[INFERRED]` bullet's stated reason was loose; and `coverage.json` lists some dropped ids that also appear in the unmatched list because the inference agent's ids and the matrix's renumbered ids share labels (as in the first review).
