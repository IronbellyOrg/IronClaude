# Refactoring Plan

## Overview

- Base: variant 3 (`variant-3-original.md`)
- Incorporated from: variant 1 (4 changes), variant 2 (1 change)
- Planned changes: 5; rejected changes: 3
- Overall risk: Low (all changes edit finding text and grades in the merged verdict; no source file changes)

## Planned Changes

| # | Change | Source | Target in base | Approach | Rationale (debate evidence) | Risk |
|---|--------|--------|----------------|----------|------------------------------|------|
| 1 | Replace V3 F2's fix with an equality assertion on `template_sha256`, waiting when the templates differ | V1 F2 | base F2 | replace | C-001: V1 won, 3 of 3 advocates called V1's check the most concrete | Low |
| 2 | Regrade V3 F7 (leg D) from Medium to Blocking (Decision) and keep V3's GRADING_STATEMENT-prose concern as a sub-point | V1 F3 | base F7 | restructure | X-001 and C-003: V1 won 2 of 3; V1 names the false symmetry at findings.py:127 and findings_v2.py:215-225 | Medium |
| 3 | Add finding: Task 4 needs `Depends on: Task 3` (Medium) | V1 F5 | append | insert | C-004 and X-002: V1 won 2 of 3; Task 4 lists legs Tasks 2 and 3 decide | Low |
| 4 | Add finding: coverage-matrix tracking is incomplete (Medium); the G-A gate and mock-policy rows exist but were dropped as invalid, not absent; PR destination is a handoff, not a Task 5 deliverable | V2 F3 | append | insert | C-006 and U-006: V2 won unanimously | Low |
| 5 | Add notes: document's "Checked against" commit is stale; no test or source file pins `review-panel-callers` | V1 F6, F7 | append | insert | U-007: V1 won unanimously | Low |

## Base Weaknesses and Which Variant Addresses Them

- Base F7 under-grades leg D: V1 F3.
- Base judged the Task 4 dependency acceptable: V1 F5.
- Base has no coverage audit: V2 F3.

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base is kept |
|---|---|---|
| C-002 | V1 F1 fix: Task 1 records whether merge accepts v2; leg C's reflect half waits for issue 1002 | V3's fix runs today (merge only the spec-panel report now; reflect's report goes through `findings_v2.parse_block` and the cluster route); V1's wait remains as the plan for the joint merge, which V3's fix already states |
| C-005 | V1 F4 (placeholders unvalued) | V3 F5 and F6 are a superset: exact invalid `--kind`, environment overrides, `--hard-exclude-class` consequence |
| U-001 | V2 advocate's suggestion to grade the diff check as an ambiguity, not a blocker | Correcting the check changes an acceptance check the plan rests on (plan:73 against plan:85); kept Blocking (Decision) and noted the "for this task" wording |

## Risk Summary

Change 2 is the only change that alters a grade; if wrong, the effect is one extra blocking finding that Wave 4R would repair on a copy.

## Review Status

Auto-approved (non-interactive).
