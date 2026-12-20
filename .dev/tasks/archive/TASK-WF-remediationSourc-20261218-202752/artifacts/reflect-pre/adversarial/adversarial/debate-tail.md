
## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | Variant 2 | 85% | More confirmed findings after regrading (2 Blocking, 2 Medium, 3 Note). |
| S-002 | Neither | 90% | Self-reports do not establish identity; telemetry only. |
| C-001 | Both (Blocking, Decision) | 95% | Same finding; one fix with C-002. |
| C-002 | Variant 2 | 85% | Variant 1's advocate withdrew its Note grade in round 2; managed-workspace.md:44-48. |
| C-003 | Variant 2, Medium | 88% | Citation corrected to plan:84 and plan:132. |
| C-004 | Variant 2, Medium | 88% | Fixtures defined only in tests/sweep/conftest.py. |
| C-005 | Variant 2, Note | 70% | Both advocates; plan:121 tells the implementer to read `_block_text`. |
| C-006 | Variant 2, Note | 70% | Both advocates; spec:83-86 lists them as cheap notes. |
| C-007 | Variant 1 | 80% | Not a plan defect. |
| C-008 | Variant 2, Note | 85% | Confirmed in code (asks.py:656, relay.py:181-187). |
| X-001 | Variant 2 | 80% | The plan says a split happens but has no step that does it. |
| A-001 | ACCEPT narrowed | 75% | Source order proven, one branch follows from the plan's silence. |
| A-002 | QUALIFY | 75% | Counting method stated; the estimate is not needed. |
| A-003 | ACCEPT | 90% | spec:41 is the acceptance check the rule rests on. |

## Convergence Assessment

- Points resolved: 14 of 14 (agreed by both advocates after round 2)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-002, C-007), L2 (nine points), L3 (C-008, A-001, A-002): all covered, no forced round
- Invariant probe gate: 4 HIGH UNADDRESSED (INV-003, INV-005, INV-006, INV-016), 4 MEDIUM UNADDRESSED, 1 conditional (INV-007)
- Status: BLOCKED_BY_INVARIANTS (diff-point agreement is above the threshold); the blocking items are folded into the refactoring plan without a further debate round, so the pipeline reports partial
- Unresolved points: none among the 14 diff points; INV-016 is the open invariant
