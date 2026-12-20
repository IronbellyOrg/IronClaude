
## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | Variant 2 | 82% | Both advocates: more confirmed findings (F4 to F6, F8 verified). |
| S-002 | Variant 1 (grade accuracy) | 75% | Both advocates in round 2: Variant 2's F1 and F2 drop to Medium, F3 splits; Variant 1's two Blocking grades stand. |
| S-003 | Variant 1 | 70% | Absolute citations and a `limitations` block; variant 2 advocate rated it 55%. |
| C-001 | Variant 2 | 90% | Proposal (Blocking) plus split notice (Medium); seven-files part withdrawn by its own advocate. |
| C-002 | Variant 1 | 95% | Variant 2's advocate conceded in round 1 and round 2; asks.py:108 and test_asks.py:1397-1398. |
| C-003 | Variant 2, regraded Medium | 88% | Both: no step measures the diff; Constraints do reach the executor per task, but no task adds up a total. |
| C-004 | Variant 2, regraded Medium | 78% | Launch gate runs full test and lint; verify-sync and the file list are not checked per task. |
| C-005 | Variant 2, Medium | 90% | relay.py:489-513; store.py:174-180. |
| C-006 | Variant 2, Medium | 90% | PLAN lines 88 and 92. |
| C-007 | Variant 2, Note | 86% | Both: indirect coverage through `own_project_asks`. |
| C-008 | Variant 2, Notes | 76% | F8 true; F7 qualified; F9 out of scope. |
| X-001 | Variant 1 | 95% | The sweep returns open asks only; two asks exist in the decision-ledger reader. |
| A-001 | QUALIFY (both) | 85% | Proposal is a required deliverable (owner ruling); split notice is conditional. |
| A-002 | REJECT as stated (both) | 85% | Constraints are read per task; a total across tasks is never checked. |
| A-003 | REJECT (both) | 88% | The launch gate runs full test and lint but not the line count or file list. |

## Convergence Assessment

- Points resolved: 15 of 15 (agreed by both advocates after round 2; the shared-assumption points agree on QUALIFY or REJECT)
- Alignment: 100% (stable over round 1 and round 2 on every point except S-002, A-001, A-002, where the advocates started apart and converged)
- Threshold: 80%
- Taxonomy coverage: L1 (S-003, C-008), L2 (nine points), L3 (C-002, C-006, X-001, A-003): all covered, no forced round
- Invariant probe gate: 1 HIGH UNADDRESSED invariant (INV-018) and 9 MEDIUM UNADDRESSED; MEDIUM items warn only
- Status: BLOCKED_BY_INVARIANTS (diff-point agreement is above the threshold); the blocking item is a sufficiency challenge whose causes (INV-001 to INV-004) the orchestrator folds into the refactoring plan without a further debate round, so the pipeline reports partial
- Unresolved points: none among the 15 diff points; INV-018 is the open invariant
