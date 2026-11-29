# Calibration Report

**Card under calibration:** reviewer-1.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2
**Calibrator diversity:** degraded; backend unknown

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.85 | All six findings match cited source; shorthand citations and INF/pre-start claims less directly traced. |
| Coverage completeness | 0.70 | All tasks and constraints reached, but seven-row coverage asserted without mapping. |
| Deviation-classification clarity | 0.65 | Drift used even on story-covered or harmless reserve concerns; grade terminology inconsistent. |
| Risk surface coverage | 0.80 | Sync incompatibility, Terra omission, reserved path and worker capability risks identified. |
| Recommendation actionability | 0.65 | F1 and F5 concrete; other gaps lack precise correction/verifier. |

## Stage-2 trace

Mean=(0.85+0.70+0.65+0.80+0.65)/5=0.73. Five-dimension reflection mean, no troubleshoot gates/caps. No assertions_path. ESCALATE weighting. No self-reported confidence. All reviewer alias classes used, so degraded calibrator diversity, no actual backend claim.

## Evidence and grades

F1 supported by Makefile218-226 (extra project agent has no src file),126-130 (sync only copies),350-352 (exit1), plan29 preserving scratch and60 requiring sync checks. It assumes scratch project definitions stay under .claude/agents, the plain reading; not live-reproduced. F2 source16/20 and story23/59 match. F3 start-only gate in source21/story15 matches, but [] itself not cited. F4 picker.show lacks Terra, one_million_context includes it, Ember reviewseat only; alias builder models361-378 matches. F5 spec194/342/363 has campaign slots, not src; existence guard policy246-249 matches. F6 workers have Bash/Write; test_implement_launch_alias29-31 comment becomes stale with fable. Golden hash also appears in encoded fixture strings, not only a top-level field; this is observation, no added finding.

## Recommendation

Only F1 remains blocking as originally graded. F2-F6 stay nonblocking and must not trigger fixes. Calibration confirmed source reading, not an executed sync failure or live agent discovery. Parent persisted returned read-only report.
