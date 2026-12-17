# Diff Analysis: reviewer-card comparison, second review (regenerated plan for issue 823)

## Metadata
- Generated: 2026-12-03T23:32Z
- Variants compared: 3 (variant-1 = card 1 analyzer, variant-2 = card 2 qa, variant-3 = card 3 refactorer); files `variant-N-original.md` in this folder
- Plan under review: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md` (plan:N = line N of it); source `source.md` in the same folder
- Context: the plan was regenerated after a first review; the first-review findings are M-1 to M-16 (`.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/adversarial/merged-verdict.md`)
- Categories: structural (1), content (10), contradictions (3), unique (4), shared assumptions (3)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity | Level |
|---|---|---|---|---|---|---|
| S-001 | Card shape | 7 rows R1-1 to R1-7, a suspicion-by-suspicion check list | 3 rows QA-1 to QA-3 plus an adherence summary and a "FAIL" verdict line | 7 rows R3-1 to R3-7, suspicion results and fixed-finding list | Low | L1 |

## Content Differences
(B = Blocking, M = Medium, N = Note, - = not raised)

| # | Topic | V1 | V2 | V3 | Severity | Level |
|---|---|---|---|---|---|---|
| C-001 | Task 9 can only end blocked in the normal flow (no pull request carries the runbook change before the run pushes; plan:138, plan:141) and its fallback has no task or owner | M (R1-1) | - | B Missing (R3-1) | High | L2 |
| C-002 | Task 9's "exactly one line naming a pull request" (plan:141) cannot pass: the record already names pull request 1027 at docs/designs/issue-watcher-live-test.md:93 | - | B Decision (QA-1) | - | High | L3 (count/guard) |
| C-003 | Task 6's bullet (plan:106) says passing the retry-gate test "shows `AUTO_RETRY_ALLOWED` and the record agree"; `_assert_gate_coupling` returns at once when the gate is False (test_auto_retry_gate.py:47-59) | N (R1-5) | B Decision (QA-2) | - | Medium | L3 (guard) |
| C-004 | Option (b) scope omits `dispatch.py` and its test while Task 2's check requires `dispatch.py` to handle the new `failed` reason (plan:24, plan:53; dispatch.py:435-443) | M (R1-2) | - | M (R3-4) | Medium | L2 |
| C-005 | The live-test record cites runbook line numbers at lines 52, 94, 95 and Task 7 limits its edits to section citations (plan:114, plan:117) | M (R1-3) | - | - | Medium | L2 |
| C-006 | `"enabled": false` as switch-off holds only when no failed first-run report exists (dispatch.py:435-443); Task 3's check covers commands only (plan:61, plan:66) | M consumer-unknown (R1-4) | - | - | Medium | L3 (state) |
| C-007 | A run blocked at Task 6: the plan says "reports partial" and "unfinished draft" but not that nothing is pushed (M-16 residue); wording "Tasks 6 to 9 did not start" (plan:21, plan:23, plan:100) | N (R1-6) | - | M (R3-2) + N (R3-7) | Medium | L2 |
| C-008 | Task 4 orders the owner's list cron install, read first-run.txt, then dry run; a real sweep switches the repository on, so the dry run (runbook:922) must come first | - | - | M (R3-3) | Medium | L3 (state) |
| C-009 | Wording: Task 3's heading name and check section, Task 4's anchor list omits `#2-the-configuration-file` (plan:61, plan:67, plan:77, plan:125) | N (R1-7) | - | N (R3-5, R3-6) | Low | L1 |
| C-010 | The T1 coverage matrix omits separate rows for the corrected line 838 and U2's PASS and for M-5 to M-16 (t1-card.md:14-21) | - | N (QA-3) | - | Low | L1 |

## Contradictions
| # | Point of conflict | Position A | Position B | Impact |
|---|---|---|---|---|
| X-001 | Grade and fix for Task 9's inability to finish (C-001) | V3: Blocking (Missing), add a step or task that writes the line after the pull request exists | V1: Medium, add a follow-up task or a closeout check | High |
| X-002 | Grade of the Task 6 test-reason (C-003) | V2: Blocking (Decision), the stated reason for an acceptance check is unsupported | V1: Note, the other Task 6 bullets carry the real check | Medium |
| X-003 | Grade of the M-16 residue (C-007) | V3: Medium | V1: Note | Low |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V2 | C-002 (the count that cannot pass), checkable at record line 93 | High |
| U-002 | V1 | C-005 (record line cites at 52, 94, 95) | Medium |
| U-003 | V1 | C-006 (failed report overrides `enabled: false`) | Medium |
| U-004 | V3 | C-008 (dry run after cron install) | Medium |

## Shared Assumptions
| # | Agreement source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | V1, V3 on Task 9 | No pull request that carries the runbook change exists when Task 9 runs, because the implement run has pushed nothing yet | UNSTATED | yes |
| A-002 | V1, V3 on C-001 and C-007 | The implement-stage run does not itself commit or push the runbook change before Task 9 (the plan never tells it to; the launch prompt's commit and push block runs "After the last step") | UNSTATED | yes |
| A-003 | all three | The first-review fixes M-1 to M-4 and M-6 to M-15 are in the plan as the cards say | STATED (V1 and V3 list them; V2 says it did not re-report them) | no |

## Summary
- Structural 1, content 10, contradictions 3, unique 4, shared assumptions 3 (UNSTATED 2, STATED 1, CONTRADICTED 0)
- Taxonomy coverage: L1 = S-001, C-009, C-010; L2 = C-001, C-004, C-005, C-007; L3 = C-002, C-003, C-006, C-008
- Highest severity: C-001, C-002, X-001
- total_diff_points (S + C + X + A) = 1 + 10 + 3 + 3 = 17
