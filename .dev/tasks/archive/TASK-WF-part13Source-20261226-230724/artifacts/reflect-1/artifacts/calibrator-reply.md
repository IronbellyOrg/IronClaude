# Blind calibration of the first-tier card (confidence-calibrator agent, sonnet alias)

Saved by the orchestrating session from the agent's reply of 2026-12-26T23:20Z. The agent read only `reflection-card.yaml` and lines 9 to 83 of the rubric.

## Scores

| Rubric dimension | Score | Reason |
|---|---|---|
| Citation grounding | 0.92 | Nearly every claim has a file and line, but "12 lines all present" and the reference-search risk bullet cite only partly or not at all. |
| Coverage completeness | 0.91 | All 12 inferred lines are said to be accounted for (11 matched by wording, 1 by reading), but none were parsed and there is no per-line table. |
| Deviation-classification clarity | 0.86 | Each item has one label, but "note 3" sits under "refinement" and has no matching finding under that name, and task-to-deliverable mapping is a bulk statement. |
| Risk surface coverage | 0.80 | Includes reach and reader checks, but says little about upgrade states (copy switched off, catalog partly edited, removal of the only unpinned-copy advice). |
| Recommendation actionability | 0.87 | The repairs for findings 1 to 4 name lines and a change; few give a pass/fail check, and notes 5, 6 and 8 give no action. |

Average: 0.87. No cap applies.

## Per finding

| Finding | Confidence it is real | Comment |
|---|---|---|
| F1 | 0.85 | The mechanism hangs together. "Blocking" is right: 0.90. A planned acceptance check could not pass. |
| F2 | 0.90 | A hyphen pattern cannot match underscores. Medium is fair. |
| F3 | 0.75 | Rests on the catalog being written only under one condition, which the calibrator did not check. |
| F4 | 0.80 | Real gap, low harm. |
| F5 | 0.85 | A note. |
| F6 | 0.75 | Wording only. |
| F7 | 0.70 | Real ambiguity, no build effect. |
| F8 | 0.90 | Possibly under-graded: a whole task, outside the five deliverables, hangs on it. |

## What the card missed or should have checked

1. Whether other tests besides the one in finding 1 break after task 1 (the other test lines that use the removed names).
2. What a user with the unpinned copy on is told once task 2 removes the advice, and whether the source wants that.
3. Whether the proposed repair (moving the test removal into task 1) leaves installer code untested or other tests failing between tasks.
4. Whether task 3 is scope added without approval, and whether the keep rule also covers a settings entry set to off.
5. Whether the project copy and plugin mirror need syncing, and whether any docs besides the two named mention the plugin (the closing search would catch only the hyphen spelling).

## Escalate?

No. The average is above the 0.85 line and the one blocking finding is specific and cheap to fix; confirm finding 3 during the repair pass.
