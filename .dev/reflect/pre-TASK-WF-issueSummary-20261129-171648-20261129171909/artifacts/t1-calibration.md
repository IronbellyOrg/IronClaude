# Calibration Report

**Card under calibration**: ../coverage-card.md
**Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier**: 1

## Per-dimension scores

| Dimension | Score | Calibrator reason |
|---|---|---|
| Citation grounding | 0.90 | About 20 spot-checked citations match; three claims are tagged inferred. |
| Coverage completeness | 0.75 | All 49 rows judged, but mechanical union coverage is 0.47 and parsed denominator absent. |
| Deviation-classification clarity | 0.50 | Card labels findings by severity rather than rubric categories. |
| Risk surface coverage | 0.90 | Covers regression candidate, test coupling, shared-file overlap and evidence limits. |
| Recommendation actionability | 0.90 | Exact files/tests/checks named, with two optional model-name-rule choices. |

Arithmetic mean: 0.79. Requested calibrator class opus, separate from the T1 author's requested sonnet class; backend identities were not independently observed.

## Escalation

ESCALATE: low_confidence. Score below 0.85 and mechanical density 0.5306 exceed the escalation thresholds. Sparse-label pre-filter independently requires Tier 2. The card's proportionality suggestion cannot override the rubric.

## Notes

Static source comparison only; no tests or runtime proof. Calibrator could not independently recompute the hypothetical post-edit hash or prove no other consumer uses it. GitHub decision links could not be opened with its Read-only tools. No timestamp or structural-assertion inputs supplied. Five-dimensional reflect scoring used, not the six-dimensional troubleshoot formula.
