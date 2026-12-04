# Calibration 1 (confidence-calibrator, blind, on a short card summary written by the orchestrator)

Written by the orchestrator because the calibrator agent has no write tool; content is the agent's returned text.

Calibrated confidence: 0.80

| Dimension | Score | Basis |
|---|---|---|
| Citation grounding | 0.80 | Specific file:line citations; validator result pending; one inferred |
| Coverage completeness | 0.95 | 10 of 10 requirements mapped, coverage_degraded null |
| Deviation-classification clarity | 0.75 | Medium and Note reasoned, no formal deviation class |
| Risk surface coverage | 0.70 | Did not see drift between shell patterns and scanner (covered by Task 3 in the plan, left out of the summary) or grep -E portability |
| Recommendation actionability | 0.80 | Concrete next step; Task 3 scope question has no decision criterion |

Escalation recommendation: STOP at Tier 1 (agent), but the mean 0.80 is below the 0.85 floor of rubric rule 6, so the card must be re-graded on the full report before a tier is chosen.

Note: the input was a summary, not REPORT.md; calibration 2 follows on the final report.
