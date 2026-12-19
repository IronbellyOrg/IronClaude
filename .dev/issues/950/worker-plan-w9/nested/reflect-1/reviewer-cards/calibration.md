# Blind calibration of the reviewer cards (confidence-calibrator agents, sonnet class; persisted by the orchestrator)

calibrator_model_class: sonnet; reviewer classes: sonnet (reviewer 1), haiku (reviewer 2). calibrator_diversity: degraded (the only disjoint class is opus, which the owner's standing rule forbids selecting automatically; the calibrator shares a class with reviewer 1).

## Reviewer 1 card (analyzer): C = 0.79
Citation grounding 0.90; coverage completeness 0.80; finding-grade clarity 0.65; risk surface coverage 0.70; recommendation actionability 0.90. Calibrator notes: F1's header describes a different problem from its body and is graded Medium although its own consequence line says nothing named rests on it. Unverified by the calibrator: the contract-reader grep claim, several test line numbers (25, 144, 212-222, 456, 554, 921) and the exact-two-tests selector claim.

## Reviewer 2 card (qa): C = 0.75
Citation grounding 0.88; coverage completeness 0.85; grade clarity 0.55; risk surface coverage 0.65; recommendation actionability 0.80. Calibrator notes: each finding carries two grade words ("Blocking (Decision)" in the text, MEDIUM in the table); both fit Medium better than Blocking; the `_check_rule` cite is off by one (861-867); the card's self-confidence 0.91 is about 0.16 above the calibrated score; the INF ids are not in any file the calibrator was given.

## Distilled candidate verdicts (Step 3D)
Both cards converge on one issue (the per-task `git diff` acceptance lines of Tasks 1 and 2 cannot be met as written when nothing is committed): grade disputed (Medium in reviewer 1, Blocking-and-MEDIUM in reviewer 2). Reviewer 1 alone raises the unnamed test functions of Tasks 4 to 6 (Medium). Reviewer 2 alone raises Task 6's overclaim that phrase checks prove byte-for-byte preservation (grade disputed). Both cards found no defect in the S13 row text, the insertion points or the RULE_PHRASES mechanics.
