# Blind calibration of the review cards

Calibrator: confidence-calibrator agent on the sonnet class for every call. All three reviewer classes (sonnet, haiku, opus) were in use and no other class was available, so the disjoint-set rule could not be met: `calibrator_diversity: degraded`.

| Card | Citation grounding | Coverage completeness | Classification clarity | Risk surface | Actionability | Mean |
|------|-------------------|-----------------------|------------------------|--------------|----------------|------|
| Tier 1 card (t1-card.md) | 0.90 | 0.75 | 0.50 | 0.60 | 0.60 | 0.67 |
| Reviewer 1 | 0.92 | 0.78 | 0.85 | 0.78 | 0.88 | 0.84 |
| Reviewer 2 | 0.90 | 0.65 | 0.85 | 0.55 | 0.80 | 0.75 |
| Reviewer 3 | 0.90 | 0.80 | 0.85 | 0.80 | 0.85 | 0.84 |

Mean of the three reviewer cards: 0.81 (reported as `confidence_calibrated`).

Calibrator remarks worth keeping: reviewer 2's "27 spec units" does not match the 26 inferred rows (unexplained); reviewer 1 calls Task 15's test file the "same test file" as Task 16's, though they differ (the finding holds for ordering); reviewer 3's evidence line 416 only loosely supports its finding (dropped by the evidence validator).
