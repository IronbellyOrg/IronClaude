# Calibration Report

**Card under calibration:** ../reviewer-cards/reviewer-2.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2
**Calibrator diversity:** degraded (all available requested classes are reviewers; backend identities unverified)

## Per-dimension scores

| Dimension | Score | Returned justification |
|---|---|---|
| Citation grounding | 0.55 | Three single-finding citations check out; broad substantive 48/48 PASS and checked-scope bullets lack per-row anchors. |
| Coverage completeness | 0.60 | All 47 rows plus one omitted route instruction were discussed, but the 27 mechanically unmatched rows receive topic-level rather than per-row semantic mapping. |
| Deviation-classification clarity | 0.70 | One Drift/Note/LOW item has a reason, but audit versus orchestration coverage and vocabulary are blurred. |
| Risk surface coverage | 0.50 | Runtime/deployment/context limits are excluded honestly, but no explicit risk register or constraint-only acceptance analysis is supplied. |
| Recommendation actionability | 0.65 | Proceed is actionable; recording the inventory note names no target/verifier. |

## Score trace

C = (0.55 + 0.60 + 0.70 + 0.50 + 0.65) / 5 = 0.60. Five reflection dimensions, arithmetic mean only; no troubleshooting gates. No now_iso or assertions_path supplied.

## Confidence and recommendation

- Card has no numeric self-score. Calibrated C: 0.60.
- ESCALATE / low_confidence because C < 0.85; for a Tier 2 card this is reduced debate weight, not an automatic blocking plan defect.
- S_dev_density 0.5745 is an independent routing signal outside this card's score.
- All reviewer requested classes are used, so calibrator diversity is degraded; actual backend identities unverified.

## Evidence checks and limits

- artifacts/coverage.json:52, source.md:41 and TASK-WF-issueSummary-20261130-031007.md:2-5 were independently Read and match the inventory-note claim. The matrix does not quote the quick-workflow route sentence; depth quick is already in the plan.
- The card calls 47 mappings fully adherent while the mechanical matcher reports 20; its explanation is semantic coverage beyond word overlap, but no per-row citations are supplied. This is an evidence-quality limit, not proof of an unmet product requirement.
- Relative paths use both the reflect-pre and package roots; both resolve.
- Calibrator did not compare each of the 27 mechanically unmatched rows against the plan. No broader investigation, shells or writes ran in the calibrator. The parent persists this returned score and scope.
