# Merge Log

## Metadata
- Base: Variant 1 (reviewer-1 analyzer card)
- Executor: merge-executor agent, read-only text return in 7 labelled parts; the orchestrator persisted the merged document at ../merged-reviewers.md (Part 1 was cut off inside M3 and Part 2 repeated the rest; the orchestrator joined them)
- Changes applied: 5 of 5 planned (see refactor-plan.md); 0 failed; 0 skipped
- Status: success with one orchestrator note (change 3, the grade of M3, came from the orchestrator's adjudication, not from the advocates)
- Timestamp: 2026-12-08T01:40:00Z (approximate)

## Changes Applied

| Change | Status | Where in the merged document | Provenance tag | Validation |
|---|---|---|---|---|
| 1 Keep the allow-list clash as Blocking, add INV-001 and the count mismatch | applied | row M1, R-001 | V1 finding 1; V2 finding 1; INV-001; INV-003 | lines 326, 429-431, 441-448 of the severity-static test read by the orchestrator |
| 2 Add the relay-scan failure as Blocking, fold V1 note 7 | applied | row M2, R-002 | V2 finding 2; V1 note 7; INV-002 | scan lines 46-48 and 173-179 of the confirmation test read by the orchestrator |
| 3 Add the combined review scope as Blocking (Missing), narrowed | applied | row M3, R-003 | V2 finding 3; INF-020 | `qa.md:311` and `:315-317` cited; grade by orchestrator adjudication |
| 4 Seven Medium items | applied | rows M4 to M10, R-004 to R-010 | V1 findings 2 to 5; V2 finding 4; INV-005, 006, 007, 008, 010 | each row names file and line |
| 5 Three Note items | applied | rows N1 to N3, R-011 to R-013 | V1 finding 6; V2 finding 5; INV-003 | none |

## Post-Merge Validation
- Structural integrity: one H1, H2 Findings, Recommendations, Not repaired by design, Merge log; table columns consistent; pass.
- Internal references: M1 to M10 and N1 to N3 exist; R-001 to R-013 map to them; counts 3 Blocking, 7 Medium, 3 Note match the rows; pass.
- Contradictions: none introduced. The probe's HIGH label for INV-007 is graded Medium in the merged verdict, and the refactor plan says so.
- Orchestrator note: the merged document uses plan line numbers from the plan file as it stood at snapshot time (tree sha256 20198907...); the evidence validator re-reads them in Wave 5.

## Summary
- Planned 5, applied 5, failed 0, skipped 0.
