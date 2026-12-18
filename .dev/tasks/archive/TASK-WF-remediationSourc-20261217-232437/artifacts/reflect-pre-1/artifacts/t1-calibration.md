# Blind calibration of the Tier 1 card (confidence-calibrator, received 2026-12-17)

| Dimension | Score |
|---|---|
| Citation grounding | 0.88 |
| Coverage completeness | 0.70 |
| Deviation-classification clarity | 0.50 |
| Risk surface coverage | 0.65 |
| Recommendation actionability | 0.45 |

calibrated_confidence = 0.64 (mean 3.18 / 5 = 0.636). calibrator_diversity at this step: not applicable (the Tier 1 card has no reviewer class; the calibrator ran on the default agent model).

Calibrator notes (condensed from its reply):
- All citations it checked match (`source.md:24-27, 30, 33`; `report.py:886-887`; `test_watch_contract.py:32-48`; `models.py:282`; `changes.py:36-38, 238-244, 305-308`; `observation.py:132-143, 52-59, 280-283`; the tasklist has no `REQ-`). It did not read `codegraph-grounding.md` or `coverage-matrix.md`.
- Quote of Task 3 in card finding F2 stops early: the plan says the pin stays at "the classifier test above and the contract test above, and the pull request says so". The argument does not depend on the cut part.
- Gaps it names: the card uses severity labels instead of the rubric's categories (Aligned, Refinement, Drift, Regression); no blast-radius reasoning for a false seed hiding genuinely unread rows; does not mention the spec's pipeline-hardening verdict `blocked` (`source.md:49-51`); recommendations are thin (F1 to F4 do not say what to change).

Use: C = 0.64 (below 0.85). It cannot stop the run at Tier 1 (rule 6), and the parse-density pre-filter (parsed-sparse) already forbids a Tier 1 stop.
