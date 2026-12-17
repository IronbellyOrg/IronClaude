# Merge Log

## Metadata
- Base: Variant 1 (reviewer-1 analyzer card)
- Executor: merge-executor agent (sonnet class), read-only text return; the orchestrator persisted the merged document at ../merged-reviewers.md
- Changes applied: 9 of 9 planned (see refactor-plan.md); 0 failed; 0 skipped
- Status: success with one orchestrator note (change 3 and the INV-001 amendment came from the orchestrator's adjudication, not from the advocates)
- Timestamp: 2026-12-07T23:25:00Z

## Changes Applied

| Change | Status | Where in the merged document | Provenance tag | Validation |
|---|---|---|---|---|
| 1 Keep B1 with the clause map and the :481 position | applied | row M1 | V1 finding 1; V2 finding 1; INV-003 | map matches live WORKER-CONTRACT.md lines (:458 Plan approval, :460 Completion, :476 Never, :478/:481 production) read by the orchestrator earlier this session |
| 2 Fold T1.AC1 fix and Task 2 pins into B1 | applied | row M1 Fix sentence | V1 finding 2(a)(c) rewritten; INV-002 | the false "WC-17 alone satisfies :96" claim removed and replaced by the verified correction |
| 3 Rewrite finding 2 as B2 incl. index-equals-worktree | applied | row M2 | V1 2(b); V2 concession; INV-001, INV-004 | grade dispute recorded in the row |
| 4 Correct the false :96 claim | applied | row M1 Correction sentence | scorer K1; Grep | Grep count 1 at :478 |
| 5 Keep finding 3 (template) | applied | row M3 | V1 finding 3; V2 finding 2 | unchanged grade |
| 6 Re-grade staging to conditional Medium | applied | row M4 | V1 finding 4; V2 weakness 3 | wording "not required to be staged" |
| 7 Add the Augment-grounding Note | applied | row N2 | V2 finding 3 | none |
| 8 Add INV-007 as consumer-unknown follow-up | applied | row M5 | INV-007 | recorded as owner question |
| 9 Add Notes N1, N3, N4, N5 | applied | rows N1, N3, N4, N5 | INV-006, 008, 009, 010 | none |

## Post-Merge Validation
- Structural integrity: one H1, H2 Coverage, Verdict, Self-reported confidence, Merge validation; table columns consistent; pass.
- Internal references: M1 to M5 and N1 to N5 exist; coverage rows cite M1; counts 2 Blocking, 3 Medium, 5 Note match the rows; pass.
- Contradictions: none introduced; the base's false claim was removed.
- Orchestrator re-verification of the merged claims: grep of the live WORKER-CONTRACT.md confirmed markers at 67/69/71 and 438/477/482 and the "never the coordinator's own word" count of 1 at :478. Other cited lines are validated by the evidence-validator gate in Wave 5.

## Summary
- Planned 9, applied 9, failed 0, skipped 0.
