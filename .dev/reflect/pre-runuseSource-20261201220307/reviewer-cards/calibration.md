# Blind calibration results (Wave 3C), persisted by the orchestrator from the calibrator agents' replies

calibrator class: sonnet (confidence-calibrator agent, one independent instance per card, no formation context)
reviewer classes: card 1 opus, card 2 haiku (executor class sonnet removed from the pool)
calibrator_diversity: degraded (calibrator class is disjoint from the reviewer classes, but equals the executor class; the three-way partition cannot be made disjoint with three aliases and N=2)
tier-1 card (Wave 1D): C = 0.60 (0.80, 0.72, 0.40, 0.65, 0.45), escalate yes

## Card 1 (opus, analyzer): C = 0.84
Dimensions: citation grounding 0.90, coverage completeness 0.80, deviation-classification clarity 0.85, risk surface coverage 0.85, recommendation actionability 0.80.
Per-finding confidence that the evidence supports claim and grade: F1 0.90, F2 0.80, F3 0.85, F4 0.90, F5 0.85, F6 0.55, F7 0.90, F8 0.80, F9 0.50, F10 0.70.
Calibrator notes: F1's "Observation contains serve" strand is weak (those lines need "orca " too); F6 Medium is generous for an inferred risk.

## Card 2 (haiku, qa): C = 0.78
Dimensions: citation grounding 0.90, coverage completeness 0.88, deviation-classification clarity 0.75, risk surface coverage 0.70, recommendation actionability 0.65.
Per-finding confidence: F1 0.65 (claim about 0.85, Blocking grade about 0.55: source line 60 says only "contains the guard step"), F2 0.85.
