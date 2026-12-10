# Merge Log

## Metadata
- Base: Variant 2 (sonnet:qa), `variant-2-original.md`
- Executor: merge-executor agent
- Changes applied: 10 of 10
- Status: Success
- Timestamp: 2026-12-10

Merged artifact: `/home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-135541/artifacts/reflect-pre/adversarial/merged-reviewer-card.md`

## Changes Applied

### Change 1: Merge R2-F1 with R1-F1 and INV-001 into B1
- Status: Applied
- Source: Variant 1 R1-F1; invariant-probe INV-001
- Target: Base R2-F1 (replace)
- Before: R2-F1, graded "Blocking (Safety: the Task 1 and Task 4 CLI tests write into the developer's real run ledger)", with the base evidence list and fix.
- After: Row B1, Blocking (Safety: running the Task 1 red run and the Task 4 CLI tests writes into the developer's real Run ledger), with the plan's claim, citations and fix text, and the XDG_STATE_HOME point.
- Provenance tag: Raised by "R1-F1, R2-F1 (refined by INV-001)"; table-level comment `Source: Base (original, modified)`
- Validation: PASS. Row text copied from the plan's Change 1 "Row" entry; all six cells found verbatim in refactor-plan.md.

### Change 2: Replace R2-F4's binding half with R1-F2 as B2, add INV-005
- Status: Applied
- Source: Variant 1 R1-F2; invariant-probe INV-005
- Target: Base R2-F4 (split; binding half replaced)
- Before: R2-F4 (Medium), one finding covering both the Constraint wording and the binding failure.
- After: Row B2, Blocking (Missing: stopping relay delivery when the binding read fails). The Constraint half moves to M3 (Change 5).
- Provenance tag: Raised by "R1-F2, R2-F4 (binding half; refined by INV-005)"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 3: Keep R2-F2 with R1-F3's clause as M1, regraded Medium
- Status: Applied
- Source: Variant 1 R1-F3
- Target: Base R2-F2 (modify grade and fix)
- Before: R2-F2, Blocking (Missing: the p5 validation step).
- After: Row M1, Medium, with the "recording skips and unrelated failures" clause and the reason for Medium.
- Provenance tag: Raised by "R1-F3, R2-F2"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 4: Keep R2-F3 as M2 (base, citations expanded)
- Status: Applied
- Source: Base R2-F3
- Target: Base R2-F3 (keep, expand citations)
- Before: R2-F3, Medium, evidence `WORKER-CONTRACT.md:102-103`, `plan:102`.
- After: Row M2, Medium, evidence `src/superclaude/core/WORKER-CONTRACT.md:102-103`; plan:102.
- Provenance tag: Raised by "R2-F3"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 5: Keep R2-F4's constraint half as M3
- Status: Applied
- Source: Base R2-F4 (constraint half)
- Target: Base R2-F4 (narrow to the Constraint wording)
- Before: R2-F4, Medium, claim covering the Constraint and the single BindingError.
- After: Row M3, Medium, limited to the Constraint versus `probes.bind_run`'s own `subprocess.run` seam.
- Provenance tag: Raised by "R2-F4 (constraint half)"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 6: Add M4 from INV-004
- Status: Applied
- Source: Invariant probe INV-004
- Target: New row (additive)
- Before: No row.
- After: Row M4, Medium, on the second binding read and `single_run` accepting any one id.
- Provenance tag: Raised by "invariant probe (INV-004); neither reviewer"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 7: Add M5 from INV-003
- Status: Applied
- Source: Invariant probe INV-003
- Target: New row (additive)
- Before: No row.
- After: Row M5, Medium, on discovery running outside the fail-open `try` and the unnamed `FileNotFoundError`.
- Provenance tag: Raised by "invariant probe (INV-003); neither reviewer"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 8: Add M6 from INV-002
- Status: Applied
- Source: Invariant probe INV-002
- Target: New row (additive)
- Before: No row.
- After: Row M6, Medium, on the `origin` seam that Task 1 patches before Task 2 creates it.
- Provenance tag: Raised by "invariant probe (INV-002); neither reviewer"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 9: Add M7 from INV-007
- Status: Applied
- Source: Invariant probe INV-007
- Target: New row (additive)
- Before: No row.
- After: Row M7, Medium, on the 150 s total against the 120 s precheck limit.
- Provenance tag: Raised by "invariant probe (INV-007); neither reviewer"
- Validation: PASS. All six cells found verbatim in the plan.

### Change 10: Regrade R2-F6 to Note; keep R2-F7, R2-F8; add N4 from INV-006
- Status: Applied
- Source: Base R2-F6, R2-F7, R2-F8; invariant probe INV-006 (wording half)
- Target: Base R2-F6 (regrade), R2-F7 and R2-F8 (keep), new row N4
- Before: R2-F6 Medium, R2-F7 Note, R2-F8 Note; no row for INV-006.
- After: Rows N1 (from R2-F6, Note), N2 (from R2-F7), N3 (from R2-F8), N4 (from INV-006 wording half).
- Provenance tag: Raised by "R2-F6", "R2-F7", "R2-F8", "invariant probe (INV-006, wording half); neither reviewer"
- Validation: PASS. All four rows, six cells each, found verbatim in the plan.

## Post-Merge Validation

### Heading hierarchy
- PASS. One H1 (title), then H2 `Findings`, `Dropped as not real`, `Counts`. No skipped levels. The grading rule, the plan:N line and the verdict line sit between the H1 and the first H2 as the brief ordered.

### Internal references
- PASS. The table has 13 rows; each row has 6 cells (78 cells). Every cell, including the Evidence column's citations, was checked as a fixed string against refactor-plan.md and appears verbatim (0 missing). No citation was added or dropped.
- Dropped-as-not-real reasons (R2-F5, INV-006 rollover half, INV-008) were copied from the plan's "Changes NOT Being Made" table.

### Contradiction re-scan
- PASS. Row count per grade: Blocking 2 (B1, B2), Medium 7 (M1-M7), Note 4 (N1-N4). This matches the Counts line and the verdict line. No row id repeats (0 duplicates).
- The M3 Constraint finding and the B2 binding finding no longer overlap, because R2-F4 was split between them (Changes 2 and 5).
- R2-F5 is absent from the table and listed under "Dropped as not real".

## Summary
- Changes planned: 10. Applied: 10. Failed: 0. Skipped: 0.
- Rows in the merged card: 13 (2 Blocking, 7 Medium, 4 Note). Verdict: FAIL.
- Content not in the refactoring plan was not added. Only the two named files were written.
