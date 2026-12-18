# Blind calibration of the three reviewer cards (confidence-calibrator, one agent per card, received 2026-12-17)

| Card | Persona / model class | Citation grounding | Coverage completeness | Classification clarity | Risk surface | Actionability | calibrated_confidence |
|---|---|---|---|---|---|---|---|
| reviewer-1-card.yaml | analyzer / sonnet | 0.93 | 0.80 | 0.65 | 0.82 | 0.92 | 0.82 |
| reviewer-2-card.yaml | qa / haiku | 0.93 | 0.72 | 0.50 | 0.60 | 0.88 | 0.73 |
| reviewer-3-card.yaml | refactorer / opus | 0.93 | 0.88 | 0.88 | 0.90 | 0.88 | 0.89 |

calibrator_diversity: degraded. The calibrator was the default `confidence-calibrator` agent; the three reviewer classes (sonnet, haiku, opus) cover every class this environment names, so no disjoint class exists (SKILL.md 11.3).

Notes from the calibrators (condensed):
- Card 1: no citation mismatch. Deducted for the hedged grade of A1 ("can be argued down", its own 0.55 confidence on that grade). Could not check source.md:30 and plan line cites (no path given in the card).
- Card 2: no citation mismatch. Raises Q1 (the producer pin) well; does not raise that Task 5 never asserts `unread_ticks` by name (coverage-matrix.md:25). Uses a different grade scale than the rubric's.
- Card 3: no wrong line number. R1's quote "one transcript session" is not word for word (the file says "A person session whose last words are an ask, so the sweep has one row", test_watch_contract.py:32). R2's Blocking grade sits uneasily beside the card's own note that the fix is "a one-line rewording".

Used by: the Wave 4 adversarial merge weighs each card by these calibrated scores, not by the reviewers' self-reported confidence (0.80, 0.96, 0.75).
