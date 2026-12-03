# Calibration report: Tier 1 card (blind calibrator, sonnet class, fresh instance)

Card: .dev/reflect/pre-issueSummary-20261203222024/reflection-card.yaml
Rubric: refs/reflection-rubric.md (five dimensions, arithmetic mean)
Source: reply of the confidence-calibrator agent "calibrator-t1" (its reply was truncated in the teammate message after the Notes heading; the scores and spot-check below are complete)

| Dimension | Score | Justification (from the calibrator) |
|---|---|---|
| Citation grounding | 0.90 | C1 to C7 and all 8 inferred rows cite lines that match. C3's cite (cli.py:912) grounds only the "exits 1 exactly when not ok" half; the "three cases assert exit code 1" half is in tests/issue_pipeline/test_claim_status.py:170, 238, 258 and is not cited by the card. |
| Coverage completeness | 0.75 | coverage_pct null, union 0.625, S_dev_density 0.375; gap registry explicit (INF-004, INF-007, INF-008); the plan states those three in its Constraints and Task 1 body. |
| Deviation-classification clarity | 0.30 | No finding carries a deviation class (the card surfaces the design-note edit, the run-note wording and the "live worker" reading, none classified). |
| Risk surface coverage | 0.65 | Three-copy byte-identity risk and run-note ambiguity covered; missing: other mirrors of the Wake order text, the resume clause "until a later read shows none of the three" that the source does not ask for, make verify-sync. |
| Recommendation actionability | 0.60 | R1 is "change: none to the plan"; R2's verifier (test_worker_contract.py:4943) covers contract vs design note only, not the "three places". |

confidence_calibrated (C) = 0.64 (mean of 0.90, 0.75, 0.30, 0.65, 0.60)
Self-reported: 0.80. Delta: -0.16.
Spot-check: no citation failed to match (source.md 11, 18 to 21; test_worker_contract.py 4853, 4879, 4943, 4948 to 4953; cli.py:912; claim_status.py:78; WORKER-CONTRACT.md 452 and 453; wake.md:3; test_claim_status.py:126 to 129).
Escalation signals: C 0.64 < 0.85 (rule 6) and S_dev_density 0.375 > 0.20 (rule 5), both ESCALATE.
calibrator_class: sonnet (the only alias class disjoint from the reviewer classes opus and haiku); calibrator_diversity: full for the reviewer set; it shares its class with the executor (this session, tier1b), recorded as a partition degradation.
