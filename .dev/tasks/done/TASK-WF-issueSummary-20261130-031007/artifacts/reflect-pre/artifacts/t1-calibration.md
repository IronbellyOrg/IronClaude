# Calibration Report

**Card under calibration:** ../t1-card.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 1
**Producer:** confidence-calibrator, requested opus (different requested class from the sonnet card author; backend identity unverified)

## Per-dimension scores

| Dimension | Score | Returned justification |
|---|---|---|
| Citation grounding | 0.90 | Checked citations match. Some carried-row judgments are semantic; F6 is inferred; data positions were from Grep and some existence/freshness claims were not rechecked. |
| Coverage completeness | 0.55 | Mechanical coverage is 20/47 with parsed-sparse guard. All 27 unmatched rows are explicit; extraction omitted source line 24 as a separate requirement row. |
| Deviation-classification clarity | 0.35 | Card uses carried/medium/note rather than the rubric's deviation categories; ownership/sequencing notes fit poorly. |
| Risk surface coverage | 0.80 | Thirteen risks and two uncovered risks recorded. The packaged-hash test is named for golden generation and included by tests/review, but not separately listed among edits. |
| Recommendation actionability | 0.80 | F1/F2 give concrete Task 2 AC3 changes. F3/F4 have no concrete in-executor repair; F5/F6 are advisory. |

## Stage-2 trace

- Arithmetic mean: (0.90 + 0.55 + 0.35 + 0.80 + 0.80) / 5 = 0.68.
- Supplied reflection rubric applied; troubleshooting six-dimension gates/caps were not applied.
- No assertions_path or now_iso was supplied; no clock was invented.
- Structural assertions skipped; no remote-URL unverifiability was found.

## Confidence

- Card self-score: absent (`confidence_calibrated: null`).
- Calibrated: 0.68, returned by the independent calibrator, not inherited from the card's PASS.

## Escalation recommendation

- ESCALATE, reason low_confidence. C < 0.85 and S_dev_density 0.5745 > 0.20 independently fire. Workflow depth quick is not a reflect depth override.

## Evidence checks and notes

- Calibrator Read-checks matched data versions, profile IDs, picker/display entries, tier positions, plan constraints/task/AC lines and source citations. Its reported checks of source lines 11, 17, 19, 21, 39, 45, 47, 49, 52, 53 and 59 all matched.
- Six manually recomputed ratios matched: INF-003 10/18, INF-010 3/5, INF-013 3/5, INF-016 5/8, INF-025 4/4, INF-044 1/6. Other ratios were not checked by that agent. Parent separately recomputed all 47 in coverage-recomputed.json, preserving the same threshold decisions with four numeric corrections.
- Calibrator confirmed F1/F2 thin explicit content, ownership/sequencing notes and consistent new labels. It did not promote those labels into a new parent verdict.
- Gateway-observations.json existence was checked; the remaining three claim evidence files and graph freshness were not independently rechecked by the calibrator.
- The source/body and plan remain untouched. Model-class separation is requested, not verified backend identity. Return persisted by parent under the read-only agent's documented output contract.
