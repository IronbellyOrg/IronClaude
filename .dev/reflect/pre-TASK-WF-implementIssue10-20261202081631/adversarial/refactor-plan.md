# Refactoring Plan (merge of reviewer cards onto Variant 3)

## Overview

- Base: Variant 3 (refactorer). Incorporated: Variants 1 and 2. Changes planned: 6. Risk: Low (all additive).
- Review status: auto-approved.

## Planned Changes

| # | Source | Target in base | Rationale (debate evidence) | Approach | Risk |
|---|--------|----------------|------------------------------|----------|------|
| 1 | Variant 2 F1, regraded | new Medium finding M1 | Round 2: Variant 2 conceded Blocking; all three grade C-001 Medium at most | insert | Low |
| 2 | Variant 1 F1 | M1 note on proof scope (C-005) | Variant 1 Round 1: the proof shows the script contract | append | Low |
| 3 | Variant 1 F3 | Note for A_S2 file (C-003) | `A_S2` defined at tests/review/test_review_ledger.py:18 only | insert | Low |
| 4 | Variant 1 trace | verification line under M1 | ledger.py:93-96, ledger_cmd.py:101-109 | append | Low |
| 5 | Invariant probe LOW rows | Notes list | probe: 0 HIGH, 0 MEDIUM new | append | Low |
| 6 | Round 2 consensus grades | finding grades | C-002, C-003, C-005, C-007, C-008, C-009 Note; C-001, C-004, C-006 Medium | restructure | Low |

## Changes NOT Being Made

- Merging Tasks 1 to 3 into one task (Variant 3's own proposal, withdrawn in Round 2 after Variant 1 showed Task 1's pytest command already leaves out the red test).
- Variant 2's FAIL verdict: withdrawn by Variant 2.

## Review Status

Auto-approved.
