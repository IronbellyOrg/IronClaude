# Calibration: reviewer-1 card (blind, fresh sonnet-class instance "calibrator-r1")

Source: reply of the confidence-calibrator agent (its reply was truncated in the teammate message during the F1 per-finding paragraph; the scores, the spot-check and the F1 confidence are complete).

| Dimension | Score | Evidence |
|---|---|---|
| Citation grounding | 0.92 | Every file:line read matched the card; the only uncited claim in a finding is "a merged pull request often closes its issue". |
| Coverage completeness | 0.80 | Maps each source requirement to a task and checks the pin tests and the three fake-gh cases; missed the "failed read versus ok false" ambiguity and does not say whether the coordinator skill text was checked. |
| Deviation-classification clarity | 0.90 | One grade and a rationale per finding; F1 Medium is defensible but arguable. |
| Risk surface coverage | 0.78 | F1 is a real interaction risk; pin-test blast radius covered in detail; missed the exit-code overlap and the "once" semantics. |
| Recommendation actionability | 0.72 | F2 names the helper; F1 names no concrete fix or file change. |

calibrated confidence C = 0.82 (mean of 0.92, 0.80, 0.90, 0.78, 0.72). Self-reported confidence: not received.
Spot-check: all citations matched (WORKER-CONTRACT.md:449 and :453, design note :197, test_worker_contract.py 4391 to 5008, test_claim_status.py 170 / 238 / 258 / 128, cli.py 877 and 912 to 913, claim_status.py 78 to 87). Not checked: the card's claim about `_duties()` and that wake.md is a placeholder.
Per-finding confidence: F1 (Medium) 0.70: the mechanism is real, line 449 sends the hand-back instruction through the same send as a continuation. F2 (Note): not received (truncated).
