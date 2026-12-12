# Diff Analysis: reviewer-card comparison (UC-1 audit of the I-1 plan)

## Metadata

- Generated: 2026-12-12T04:40:00Z
- Variants compared: 3 (variant 1 = reviewer 1, analyzer, sonnet class; variant 2 = reviewer 2, qa, haiku class; variant 3 = reviewer 3, refactorer, opus class)
- Subject of all variants: the tasklist `TASK-WF-buildIncrementI1-20261212-041404.md` against `source.md` and the governing design
- Total differences found: structural 3, content 22, contradictions 2, unique 9, shared assumptions 5
- Plan citations: "Plan:N" is a line of the tasklist; "Design:N" is a line of `design-spec.md`

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Severity labelling | HIGH / MEDIUM / LOW agrees with the grade (Blocking is HIGH, Medium is MEDIUM, Note is LOW) | MEDIUM on every row, even the four graded Blocking | HIGH / MEDIUM / LOW agrees with the grade | Low |
| S-002 | Deviation categories used | Drift only | Drift only | Drift, Authorized expansion, Necessary deviation | Low |
| S-003 | Spec-unit accounting | 8 units, not listed | 8 units, not listed, counts do not add up | 8 units listed in Notes one by one | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | When `plan-writes` runs against the wave 9 plan review (candidate holds `apply-plan.tsv`) | Blocking (Missing), row 1 | Blocking (Missing), row 1 | Blocking (Missing), row 5 | High (all agree) |
| C-002 | `prepare qa` creating the ledger "through superclaude review" | Blocking (Decision), row 2; engine `merge` creates it | not raised | Blocking (Decision), row 6; same cause | High (2 of 3 agree) |
| C-003 | Task 28 `--base <pr_role>` protocol-test case belongs to I-3 | Medium, row 5 | not raised | Blocking (Decision), row 1 | Medium (grade differs) |
| C-004 | `move` ruling built in I-1 (Tasks 6, 23) though the request lists it among I-3 items | Note in Notes: "is I-1 scope (Design:883), not drift" | not raised | Blocking (Decision), row 2 | High (see X-001) |
| C-005 | No task writes the line `wave <n> not built in this version` | not raised (notes wave R ambiguity) | not raised | Blocking (Missing), row 3 | High (one reviewer) |
| C-006 | Task 16 says the protocol test is Task 29; it is Task 28 | Note, row 8a | not raised | Blocking (Missing), row 4 (rule also missing from Task 28's list) | Medium (grade differs) |
| C-007 | Task 28 requires `test_turn_end_marker.py` to pass before the command exists (Task 29) | not raised | not raised | Blocking (Decision), row 7 | Medium (one reviewer) |
| C-008 | Incomplete `Depends on:` lines | Medium, row 6: Tasks 6, 18, 22, 24 | not raised | Medium, row 11: Task 24; notes Tasks 13, 16, 24 | Medium |
| C-009 | Task 17 asks `apply` and `publish-prep` to refuse (I-2, I-3 verbs) | Note, row 8c | not raised | Medium, row 9 | Medium |
| C-010 | Task 23 omits "planned Status `backlog` gives no `approved` row" | Blocking (Missing), row 3 | not raised | not raised | High (one reviewer) |
| C-011 | Review-cap wait content and `E-ITER-REVIEW-CAP` exit 5 not in any task | Blocking (Missing), row 4 | not raised | not raised | High (one reviewer) |
| C-012 | Task 23 acceptance asks for a re-read row on an already-approved `Approved` value, against its own body | not raised | Blocking (Decision), row 2 | not raised | High (one reviewer) |
| C-013 | Task 24 reads `ALLOWED_STATUSES` from `launch.py`, but it lives in `predicates.py` | not raised | Blocking (Decision), row 3 | not raised | High (one reviewer) |
| C-014 | Task 9 acceptance names the branch `issue-12-words` | not raised | Blocking (Decision), row 4 | Notes: not flagged, rule narrowed to the pull request base | Medium (see X-002) |
| C-015 | Coverage matrix omits "Read all of design-spec.md" | not raised | Medium, row 5 | not raised | Low |
| C-016 | Acceptance checks the design test list requires are missing (Tasks 17, 28) | Medium, row 7 | not raised | not raised | Medium |
| C-017 | Task 26 builds `--status` reports that the design lists under I-3 | not raised | not raised | Medium, row 8 | Medium |
| C-018 | Task 17 puts engine calls in the driver | not raised | not raised | Medium, row 10 | Medium |
| C-019 | Task 27 uses fake review-engine output for the PASS review | not raised | not raised | Medium, row 12 | Medium |
| C-020 | No task owns the em-dash check on `render.py` output | not raised | not raised | Medium, row 13 | Medium |
| C-021 | Task size (23, 25, 27, 28) | not raised | not raised | Notes, with splits | Low |
| C-022 | Agent body names prompt kinds whose templates I-1 does not build | Note, row 8b | not raised | Note (T1 card G3) | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V3 Position | Impact |
|---|---|---|---|---|
| X-001 | Is the `move` ruling's Iteration row (Tasks 6, 23) I-1 scope? | Yes: Design:883 lists "a move ruling's iteration row is the only Iteration write over a set value" among the planning cases of `test_never_overwrite.py`, an I-1 item (V1 Notes) | No: the request lists "move ruling" among I-3 items and Design:927 lists "the `move` ruling and its addendum" under I-3 (V3 row 2) | High: decides whether Tasks 6 and 23 build a forbidden I-3 item |
| X-002 | Does the fixture branch name `issue-12-words` break "never hardcode a branch name"? | not raised | V3 Notes: the rule is narrowed to the pull request base (Plan:23), not flagged | Medium: V2 grades it Blocking (Decision) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V1 | Backlog Status rule missing from Task 23 (C-010) | High |
| U-002 | V1 | Review-cap wait content missing (C-011) | High |
| U-003 | V1 | Task 16 has `prepare qa` create the ledger, which the engine does not allow (shared with V3) | High |
| U-004 | V2 | Task 23 acceptance conflicts with its own body on `Approved` (C-012) | High |
| U-005 | V2 | Task 24 wrong module for `ALLOWED_STATUSES` (C-013) | High |
| U-006 | V3 | The "not built" line has no writer (C-005) | High |
| U-007 | V3 | `test_turn_end_marker.py` ordering (C-007) | Medium |
| U-008 | V3 | Task-size splits and extra dependency gaps | Low |
| U-009 | V1 | Acceptance gaps in Tasks 17 and 28 (C-016) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | The plan's wave order (review wave 9, `plan-writes` wave 10) is the order an implementer must follow, so a verb cannot run before its wave | C-001 (all three) | UNSTATED | High: if verbs are not wave-gated, `plan-writes` can run before the review and C-001 is only a missing sentence, not a design gap | Promoted |
| A-002 | Each task is implemented in isolation (the plan's own "stand alone" rule) so a missing `Depends on:` line is a defect, not cosmetic | C-008 | STATED (Plan:19 area and the workflow template) | Medium | Not promoted |
| A-003 | The shared review engine behaves as the design says (`merge` creates the ledger; `findings-v1` accepted) | C-002 | STATED (design cites trials) and partly checked by V1 and V3 | Medium | Not promoted |
| A-004 | The design text, written at an earlier commit, still matches the repository files it cites | all | UNSTATED | Medium: V2 and V3 re-read some files, none re-read all | Promoted |
| A-005 | A single reviewer sees one task plus the Constraints, so every cross-task fix must be written into the task that needs it | C-006, C-008 | STATED | Medium | Not promoted |

## Summary

- Total structural differences: 3
- Total content differences: 22
- Total contradictions: 2
- Total unique contributions: 9
- Total shared assumptions surfaced: 5 (UNSTATED: 2, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-004, C-005, C-010, C-011, C-012, C-013, X-001
