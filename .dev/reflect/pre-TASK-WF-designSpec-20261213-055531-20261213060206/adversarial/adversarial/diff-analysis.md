# Diff Analysis: reflect reviewer card comparison (UC-1, plan vs design spec)

## Metadata
- Generated: 2026-12-13T06:27:00Z
- Variants compared: 2 (variant 1 = reviewer 1, analyzer lens, 12 findings; variant 2 = reviewer 2, qa lens, 7 findings)
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md` against its spec `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`
- Total differences found: 28
- Categories: structural (3), content (13), contradictions (4), unique (8), shared assumptions (4)
- Taxonomy tags: L1 surface, L2 structural, L3 state-mechanics (see per-row tag)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card layout | Narrative card: "What I checked", prose per finding, "Correctness gaps" section | Table card: verdict line, deviations table, coverage summary | Low | L1 |
| S-002 | Grading vocabulary in the card body | Blocking / Medium / Note with Decision or Missing label | Taxonomy category "Drift" plus HIGH / MEDIUM labels in the table, while its findings block marks all 7 findings blocking | Medium | L1 |
| S-003 | Findings block validity | Failed the parser first (quote of 11 characters, stray empty findings-v1 fence); valid after one re-ask | Valid on first parse | Low | L3 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 5: route line in the revision log vs "byte-identical" default output (plan:91, plan:94, source.md:24) | Blocking (Decision); adds that no golden baseline is captured first (F1) | Blocking (Decision) (F1) | Low |
| C-002 | Task 12 acceptance vs Task 14 (plan:189-194, 219-224) | Blocking (F2) | Blocking (F2) | Low |
| C-003 | Task 13 "existing reviser tests pass" vs plugin byte-equality test (tests/agents/test_workflow_reviser_readonly.py:52-55) until Task 18 | Blocking (F3) | Blocking (F3) | Low |
| C-004 | Task 6 parses a findings-v1 block with anchors; the default panel engine writes findings-v2 | Blocking (F4) | Not raised | High |
| C-005 | Spec order "tests first (red)" (source.md:207) vs plan phase order | Medium (F7) | Blocking (F4) | High |
| C-006 | Final verification list (source.md:207) vs Task 18 | Blocking, bundled with the missing all-ids-rejected failure-injection case (F6) | Blocking, verification only (F5) | Medium |
| C-007 | Spec says the plan must carry its risks (source.md:211) | Blocking (Missing), bundled with PR notes (F5) | Blocking (Missing) (F6) | Medium |
| C-008 | Pull-request notes: OQ-1, OQ-2, gate follow-up issue, issue 905 (source.md:213-218) | Bundled in F5 | Blocking (Missing) (F7), counts the issue 905 hand-off as plan work | Medium |
| C-009 | refs/remediation.md lines 83 and 88 and the pin test at test_workflow_remediation.py:1158-1169 vs Task 9 and Task 12 | Medium (F8) | Not raised | Medium |
| C-010 | Task 3 and Task 4 both rewrite the CLI tests (lines 132-185) | Medium (F9) | Not raised | Medium |
| C-011 | Task 8 literal `rg` check matches lines Task 9 rewrites | Note (F10) | Not raised | Low |
| C-012 | Task 4: ValueError from route() is not turned into an E-REMEDIATE exit | Note (F11) | Not raised | Low |
| C-013 | Task 18 has no Covers line | Note (F12) | Not raised | Low |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of the tests-first order defect | Medium: "cannot be shown after those tasks ran" but nothing named rests on it | Blocking (Decision): no scheduled old-code run for Task 7's red-test acceptance | High |
| X-002 | Grade of the missing final verification | Blocking (Missing) | Blocking (Missing) but the plan runs three test files, sync and diff checks | Medium |
| X-003 | Whether the issue 905 hand-off belongs to the plan | Pull-request note | Required closeout work of the plan (source.md:218 says the coordinator closes or narrows it after merge) | Medium |
| X-004 | Whether the Task 6 format claim is a defect of the plan or of the spec | Defect of the plan (blocking) | Silent; its coverage summary calls the plan adherent on this unit | High |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | F4: findings-v1 vs findings-v2 and anchors | High |
| U-002 | 1 | F8: stale lines in refs/remediation.md and an unlisted pin | Medium |
| U-003 | 1 | F9: shared CLI tests between Task 3 and Task 4 | Medium |
| U-004 | 1 | F11: uncaught ValueError path in Task 4 | Medium |
| U-005 | 1 | F10 and F12: a check that matches too early, a task with no Covers line | Low |
| U-006 | 2 | Coverage summary: 17 spec units audited (10 parsed + 7 body units), 9 adherent | Low |
| U-007 | 2 | Claim that the coverage matrix holds false-positive matches (INF-127, 128, 131) | Medium |
| U-008 | 2 | Verdict "FAIL" with a recommendation to revise before implementation | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Classification | Impact | Status |
|---|------------|------------------|----------------|--------|--------|
| A-001 | Each task must leave the existing tests green at its own boundary, so an existing test that fails between two tasks is a defect of the plan | C-002, C-003 | UNSTATED | A test that fails only until a later planned task is a plan defect only if the task says it passes at that point | Promoted |
| A-002 | The sentence "Risks that the plan must carry" in the spec is a binding requirement on the plan file, not on the pull-request text | C-007, C-008 | UNSTATED | Decides whether C-007 is a Missing deliverable | Promoted |
| A-003 | The spec's "Order: tests first (red)" is a binding order for the plan, not a suggestion | C-005 | UNSTATED | Decides the grade of C-005 | Promoted |
| A-004 | The plan's file and line citations are correct | all | STATED (variant 1 verified them) | None | Not promoted |

## Summary
- Total structural differences: 3
- Total content differences: 13
- Total contradictions: 4
- Total unique contributions: 8
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-004, C-005, X-001, X-004
