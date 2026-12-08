# T1 calibration (persisted by the orchestrator from the confidence-calibrator agent, model alias sonnet)

Card: .dev/reflect/pre-design-20261204171036/t1-card.md (card_tier 1, mode pre)
Timestamp: 2026-12-04T17:12:57Z
calibrator_diversity: degraded (class sonnet equals the executor class; reviewers are opus and haiku, so the disjoint-from-reviewers rule holds, the executor-disjoint rule cannot)

| Dimension | Score | Note |
|---|---|---|
| Citation grounding | 0.82 | Nearly all citations verify; plan Constraints range "lines 14 to 22" is wrong (Constraints heading is line 17, bullets 19 to 25) |
| Coverage completeness | 0.70 | union 0.8462 below the 0.90 floor; 13 rows sample only source lines 15 to 40; INF-007 best task was mis-assigned |
| Deviation-classification clarity | 0.55 | card uses severity labels, not the taxonomy classes |
| Risk surface coverage | 0.70 | two plan defects missed (below) |
| Recommendation actionability | 0.45 | card has no recommendations section |

Calibrated confidence: 0.64 (arithmetic mean 0.644; self-reported 0.80; delta -0.16)
Escalation: ESCALATE, reason low_confidence (rule: C below 0.85).

Plan defects the calibrator found that the T1 card missed (verified by the orchestrator against the plan below):
- (a) Task 1 bullet 4 says `terminal-retained` carries "exactly one of the eight codes" but lists six tokens; `other-run` and `shared-handle` are reasons on `terminal-pending`.
- (b) Task 4 pins `settlement_standing_order` ("the dated order") in `_PM_PHRASES`, whose phrases must occur in `_post_merge_block()` (starts at contract line 446); the dated O9 line goes at contract lines 309 to 316, outside that block, so that acceptance cannot hold for it as written. Task 6 also has no test for the O9 line.
