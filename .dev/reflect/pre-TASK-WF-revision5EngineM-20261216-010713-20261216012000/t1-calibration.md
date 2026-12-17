# Blind calibration of the Tier 1 card (class opus, disjoint from the reviewer classes sonnet and haiku)

Calibrated confidence C = 0.61 (card self-grade 0.78 not used). Dimensions: citation grounding 0.75, coverage completeness 0.60, deviation-classification clarity 0.45, risk surface coverage 0.50, recommendation actionability 0.75. Recommendation: escalate (below 0.70).

Points the calibrator raised beyond the card (carried to the reviewers' scope and the merge):
- Source line 48 asks for a search of the tests for the old wording; only Task 8 (one file) and Task 12 (documents) search, so tests not named have no owner.
- Task 3's `engine tick --module asks` check also runs the sweep, which can touch Orca; the plan says no live Orca call.
- Task 1's acceptance depends on Task 5's tests.
- The `uv run python -I -c` check in Task 3 is called not needed in the source.

Not read by the calibrator: the code behind F1 and F2 (so those two stay to be confirmed by the reviewers).
