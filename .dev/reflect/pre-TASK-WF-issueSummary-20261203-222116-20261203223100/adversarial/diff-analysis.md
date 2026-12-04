# Diff Analysis: reviewer-card comparison (UC-1 pre-execution review of the issue 823 plan)

## Metadata
- Generated: 2026-12-03T22:55Z
- Variants compared: 3 (variant-1 = card 1 analyzer, variant-2 = card 2 qa, variant-3 = card 3 refactorer); files `variant-N-original.md` in this folder
- Plan under review: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md` (plan:N = line N of it)
- Categories: structural (2), content (10), contradictions (3), unique (see below), shared assumptions (3)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity | Level |
|---|---|---|---|---|---|---|
| S-001 | Finding table shape | 8 rows, ids F1 to F8, one `consumer-unknown` tag | 3 rows, ids QA-1 to QA-3 | 11 rows, ids F1 to F11 | Low | L1 |
| S-002 | Where the reviewer model is stated | heading line | heading line | heading line | Low | L1 |

## Content Differences
Each row lists who raised the point and the grade given (B = Blocking, M = Medium, N = Note, - = not raised).

| # | Topic | V1 | V2 | V3 | Severity | Level |
|---|---|---|---|---|---|---|
| C-001 | Live-test gate (plan:20, plan:92) is already satisfied because docs/designs/issue-watcher-live-test.md:112-114 already hold `NOT RUN` lines for U5, U9, U11 | B (F1) | B (QA-1) | - (coverage notes call the gate adequate) | High | L3 (guard condition) |
| C-002 | The gate covers only Tasks 6 to 9, so Tasks 2 to 5 may rewrite the runbook before the live test | - | B (inside QA-1) | "acceptable because nothing merges before Tasks 8 and 9" (coverage note) | High | L2 |
| C-003 | Task 7 says three lines of docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md "name the runbook only by path", but lines 1077, 1743, 1991 cite runbook lines (`:5`, `:202`, `:282`, `:384`) | B (F2) | - | - | High | L2 |
| C-004 | Task 2's whole-file check ("the file has no remaining sentence saying `enabled` stays `false`...", plan:46) cannot pass before Task 5 edits section 14.1 line 760 | - | - | B (F1) | High | L3 (state) |
| C-005 | Task 8 (plan:113-122) is placed before Task 9 and ends blocked when no pull request exists | - | - | B (F2) | High | L2 (dependency) |
| C-006 | Task 8 only proves a pull request exists for the branch, not that it merged; the source says "merged PR" | covered, "names the open PR rather than a merged one", reasonable | B (QA-2) | - | High | L3 (state) |
| C-007 | Option (b) of decision 2 (Task 4) has no stated rule for what the code must read, where the record file is found, and the Scope constraint (plan:22) omits `src/` and `tests/issue_watch/test_first_run.py` | M (F4) | - | M (F5, F6) | Medium | L3 |
| C-008 | SPEC.md:569 gate on the design amendment ("PR E") is not in the plan's Constraints | M `consumer-unknown` (F5) | - | - | Medium | L2 |
| C-009 | Task 6's last bullet (plan:98) requires captured switch-on/off steps that the live-test record does not contain | M (F3) | - | - | Medium | L2 |
| C-010 | Section 1.4 of the runbook says `--help` lists five commands; cli.py has six with `run-all`; no task fixes it | - | - | M (F7) | Medium | L1 |
| C-011 | Task 5 omits Task 3 from `Depends on` although its check covers section 16 | N (F8) | - | M (F3) | Medium | L2 |
| C-012 | Task 1 has no stop rule if issue 774 still claims the 14.1/17 lines | - | - | M (F4) | Medium | L2 |
| C-013 | Wording-level notes (Task 1 bullets, "five documents" vs seven files, `first_run` callers, lines 797 and 825 not named, Task 9 pin test justified) | N (F6, F7, F8) | N (QA-3) | N (F8 to F11) | Low | L1 |

## Contradictions
| # | Point of conflict | Position A | Position B | Impact |
|---|---|---|---|---|
| X-001 | Are Tasks 2 to 5 allowed to run before the live test? | V2 QA-1: the gate must also cover the rewrite tasks, otherwise "after the live test is finished" is not enforced | V3 coverage note: acceptable because nothing merges before Tasks 8 and 9 | High |
| X-002 | Is Task 8 correct as written? | V2: Blocking (Missing), no merge check | V1: covered, reasonable self-reference; V3: content fine but order broken (Blocking) | High |
| X-003 | Grade of C-003 (stale line citations in a design reference) | V1: Blocking (Decision) | Calibrator note: arguably Medium, drift is in a reference doc not in the runbook | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | C-003 (false "path only" claim), verified by Grep of the three lines | High |
| U-002 | V3 | C-004 (check cannot pass in plan order) | High |
| U-003 | V3 | C-010 (run-all missing from section 1.4) | Medium |
| U-004 | V1 | C-008 (SPEC:569 gate) | Medium |
| U-005 | V2 | C-006 (merge state) | Medium |

## Shared Assumptions
| # | Agreement source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | All three treat a `blocked` task as stopping the run | `/sc:implement` stops, or at least reports failure, when a task ends blocked, so ordering matters | UNSTATED | yes |
| A-002 | V1, V2, V3 on Task 8 | The pull request is opened only after the plan's last task runs (by `/sc:pr-submit` under `--submit`), so its number cannot exist while Task 8 runs earlier | UNSTATED | yes |
| A-003 | V1, V2 on C-001 | The `U5/U9/U11: NOT RUN` lines stay NOT RUN until the Orca restart at the end of all work; the executor cannot make them pass | STATED (issue text, live-test record line 134) | no |

## Summary
- Structural 2, content 13, contradictions 3, unique 5, shared assumptions 3 (UNSTATED 2, STATED 1, CONTRADICTED 0)
- Taxonomy coverage: L1 = S-001, S-002, C-010, C-013; L2 = C-002, C-003, C-005, C-008, C-009, C-011, C-012; L3 = C-001, C-004, C-006, C-007
- Highest severity: C-001, C-002, C-003, C-004, C-005, C-006, X-001, X-002
- total_diff_points (S + C + X + A) = 2 + 13 + 3 + 3 = 21
