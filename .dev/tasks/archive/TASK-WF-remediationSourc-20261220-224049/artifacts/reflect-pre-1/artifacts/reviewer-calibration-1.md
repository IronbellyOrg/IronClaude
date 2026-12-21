# Calibration Report (reviewer 1 card, analyzer, sonnet)
Source: confidence-calibrator agent, persisted by the parent on receipt. Rubric: reflection-rubric.md (five dimensions, arithmetic mean). Structural assertions skipped (no assertions_path).

| Dimension | Score | Note |
|---|---|---|
| Citation grounding | 0.85 | all evidence entries match; R1-F1 cites probe_before.txt line 12, a control row, and the probe covers 6 of the 9 None cases (not blocked E-SOURCE-MISSING, blocked E-LEGACY, the blocked_question case); the card's claim that equal report folders give no contract at classify.py:739 is imprecise |
| Coverage completeness | 0.90 | all five tasks and acceptance bullets mapped; case counts 9 and 8 correct |
| Deviation-classification clarity | 0.60 | grade scheme only; "Necessary deviation or Authorized expansion" hedge in R1-F2 |
| Risk surface coverage | 0.85 | blast radius, mixed worktree, resume pin, stale contract text |
| Recommendation actionability | 0.85 | concrete targets; the reword relies on the probe covering all None cases |

Stage-2: mean 0.81, no gate or cap. **Calibrated: 0.81** (self-reported hint 0.60). **Verdict**: ESCALATE (low_confidence, C below 0.85; practical effect: weight this card lower, do not take its FAIL at face value).

Grade check: R1-F1 Blocking(Decision) NOT justified, Medium is right (a Decision is not needed; the spec has no fail-before requirement; the plan added it; fix is a rewording). R1-F2 Medium justified narrowly (stale governing text, no follow-up recorded). R1-F3 Note justified. Net: if R1-F1 is Medium the FAIL verdict is not supported.
