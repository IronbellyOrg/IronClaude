# Tier 1 calibration (blind, confidence-calibrator, sonnet class)

Card: .dev/reflect/pre-issuesummary-20261203223840/t1-card.md. Rubric: refs/reflection-rubric.md (five reflection dimensions).

| Dimension | Score |
|---|---|
| Citation grounding | 0.85 |
| Coverage completeness | 0.75 |
| Deviation-classification clarity | 0.55 |
| Risk surface coverage | 0.55 |
| Recommendation actionability | 0.65 |

C = mean = 0.67 (self-reported 0.80, delta -0.13). Verdict: ESCALATE, reason low_confidence (C < 0.85).

Calibrator notes the orchestrator carries forward:
- All checked plan and code citations verified (cycle.py:350, 422, 455-456; plan lines 19, 20, 59, 73, 94, 117, 120, 169, 180).
- F1 is real but only mid-sequence: `os.lstat(None)` raises TypeError if a source-mode config reaches `validate_setup` before Task 6.
- F2 may be over-rated: `check-config` already prints `state_dir: <path>` (cli.py:251); the `approvers_source:` line is printed by `check_config_command`, not `roster_report`.
- Card risks missing: admin bypass actor may skip code-owner review (plan:32, Task 1 only measures it); a removed approver keeps authority up to 3600 s through the stale cache; rollout order (Task 9 skips every project until Tasks 10 and 11 land); seeded ids and the `@ironbelly` handle in Task 10 are unchecked against a source; Form A turns on `require_code_owner_review` in the shared branch rulesets.
- The deviation categories are severity tags, not the rubric's taxonomy; R1's test must be removed when Task 6 lands.
- Several matrix matches are loose beyond the two the card admits: INF-008 to Task 1, INF-011 to Task 1, INF-002 to Task 6.
- Calibrator class: sonnet; reviewers: haiku and opus; executor: sonnet-class session (collision, so calibrator_diversity is full against reviewers but the executor partition is degraded).
