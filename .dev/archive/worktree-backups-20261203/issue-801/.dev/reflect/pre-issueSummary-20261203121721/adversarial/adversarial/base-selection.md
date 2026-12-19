# Base Selection

Abbreviated at depth quick; deviations from the full protocol are listed at the end.

## Quantitative Scoring (50% weight)
Computed by the orchestrator from the three cards (counts, not judgment).
| Metric (weight) | V1 | V2 | V3 |
|---|---|---|---|
| Requirement coverage (0.30): INF-001..005 marked covered, with evidence | 5/5 = 1.00 | 5/5 = 1.00 (evidence shown for 3 tasks, per calibrator) | 5/5 = 1.00 |
| Internal consistency (0.25): 1 - contradictions/claims | 0.85 (grades F3 Medium then calls it a direct reading) | 1.00 (no internal contradiction) | 0.95 (F3 graded Medium, text says "not a conflict") |
| Specificity ratio (0.15): cited claims / claims | 0.90 | 0.60 (2 of 4 claims [INFERRED]) | 0.95 |
| Dependency completeness (0.15): references resolved | 0.80 (cites "Tier 1 weakness A/B" without saying what) | 0.90 | 0.85 ("Tier 1 weakness C" not in the card) |
| Section coverage (0.15): H2 sections | 1.00 | 0.67 | 1.00 |
| **quant_score** | **0.91** | **0.85** | **0.95** |

## Qualitative Scoring (50% weight)
Calibrated card means from the blind calibrators (stand-in for the 30-criterion rubric): V1 0.68, V2 0.62, V3 0.82.
Edge-case floor (invariant and edge-case coverage at least 1/5): V1 meets it (existing-test scan check), V2 meets it, V3 meets it.

## Position-Bias Mitigation
Reverse-order second pass not run (see deviations).

## Combined Scoring
| Variant | 0.5 x quant | 0.5 x qual | Final |
|---|---|---|---|
| V1 | 0.455 | 0.340 | 0.795 |
| V2 | 0.425 | 0.310 | 0.735 |
| V3 | 0.475 | 0.410 | 0.885 |
Margin V3 over V1: 9.0 points; no tiebreaker needed.

## Selected Base: Variant 3 (refactorer, opus-class)
- Rationale: only card that cross-read the plan against WC-3, WC-17, WC-18 item 5 and the contract's approval routes; found the one defect the other advocates conceded (C-002) and the one wording mismatch all conceded (C-007).
- Strengths to preserve: F1 (C-002), F2 (C-007), the "clean" checklist of scans.
- Strengths to incorporate: V1's F1 span-risk for the Task 5 order test (as a Note) and V1's F5 check that WC-21 must not repeat the WC-16 cap sentence; V2's explicit [INFERRED] tagging of unverified test predictions.

## Severity ruling (Blocking rule of the review)
C-002 / V3 F1 is graded Blocking: correcting Task 2 changes a required behavior (a decision or approval question must still reach the person) and the spec names the human-approval limit (source.md:12); V1's argument that the plan's outcome rule already routes unanswered questions to the person does not cover a question that docs or issue text can "answer" (Task 2 says it is then not escalated). C-007 is Medium (a real mismatch with WORKER-CONTRACT.md:300, :367, :417 that changes a quoted limit). C-003, C-004, C-005, C-008 are Notes.

## Deviations from the full protocol (quick depth, this run)
- Reverse-order position-bias pass not run; scores come from one pass.
- The 30-criterion rubric was replaced by the blind calibration means.
- Rounds 2, 2.5 and 3 skipped by depth=quick.
