# Diff analysis: two review cards of one plan

Variants: 1 = analyzer card (10 findings), 2 = qa card (3 findings). Both verdicts: FAIL. Focus: correctness, coverage, deviation classification.

## Structural
| # | Area | V1 | V2 | Severity |
|---|---|---|---|---|
| S-001 | Finding count | 10 | 3 | Medium |

## Content and contradictions
| # | Topic | V1 | V2 | Severity |
|---|---|---|---|---|
| C-001 | Job started before the cut of a large transcript (A6 / Q1) | Blocking (Decision); fix: search the skipped part for job markers | Blocking (Decision); fix: claim an ended turn only when the log shows no job pending, keep today's rule otherwise | Medium |
| C-002 | Fix for C-001 | scan the skipped bytes | require whole read (plan line 67 says this makes the rule useless for over half of transcripts) | Medium |

No direct contradiction on any claim.

## Unique contributions
| # | Variant | Finding | Value |
|---|---|---|---|
| U-001 | 1 | A1 idle test by newest Dispatch only | High |
| U-002 | 1 | A2 idle drop removes blocked and frozen rows | High |
| U-003 | 1 | A3 failed idle read brings old rows back | High |
| U-004 | 1 | A4 idle read ignores project scope | High |
| U-005 | 1 | A5 non-persistent Monitor | High |
| U-006 | 1 | A7 Orca helper workers | High |
| U-007 | 1 | A8 stopped makes kept copies conflicts | Medium |
| U-008 | 1 | A9 resumed condition not restated | Medium |
| U-009 | 1 | A10 function name | Low |
| U-010 | 2 | Q2 closing note line | Medium |
| U-011 | 2 | Q3 sweep-engine guide maps to no task | Low |

## Shared assumptions
| # | Assumption | Status |
|---|---|---|
| A-001 | The session log is enough to tell whether a session waits for its own jobs or helpers | UNSTATED |
| A-002 | Task 2's "stopped is settled" has no harmful effect beyond what one card (V1) names | UNSTATED |
| A-003 | Tasks 5 to 9 are correct and complete as written (neither card raises them) | UNSTATED |
