# Diff Analysis: reviewer card comparison (UC-1 pre review of the issue 1183 plan)

## Metadata

- Generated: 2026-12-04T17:48:00Z
- Variants compared: 2 (Variant 1 = reviewer 1, analyzer lens; Variant 2 = reviewer 2, qa lens). Files: `variant-1-original.md`, `variant-2-original.md` in this folder.
- Subject under review: the tasklist `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md` against its design `source.md`.
- Total differences found: 17 (structural 2, content 9, contradictions 1, unique 4 listed in a separate table, shared assumptions 4 UNSTATED or partly stated)
- Taxonomy: each point carries exactly one level, L1 surface, L2 structural, L3 state-mechanics.
- Note on inputs: both cards were truncated by the harness at the end (Variant 1 at "## Check", Variant 2 inside "Checked and clean"); the findings tables are complete.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Section set | Verdict, Findings (5 rows), "Follow-up candidates", "## Check" (cut off) | Verdict, Findings (3 rows), "Checked and clean" (cut off) | Low | L1 |
| S-002 | Finding id scheme and grade labels | `R1-n`; grades Blocking (Decision), Medium, Note | `QA-nn`; grades Blocking (Decision), Note | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Task 11 acceptance fails between Task 6 and Task 13 (shipped table hash stale) | R1-1, Blocking (Decision): traces `check_table` refusal (`estimate_lookup.py:971-976`), `_look_up` early return (`:1410-1412`), `True == None` on `thin`; offers three fixes (move Task 11 after Task 13, regenerate right after Task 6, or declare the red window) | QA-01, Blocking (Decision): same lines, marked `[INFERRED from source, not executed]`; offers two fixes (reschedule after regeneration or account for the expected failure) | Low (they agree on the defect and grade) | L3 |
| C-002 | Task 3 says T-20 to T-22 fail before the rounding change, but T-22 (exact total preserved) passes before it | not raised | QA-02, Blocking (Decision) | High | L3 |
| C-003 | `./artifacts/` after "run from the repository root" in Tasks 13 and 15 resolves to the project-root `artifacts/` folder, not the package's | R1-2, Medium | not raised | Medium | L2 |
| C-004 | T-26 raw substring check against a wrapped module docstring | R1-3, Note | not raised | Low | L1 |
| C-005 | Task 11 rationale says the T-24 expression "holds in every phase" while saying it is false with no class lookup | R1-4, Note | not raised | Low | L1 |
| C-006 | Task 9 cites "Copied unedited" at line 148; it is at line 146 | R1-5, Note | not raised | Low | L1 |
| C-007 | Coverage evidence given to reviewers omitted T-11, T-15, T-21, T-22, T-28 | not raised | QA-03, Note (owners found: Tasks 2, 7, 3, 9 and 10) | Low | L2 |
| C-008 | Overall verdict | FAIL, one blocking finding | FAIL, two blocking findings | Low | L2 |
| C-009 | Lens and reach | code anchors, task order, tests going red between tasks | coverage of FR and T ids, observability of acceptance checks | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Does the plan's declared red window (Task 6 acceptance) cover Task 11? | Task 6 names the expected failure only for `tests/estimate/test_estimate_table.py -k shipped`, not for the record test | the card says "The temporary hash failure explicitly expected in Task 6 is not it" and is cut off; its QA-01 still blocks Task 11 | Low (the two do not conflict on the outcome) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | R1-2 path ambiguity of `./artifacts/` (Tasks 13, 14, 15) | Medium |
| U-002 | 2 | QA-02: a pre-change failure check no correct test can meet | High |
| U-003 | 1 | the mechanism trace behind C-001 (why the assertion evaluates `True == None`) | Medium |
| U-004 | 2 | QA-03 audit of the coverage evidence itself against the requirements file | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status | Level |
|---|---|---|---|---|---|---|
| A-001 | The executor of the plan runs each task's acceptance criteria literally at the end of that task, so an unmeetable check blocks that task | C-001 | UNSTATED (the plan does not say who runs them; `/sc:implement` per-task review does) | High | promoted | L3 |
| A-002 | The red window created by editing `refs/estimate.md` reaches Task 11 only; no other task between Task 6 and Task 13 runs a test that needs a matching shipped table | C-001 | UNSTATED (neither card lists the other tasks' test runs) | High | promoted | L3 |
| A-003 | The line numbers cited in tasks are right at the current base | C-006 | STATED (R1-5 found one wrong); the rest are unchecked | Low | not promoted | L1 |
| A-004 | Regenerating the table immediately after Task 6 is safe because no later task edits the hashed file `refs/estimate.md` | C-001 | UNSTATED | Medium | promoted | L3 |

## Summary

- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 1
- Total unique contributions: 4
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002 (High), A-001 (High), A-002 (High)
- Points counted for convergence (S + C + X + A): 16; taxonomy coverage: L1 6 points, L2 5, L3 5.
