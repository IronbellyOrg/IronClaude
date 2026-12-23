# Tier 1 card calibration (blind, class sonnet)

calibrator_class: sonnet
calibrator_diversity: full   # reviewers are haiku and opus; sonnet is also the executor class (noted, not a reviewer collision)
citation_grounding: 0.95
coverage_completeness: 0.85
deviation_classification_clarity: 0.90
risk_surface_coverage: 0.92
recommendation_actionability: 0.95
C: 0.91
calibrator_recommendation: ACCEPT
spot_checks: 12 citations held (High finding F-01 at test_cycle.py:10656-10669, plan 123, cycle.py:2150-2179; F-02 at test_record.py:424, :459, :467; F-03 at cycle.py:1348, record.py:657-659; F-04, F-05, F-06 citations). Unverified by the calibrator: source.md lines 20-21 and 25, the _w13_seed internals, citations of F-07 to F-15.
notes: the calibrator accepts the card (C 0.91) but flags coverage as the weakest dimension (union coverage 0.41, S_dev_density 0.59 by script, 0.14 by hand). The card uses High/Medium/Low labels, not the four deviation classes, hence dimension 3.
