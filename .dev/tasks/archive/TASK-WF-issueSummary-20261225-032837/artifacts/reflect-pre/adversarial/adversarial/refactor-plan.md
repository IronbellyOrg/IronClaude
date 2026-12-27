# Refactoring Plan

## Overview

- Base: Variant 1 (sonnet:analyzer). Incorporated: Variant 2 (haiku:qa).
- Changes: 5. Overall risk: Low. These changes edit the review verdict, not the plan under review.

## Planned Changes

| # | Source | Target in base | Change | Rationale | Risk |
|---|---|---|---|---|---|
| 1 | Debate, Round 2 | F1 | CRITICAL to MAJOR, still blocking; add test lines 111, 116, 119 and plan line 135 | One-line repair, caught at first test run | Low |
| 2 | Debate, Round 1 and 2 | F2 | Add return-contract.md line 34 and plan line 129 | Evidence was in the claim text only | Low |
| 3 | Debate, C-004 | F3 | Blocking to not blocking; category to "other"; add the two guide lines | No named check rests on them | Medium |
| 4 | Debate, C-005 and C-006 | F4, F5 | Add the repository lines that show each point | Evidence in citations | Low |
| 5 | Variant 2, F1 | New M7 | Append the matrix label finding at MINOR | True, not raised by Variant 1 | Low |

## Changes NOT Being Made

- C-007 (F6, how the proxy port is read): kept as it is.
- Variant 2's "PASS with notes": rejected. Test line 111 asserts three rows while plan line 81 requires six.
- The role "plan" that Variant 2 gives coverage-union.json: not copied; it is a review artifact.
- INV-005 and INV-006: recorded in invariant-probe.md only. Neither card raised them and neither changes the build.

## Risk Summary

Change 3 is the one judgement call. To reverse it, set M3 to blocking; the verdict stays FAIL either way.

## Review Status

Auto-approved, 2026-12-27.
