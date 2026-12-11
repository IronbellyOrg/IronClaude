# Diff Analysis: reviewer-card comparison (reflect Tier 2, UC-1)

## Metadata
- Generated: 2026-12-11T03:08Z
- Variants compared: 2 (variant-1 = reviewer 1, haiku, qa lens, 2 findings; variant-2 = reviewer 2, opus, refactorer lens, 11 findings)
- Subject of both variants: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/TASK-WF-issueSummary-20261211-025241.md` against `source.md`
- Categories: structural (1), content (12), contradictions (0), unique (11), shared assumptions (3)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding shape and grading | 2 findings, both `blocking`, labelled "Drift", cites absolute paths | 11 findings: 4 blocking, 5 medium, 2 note, relative paths, each with confidence | Low |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Task 6 acceptance check "count 1 by the same whole-word search" counts note mentions (e.g. #721 at register lines 114, 115) | F2 blocking (decision) | F1 blocking (decision) | High |
| C-002 | #984 and #985 (named only in the end-section bullet) can be dropped when Task 6 rewrites that bullet from a list Task 5 builds outside the end section | F1 blocking (missing) | not raised | High |
| C-003 | Task 3/4 may fix change-log lines; Task 8 allows hunks only in gap wording lines, register, `### Not fully re-read`, follow-up block | not raised | F2 blocking (decision) | High |
| C-004 | Task 6 diff-scope check names no baseline, so Task 4's gap wording fixes fail it | not raised | F3 blocking (decision) | Medium |
| C-005 | "verdict, state, owner and slot lines" never defined at line level; verdicts sit inside prose lines | not raised | F4 blocking (decision) | High |
| C-006 | Task 7 appends to `owner-hold.md` created by Task 4 but has no `Depends on: Task 4`; "last field" claim | not raised | F5 medium | Medium |
| C-007 | `mk_review.py` line 1 opens a docstring; "after the first line" puts `#` text inside the string | not raised | F6 medium | Medium |
| C-008 | Same archive text for all four scripts is false for `final-gate.sh` package path; `section-hashes.sh` has another stale default | not raised | F7 medium | Medium |
| C-009 | Header line 11 and other prose still say nothing was read at the newer tip | not raised | F8 medium | Medium |
| C-010 | Task 5 size and bare `#<n>` repository meaning; Task 7 size | not raised | F9 medium | Medium |
| C-011 | Constraint wording "same edit" vs source "same pull request" | not raised | F10 note | Low |
| C-012 | Task 6 clause about a register-row total does nothing | not raised | F11 note | Low |

## Contradictions
None. No finding of one variant asserts the opposite of a finding of the other.

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | #984 and #985 omission (C-002) | High |
| U-002 | 2 | C-003 to C-012 (ten findings, four of them blocking) | High |

## Shared Assumptions
| A-NNN | Assumption | Source agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | The executor of the plan can tell which document lines are frozen without a written definition | C-001 to C-005 | UNSTATED | yes: state/guard |
| A-002 | `gh issue view` also reads pull requests, so Task 5's one command form works for both | C-010 | UNSTATED | yes: guard (neither card checked it) |
| A-003 | Both cards read the plan as it stood at the input snapshot (82bdc79f...), not a later edit | all | STATED (snapshot recorded) | no |

## Summary
- Structural 1, content 12, contradictions 0, unique 2 (11 findings), shared assumptions 3 (UNSTATED 2).
- Highest-severity: C-001, C-002, C-003, C-005.
- total_diff_points (S + C + X + A) = 1 + 12 + 0 + 3 = 16.
