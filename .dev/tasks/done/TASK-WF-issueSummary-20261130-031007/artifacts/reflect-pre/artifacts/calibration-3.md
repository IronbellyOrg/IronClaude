# Calibration Report

**Card under calibration:** ../reviewer-cards/reviewer-3.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2
**Calibrator diversity:** degraded (all available requested classes are reviewers; backend identities unverified)

## Per-dimension scores

| Dimension | Score | Returned justification |
|---|---|---|
| Citation grounding | 0.90 | All 15 checked citation groups match; several supporting negative claims lack search evidence. |
| Coverage completeness | 0.85 | Declared 28-unit slice is internally counted; coverage inventory was not independently compared. |
| Deviation-classification clarity | 0.80 | Rows 1-3 have substantive mechanisms; row 4 is advice rather than a deviation and severity vocabulary is mixed. |
| Risk surface coverage | 0.85 | False deployed-slot claims, stale current Status cells and picker ordering are traced; external window conflict remains outside the calibrator's inspection. |
| Recommendation actionability | 0.75 | Targets are cited but fixes and pass conditions are mostly implied. |

## Score trace

C = (0.90 + 0.85 + 0.80 + 0.85 + 0.75) / 5 = 0.83. Five reflection dimensions, arithmetic mean only. No troubleshooting gates or caps. No now_iso, assertions_path or card_mtime supplied.

## Confidence and recommendation

- Calibrated C: 0.83; card has no numeric self-score.
- ESCALATE / low_confidence because C < 0.85; this Tier 2 score reduces debate weight, not automatically the plan verdict.
- Reviewer classes consume all available requested classes, so calibrator diversity is degraded. Backend identities remain unverified.

## Evidence checks and limits

- Returned report checked plan lines 31, 47, 49, 54, 56; source lines 19, 21, 40, 53; MODEL-TIERS lines 11-12, 98-100, 117-118; retry line 162; README line 688; proxy lines 363-366; existing live7 and cache helpers; and HEAD's merged issue-922 commit. Fifteen citation groups matched.
- Rows 1-3 were substantive; row 4 was pointer-only advice. The gateway observation supporting the proposed T1 F1 downgrade was not checked by this calibrator.
- Not checked: remaining MODEL-TIERS ranges, README 629/641, live7 reference 50, proxy 419-426, loader 233-244, mirror/golden tests, gateway observations or coverage JSON.
- No tests or source mutations ran. Parent persists the returned scores and limits; the reviewer card remains unchanged.
