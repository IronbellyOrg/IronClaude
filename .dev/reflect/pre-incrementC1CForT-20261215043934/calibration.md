# Blind calibration

## T1 card (Wave 1D), calibrator class: opus (disjoint from reviewers sonnet and haiku; calibrator_diversity: full)

mean_C: 0.61 (citation grounding 0.85, coverage completeness 0.75, deviation-classification clarity 0.45, risk surface coverage 0.60, recommendation actionability 0.40). Verdict: ESCALATE to Tier 2.

Points the calibrator raised that the reviewers and the merge must settle:

- The card says INF-001 matches the plan's `Goal:` line; the wording is in the plan title (line 12). Card wording error, not a plan defect.
- The card says the plan's tasks end at line 150; they run to line 156. Card wording error.
- Whether Task 8's reword of the `refs/return-contract.md` row is Necessary (the brief's F-3 itself cites page line 255) or Drift.
- Whether Task 11 needs a commit-and-push step (the brief says "push the branch").
- Whether Task 11's test command should also run `tests/skills/test_iteration_plan_protocol.py`, because that module reads `data/error-codes.json` (plan grounding file lists it as a dependent).
- Whether Task 5's temporary edit (show a test fails, then undo) can leave a stray edit, and whether Task 11 accepting "failures that also occur on commit 1ba4ac196" is loose enough to hide a new failure.

## Reviewer cards (Wave 3C), calibrator class opus (reviewers sonnet and haiku; calibrator_diversity: full)

- Card 1 (analyzer, sonnet): C = 0.74. Per finding: F1 0.95, F2 0.92, F3 0.78, F4 0.85, F5 0.70, F6 0.80, F7 0.30, F8 0.80. Calibrator notes wrong line cites inside the card (test_data_files.py:186-187, :188-190, inputs.py:240/:252/:274-278); the plan-level claims stand.
- Card 2 (qa, haiku): C = 0.82. Per finding: F1 0.90, F2 0.92, F3 0.55, F4 0.75, F5 0.80, F6 0.60. Calibrator: F3 (stop on driver/design disagreement) is open to interpretation; F5 is literally true but the ban was aimed at writing commands. Card self-report names another vendor (identity_mismatch_suspected).
