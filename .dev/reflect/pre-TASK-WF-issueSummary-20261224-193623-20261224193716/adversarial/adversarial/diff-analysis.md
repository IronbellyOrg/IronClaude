# Diff Analysis: plan-review card comparison (second pass)

## Metadata
- Variants compared: 2 (A = reviewer 1, analyzer; B = reviewer 2, qa)
- Categories: structural 0, content 2, contradictions 2, unique 7, shared assumptions 1

## Contradictions
| # | Point of conflict | A position | B position | Impact |
|---|---|---|---|---|
| X-001 | Task 1 criterion 3 (person reply between, Write-first order) | A#1 Blocking | R2-6 Medium | Medium |
| X-002 | Combined check with issue 1685 | A#2 Blocking (git log origin/integration is not the tested tree) | R2-9 Medium (a note alone satisfies it) | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | B | R2-1: real whole Reads end with an empty numbered line, so "last line is the trailer" rejects every real Read | High |
| U-002 | B | R2-2: `(Bash completed with no output)` counts as an answer | High |
| U-003 | B | R2-3: no test for a running job or an empty-file placeholder | Medium |
| U-004 | B | R2-4: asks waiting at the notice can include one sent after the reply arrived | Medium |
| U-005 | B | R2-5: same-words suppression can keep a second question open forever; late ask results not covered | Medium |
| U-006 | B | R2-7: `has_human_reply` still counts a notice | Medium |
| U-007 | B | R2-8: printed copy read first, shell ask second still gives two events | Medium |

## Shared Assumptions
| A-NNN | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The plan's late-result rule closes the earlier blocker on partial reads | both cards | decides whether the earlier blocker is closed | STATED |

## Summary
Both cards fail the plan. They agree on two topics and differ on their grade.
