# Tier 1 card calibration (Wave 1D)

Calibrator: `confidence-calibrator` agent run on the `opus` alias (claude-gw-tier1a), a class disjoint from the two reviewers (sonnet and haiku). `calibrator_diversity: full`. Card: `.dev/reflect/pre-designSpec-20261211162724/t1-card.md` (first version; the card was afterwards corrected for the faults named under "Faults the calibrator found" and extended with the plugin-copy finding and the design's named risks. It was not re-calibrated).

| Dimension | Score |
|---|---|
| Citation grounding | 0.85 |
| Coverage completeness | 0.80 |
| Deviation-classification clarity | 0.35 |
| Risk surface coverage | 0.55 |
| Recommendation actionability | 0.90 |
| **C (mean of five)** | **0.69** |

Self-reported confidence 0.74; calibrated 0.69; delta -0.05. Recommendation: ESCALATE (`low_confidence`, since C is below 0.85).

## Faults the calibrator found

- The card said a search of the plan for "send" finds only PLAN:21 and PLAN:82. The word occurs only at PLAN:162. Corrected in the card; the gap itself stands.
- The card cited SPEC:306-329 and SPEC:391-402 for decisions some of which sit elsewhere. Loose citation, not false.
- "About 40 cases" was an estimate.
- The card did not use the 4-category deviation taxonomy. That taxonomy is for post-execution runs (UC-2); a pre-execution plan review has no executed work to classify, so the card uses severity and Grounded or `[INFERRED]` tags instead. The low score on this dimension is therefore not acted on.
- The card left out the design's own decisive risks (SPEC:398, SPEC:406) and missed that tracked plugin copies of `PROVENANCE.md`, `settle.sh`, `refs/` and `templates/` exist and only Task 5 rebuilds them. Both added to the card.
- `coverage.json` counts 70 union rows (5 parsed + 65 inferred) and separately lists 15 dropped rows; the dropped rows are not in the 70. The calibrator saw three ids (INF-013, INF-014, INF-023) in both the dropped list and the unmatched list. They are different rows: the dropped list uses the inference agent's own ids, while the matrix renumbers the kept rows from INF-001, so one label names two rows. The matrix and `inferred-requirements.md` use the renumbered ids.
