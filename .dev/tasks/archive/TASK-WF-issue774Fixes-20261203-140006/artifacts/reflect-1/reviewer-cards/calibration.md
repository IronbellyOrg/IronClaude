# Blind calibration of the review cards (regenerated plan)

Calibrator: confidence-calibrator agent on the sonnet class for every call (all reviewer classes were in use and no other class was available: `calibrator_diversity: degraded`).

| Card | Citation grounding | Coverage completeness | Classification clarity | Risk surface | Actionability | Mean |
|------|-------------------|-----------------------|------------------------|--------------|----------------|------|
| Tier 1 card (t1-card.md) | 0.90 | 0.85 | 0.55 | 0.65 | 0.50 | 0.69 |
| Reviewer 1 | 0.92 | 0.70 | 0.88 | 0.75 | 0.90 | 0.83 |
| Reviewer 2 | 0.95 | 0.80 | 0.80 | 0.50 | 0.55 | 0.72 |
| Reviewer 3 | 0.95 | 0.70 | 0.80 | 0.80 | 0.75 | 0.80 |

Mean of the three reviewer cards: 0.78 (reported as `confidence_calibrated`). Calibrator remarks worth keeping: reviewer 1 did not check Tasks 4 to 14; reviewer 2's PASS rests on thin risk coverage; reviewer 3 raised no findings on Tasks 4 and 6 to 15.
