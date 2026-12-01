# Tier 1 calibration (confidence-calibrator, opus class, blind)

CALIBRATED_C: 0.73 (self-reported in the card: 0.74; delta -0.01)

| Dimension | Score | Note |
|---|---|---|
| Citation grounding | 0.75 | about 30 line citations checked, one claim (F2 premise) contradicted by its own cited line 137; "plan's reflect step" had no source |
| Coverage completeness | 0.65 | 22 of 56 (0.3929), parsed-sparse; lifted by the listed P0 gaps, all 7 verified |
| Deviation-classification clarity | 0.70 | F2 over-graded as Blocking, F7 under-graded as Note, docs conflict ungraded |
| Risk surface coverage | 0.70 | missed the data-exposure question at plan line 23 |
| Recommendation actionability | 0.85 | R1 to R4 name file:line and a check |

Mean = 0.73. No gated minimum or cap applies (reflection rubric has none). Calibrator class: opus (executor class sonnet, so executor and calibrator differ; no reviewers existed yet at Wave 1D).
The calibrator's reply was truncated by the harness after the Delta line; the table above is the part received. The orchestrator then corrected the card: F2 to Medium, F7 to Medium, added F8 (docs write, Note) and the data-exposure note. C is not re-scored for the corrected card.
