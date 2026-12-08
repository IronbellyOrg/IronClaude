# Calibration Report

**Card under calibration:** ../reviewer-cards/reviewer-1.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2
**Calibrator diversity:** degraded (all available requested classes are reviewers; backend identities unverified)

## Per-dimension scores

| Dimension | Score | Returned justification |
|---|---|---|
| Citation grounding | 0.85 | Checked citations match except external-window numbers attributed to plan lines 20/37 rather than source.md:51 and gateway-observations.json:28. Three search claims lack citations. |
| Coverage completeness | 0.70 | Approximate “about 20” count conflicts with 37 named IDs; no per-requirement table and no independent re-derivation of T1 omissions. Task 2 evidence/gates receive less attention. |
| Deviation-classification clarity | 0.80 | Notes are individually clear but category vocabulary and authorized-expansion count are inconsistent with the rubric. |
| Risk surface coverage | 0.85 | Cache, policy, frozen golden and historical-fixture risks covered; no detailed runtime mismatch reasoning while external defaults stay old. |
| Recommendation actionability | 0.75 | PASS needs no fix; fixture note has a pytest verifier, remote-version caveat has no concrete next action. |

## Score trace

C = (0.85 + 0.70 + 0.80 + 0.85 + 0.75) / 5 = 0.79. Five-dimension arithmetic mean only; no troubleshoot gates/caps. No now_iso or assertions_path supplied.

## Confidence and recommendation

- No numeric self-score inherited. Calibrated C: 0.79.
- ESCALATE / low_confidence because C < 0.85; for this Tier 2 card it is debate weighting, not a new plan-blocking verdict.
- Calibrator diversity degraded: all available requested classes are reviewers. Actual backend identities remain unverified.

## Evidence checks and limits

- Calibrator checked plan/source/model data, loader, alias-policy negatives and gateway observation references. It reported 13 matching citations and one wrong window pointer; the substance of the configured values remains true.
- Its reported checked ranges include tests/review/test_review_panel_reflect_profile.py:57-91; source.md:24,31,50,53; plan:20,29,33; ccsession-models.json:3,59,67,169,177; review-tiers.default.json:20; models.py:65,233-244,260; test_model_alias_policy.py:312-313; gateway-observations.json:9-10.
- Not verified by this read-only calibrator: the 56-old-ID hit count, version-pin search claim or agent-frontmatter consumer absence. It did not read the coverage JSON files.
- “About 20” versus 37 named IDs is an internal card inconsistency, not a discovered implementation defect.
- The card's PASS is reduced-weight evidence, not a product-completion claim. Missing optional timestamp, assertion and troubleshooting-specific inputs were recorded as absent, not invented.
