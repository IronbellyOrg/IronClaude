# Tier 1 card calibration (blind, class sonnet)

calibrator_class: sonnet
calibrator_diversity: full   # reviewers are haiku and opus; sonnet is also the executor class (noted, not a reviewer collision)
citation_grounding: 0.93
coverage_completeness: 0.78
deviation_classification_clarity: 0.60
risk_surface_coverage: 0.90
recommendation_actionability: 0.90
C: 0.82
calibrator_recommendation: ESCALATE
spot_checks: 11 citations held; unverified by the calibrator (read-only, no search): in-flight-cap negative claim, "21 files" count, issue-watcher.md:727 "77 names"; the card itself admits SPEC.md:235 was not read.
notes: the card uses severity labels, not the four deviation labels, hence dimension 3; F-01 is a defect copied from the spec; reduction of S_dev_density from 0.39 to 0.04 rests on the card's own manual reading.
