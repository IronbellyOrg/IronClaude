# Calibration: reviewer-2 card (blind, fresh sonnet-class instance "calibrator-r2")

Source: reply of the confidence-calibrator agent (its reply was truncated in the teammate message at the end of the QA-1 per-finding paragraph; the scores, the spot-check and the QA-1 confidences are complete).

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.85 | The QA-1 citation and quote match the plan; one claim ("compared the coverage matrix ... three unmatched rows") cannot be checked from the plan file alone. |
| Coverage completeness | 0.80 | Read the plan, source, both test files and cli.py; does not say whether other copies of the Wake order text exist. |
| Deviation-classification clarity | 0.45 | One finding, one grade, one rationale, but the Blocking grade is doubtful and the card never weighs the plan's own acceptance line that names the test file against it. |
| Risk surface coverage | 0.55 | Reports one conflict inside the plan and no risk from the new sentence (the "once" mechanism, other tests pinning Wake order text). |
| Recommendation actionability | 0.60 | Names the target (the Constraints line) but no success criterion; the fix is a one-line wording change. |

calibrated confidence C = 0.65 (mean of 0.85, 0.80, 0.45, 0.55, 0.60). Self-reported: 0.92.
Spot-check: no citation wrong. Plan lines 20, 43, 48 match; contract :453 and design note :197 are the Wake order bullets; test_worker_contract.py 4853 to 4865, 4943, 4948 and test_claim_status.py 170 / 238 / 258 match; cli.py:912 to 913 exits with `_EXIT_REFUSED` (= 1).
Per-finding confidence: QA-1: 0.90 that the two statements conflict when read literally; 0.20 that the Blocking grade is right. The plan's own Constraints and acceptance criteria name `tests/skills/test_worker_contract.py` as an expected changed file, and line 20's stated purpose is the `.claude/` copies, so an executor would still edit the test: the defect is wording, which grades Note or Medium, not Blocking.
