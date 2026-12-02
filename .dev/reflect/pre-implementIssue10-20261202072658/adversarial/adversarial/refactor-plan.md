# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (sonnet:analyzer)
- Incorporating strengths from: Variant 2, Variant 3, and the Round 2.5 probe
- Planned changes: 7 (one per merge rule below)
- Risk level: Low (the output is a findings list, not code)

## Planned Changes

### Change 1: Take M2 from Variant 2 (Blocking, Decision)
- **Source**: Variant 2, F1
- **Target**: Base, new finding (V1 F4 sub-claim "holds on the fixture" removed)
- **Rationale**: Round 2, unanimous; stoprule.py:1168-1173, 1193, 1249-1253 and the fixture show the equalities fail by 1 and by 2.
- **Risk**: Low

### Change 2: Merge the wonsol finding (M1)
- **Source**: Variant 1 F1 and Variant 3 F1 (duplicates)
- **Target**: one finding citing both reviewers; V3's precise lines (live7:44, size checks 45-47) kept.
- **Risk**: Low

### Change 3: Merge Task 5 key list (M3), grade corrected to Medium
- **Source**: Variant 1 F2 and Variant 3 F2; grade set by the rule, not by their labels; anchor2, span, refs and fid dropped as non-required.
- **Risk**: Low; dissent recorded (two advocates first said Blocking).

### Change 4: Merge the carried-row anchor finding (M4) at Medium
- **Source**: Variant 1 F3, Variant 2 F2 (grade lowered), Variant 3 F4.
- **Risk**: Low

### Change 5: Add the mid-severity single-source findings (M5-M9) and notes (M11-M14)
- **Source**: V1 F4 (wider point), F5, F8; V2 F3, F4; V3 F3, F5, F6.
- **Risk**: Low

### Change 6: Add probe findings (M10, M15, M16)
- **Source**: Round 2.5 INV-001/003, INV-002, INV-006/007/009.
- **Risk**: Low

### Change 7: Move refuted sub-claims and non-defect notes to dropped
- **Source**: V1 F6, F7 and listed sub-claims.
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| X-001 grade of carried-row anchor | V2 Blocking (Missing) | V2 conceded in Round 2; no named check rests on it |
| C-009 refusal coverage | V2 and V3 (R1) Blocking (Missing) | Plan line 98 states the narrowing; RP-4 row 2 says "No port" and delegates the case list; kept Medium |
| C-002 key list | Blocking (Missing) from V1 and V2 | Correcting the list changes no named decision or check; Task 6 forces it; kept Medium |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A wrong Blocking would fail a sound plan | Re-read stoprule.py:1168-1193 |
| 3 | Low | Grade could be argued Blocking | Raise to Blocking (Missing); verdict stays FAIL either way |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-02
