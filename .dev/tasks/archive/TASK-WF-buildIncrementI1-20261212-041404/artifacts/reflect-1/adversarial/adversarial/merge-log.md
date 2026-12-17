# Merge Log

## Metadata

- Base: variant 3 (reviewer 3, refactorer)
- Executor: orchestrator, inline (no merge-executor agent was spawned; the merged artifact is a structured verdict fully fixed by `refactor-plan.md`)
- Changes applied: 28 merged findings (10 Blocking, 10 Medium, 8 Note) written to `../merged-verdict.yaml`
- Status: complete
- Timestamp: 2026-12-12T05:02:00Z

## Changes Applied

| Change | Source | Result |
|---|---|---|
| B-1 | V1#1, V2#1, V3#5, INV-001, INV-002, INV-004, INV-006, INV-008 | merged into one finding |
| B-2 | V1#2, V3#6, INV-005 | merged |
| B-3 | V1#5 (Medium) and V3#1 (Blocking): graded by the debate, Blocking | merged |
| B-4 | V3#2, with V1's note, INV-009, INV-010 | merged; scope ruling flagged |
| B-5 | V3#3, INV-007 | merged |
| B-6 | V1#8a, V3#4 | merged; Note and Blocking graded Blocking by the debate |
| B-7 | V1#3 | kept |
| B-8 | V2#2 | kept |
| B-9 | V1#4, INV-003 | merged |
| B-10 | INV-014, INV-015, INV-016, V3#12 | merged |
| M-1 to M-10, N-1 to N-8 | remaining rows and Round 2.5 findings | graded by the Round 2 final grades |

## Post-Merge Validation

- Structural integrity: pass (valid YAML structure; every finding has id, grade, tasks or diff points, what and evidence).
- Internal references: pass (every diff point and INV id named in a finding exists in `diff-analysis.md` or `invariant-probe.md`).
- Contradiction re-scan: one contradiction kept on purpose: B-4's grade rests on a ruling by a person (X-001), recorded in its text.

## Summary

Planned 28, applied 28, failed 0, skipped 0. Unagreed diff points (C-008, C-016, C-018, C-019, C-020, C-021, C-022) are kept at the grade of the card that raised them.
