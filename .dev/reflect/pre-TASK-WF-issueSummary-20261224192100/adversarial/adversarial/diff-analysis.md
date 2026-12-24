# Diff Analysis: plan-review card comparison

## Metadata
- Variants compared: 2 (A = reviewer 1, analyzer; B = reviewer 2, qa)
- Categories: structural 1, content 2, contradictions 1, unique 5, shared assumptions 1

## Structural Differences
| # | Area | A | B | Severity |
|---|---|---|---|---|
| S-001 | Card layout | deviation-taxonomy table with adherence counts | finding table with grades and a "found sound" section | Low |

## Content Differences
| # | Topic | A approach | B approach | Severity |
|---|---|---|---|---|
| C-001 | Saved output file accepted too widely (plan line 60 and 83) | A#2: a line count naming the file would count; limit Bash reads to commands returning the file's contents | B-F1: `tail -n 2`, `ls -l`, offset Read hide the receipt; for ask and resume accept only a whole-file read or JSON `result.answer` | Medium |
| C-002 | Question split across two reads of the ledger | A#1: Blocking (Missing), extend the repeat check to pending Bash questions | B-F4: Medium, name the limit in the constraints | Medium |

## Contradictions
| # | Point of conflict | A position | B position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the two-read split | Blocking | Medium | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | A | A#3: empty text after cleanup passes the answer rule of Task 4 and contradicts Task 3's heartbeat-only test | High |
| U-002 | B | B-F2: the plan does not say what a late check reply does when no completion notice was seen | Medium |
| U-003 | B | B-F3: a question file written first and announced, then a notice, still drops the file ask and the question returns under a second id | Medium |
| U-004 | B | B-F5: a plain answer such as `1` or `true` parses as JSON and has no `result.answer` | Medium |
| U-005 | B | B-F6: the source asks for coordination and a combined check with issue 1685 | Low |

## Shared Assumptions
| A-NNN | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | A background job that only sent an ask finishes with success and its output holds only the receipt, so a late read of it is a real hazard | A#2, B-F1 | decides whether late ask reads are needed at all | UNSTATED |

## Summary
The two cards agree on the main hazard (C-001). They differ on one grade (X-001). The rest are additions with no conflict.
