# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (opus:qa reviewer-2 card)
- Incorporating strengths from: Variant 1 (haiku:analyzer reviewer-1 card)
- Planned changes: 4
- Risk level: Low (the merged output is a findings register, not code)

## Planned Changes

### Change 1: Add R1-3 as MF-1 (from Variant 1)
- **Source**: V1, R1-3
- **Target**: new row MF-1, grade Blocking (Decision)
- **Rationale**: both advocates agree (C-004, 95%); orchestrator fact (a)
- **Integration point**: first row of the register
- **Risk**: Low

### Change 2: Add R1-2 as MF-2 (from Variant 1)
- **Source**: V1, R1-2
- **Target**: new row MF-2, grade Blocking (Safety)
- **Rationale**: both advocates agree (C-005, 95%)
- **Integration point**: second row
- **Risk**: Low

### Change 3: Merge R1-5 into R2-1 and fix the label (from both)
- **Source**: V1 R1-5, V2 R2-1
- **Target**: MF-3, Blocking (Missing)
- **Rationale**: C-002; plan:158 acceptance omits the failing test at tests/docs/test_branch_protection_rulesets.py:140-144
- **Risk**: Low

### Change 4: Downgrade R2-2 (merged with R1-1) and R2-3; add R1-4 as a Note
- **Source**: V2 R2-2, R2-3; V1 R1-1, R1-4
- **Target**: MF-4 Medium, MF-6 Medium, MF-5 Note
- **Rationale**: both advocates concede R1-1 and R2-3 are over-graded; plan:19-26 documents the scope-outs; calibrator notes
- **Risk**: Low

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| C-005 grade of R2-2 | Blocking (Safety) from V2 | Pinning does not close a file-mode swap (plan:73); documented scope-out |
| C-003 grade of R1-4 | Blocking (Missing) from V1 | Plan:15 and :26 document a written migration, owner-gated |
| R2-3 | Blocking (Safety) from V2 | Hand-listing the launch account is documented (setup.md:138) and warned (cycle.py:467-468) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1-4 | Low | A grade is wrong; the rows carry their evidence | Re-grade the row |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-03
