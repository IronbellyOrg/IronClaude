# Invariant Probe (Round 2.5, reflect-2)

Probe of the assumptions the merged review result rests on. Each item was checked by the orchestrator against read files; no item is HIGH and unaddressed.

| id | category | assumption | severity | status | evidence |
|---|---|---|---|---|---|
| INV-001 | state_variables | The plan and source the cards cite are unchanged since the cards were written (A-001) | HIGH | ADDRESSED | `sha256sum` of the plan = 86d70193c70c6ee45128b3096c3407c5534221e8e26c9eced04fd7788cad2298 and of source.md = 95322cc6366a6db9d7e8e9b7845445f9feb31674c3be134409f51b91c2097c3c, both equal to the reflect-2 input snapshot, checked 2026-11-30T21:30Z |
| INV-002 | guard_conditions | AC-10 (Task 4 acceptance 1) is either reachable or not; the merged finding must not claim "cannot pass" | HIGH | ADDRESSED | All three advocates withdrew the unconditional claim in Round 2; the finding reads "ambiguous: the plan does not say which call reaches intent-exists" (plan:63,69,78,81-83) |
| INV-003 | collection_boundaries | The list of pinned tests in M-F1 is complete | MEDIUM | NOTED | V1 and Tier 1 say their greps may have missed pins; the finding asks the executor to grep for every pin, so completeness is not required for the grade |
| INV-004 | guard_conditions | INV-015 as Medium relies on the closeout read-back staying in Task 15 | MEDIUM | ADDRESSED | V1, V2, V3 conceded Medium after reading plan:85,178,215 and source.md:220,312 |
| INV-005 | state_variables | A Blocking grade has a named affected action and evidence | HIGH | ADDRESSED | Each of the 7 Blocking rows names an action (see merged-review-card.md) |
| INV-006 | collection_boundaries | The three reviewer classes are distinct (calibration diversity) | MEDIUM | NOTED | calibrator_diversity: degraded (all three alias classes used by the reviewers); recorded in the calibration blocks |

Unaddressed HIGH items: 0.
