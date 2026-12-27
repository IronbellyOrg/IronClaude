# Blind calibration of the first-tier card (confidence-calibrator agent, sonnet alias)

Saved by the orchestrating session from the agent's reply of 2026-12-27T00:30Z. The agent was told to read only `reflection-card.yaml` and lines 9 to 83 of the rubric.

## Scores

| Rubric dimension | Score | Reason |
|---|---|---|
| Citation grounding | 0.88 | Findings cite lines; "all 16 covered" shows no mapping for 14, and the defaults file has no path. |
| Coverage completeness | 0.88 | The word match is 14/16 (0.875, under the 0.90 floor); the card says reading covers 16/16 but shows it only for the 2 misses. |
| Deviation-classification clarity | 0.75 | Deliverable 2 is both Aligned and Refinement; deliverable 1 and acceptance check 3 are in no class. |
| Risk surface coverage | 0.78 | Test-order and line-move risks are good; little on what changes for existing users. |
| Recommendation actionability | 0.82 | The F1 repair is concrete but has no success check; the F6 approval is not among the recommendations. |

Average: 0.82.

## Per finding

| Finding | Confidence | Comment |
|---|---|---|
| F1 | 0.75 | Likely real, Medium is fair; PLAN:111 may already mean that only the quoted sentences stay. |
| F2 | 0.75 | Real wording gap; Note is right if Constraints says what the card says. |
| F3 | 0.50 | Describes a checked non-problem, not a defect. |
| F4 | 0.75 | Plausible older inexact sentence; Note, outside this part. |
| F5 | 0.20 | Not a finding: it states no defect and no consequence. |
| F6 | 0.55 | Real open decision, but a Note undersells it: a refusal means redoing Step C, so it should be settled before the build. |

## What the card missed or should have checked

- What a rerun does for users who already have either copy, or both, switched on.
- Whether the change to the install list (`wanted`) alters other plugins (switched off by the user or opted out).
- Whether anything beyond the installer, its tests and the guide was searched for the plugin name.
- Why deliverable 1 and acceptance check 3 are absent from the classification.

## Escalate?

Yes, because 0.82 is under the rubric's 0.85 line (automatic). The calibrator saw no sign of a blocking defect.
