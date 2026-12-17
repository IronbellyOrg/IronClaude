# Diff Analysis: reviewer cards (3 variants, plan TASK-WF-planDecision6BFo-20261114-174909)

## Metadata
- Variants: V1 (sonnet/analyzer, PASS-WITH-NOTES), V2 (haiku/qa, FAIL), V3 (opus/refactorer, FAIL)
- Distinct findings after grouping: 17 (M1-M17). Categories: structural 2, content 11, contradictions (verdict) 1, unique 3, shared assumptions 0

## Structural differences
| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Verdict | PASS-WITH-NOTES | FAIL | FAIL | High |
| S-002 | Finding count / depth | 6 findings, no blocking | 3 findings, all blocking | 9 findings, 2 blocking | Medium |

## Content differences (grouped)
| # | Topic (level) | V1 | V2 | V3 |
|---|---|---|---|---|
| C-001 | M1 adoption source worktree.json absent after `--pipeline none` (L3) | - | - | F1 blocking |
| C-002 | M2 approval row needs plan hash before one exists; lock cannot span (L3) | - | F2 blocking | F2 blocking |
| C-003 | M3 start-once uniqueness and crash recovery tests (L3) | - | F2 (second half) | - |
| C-004 | M4 FileStore.lock needs pre-created lock file; LockHeld retry (L3) | F1 medium | - | F3 medium |
| C-005 | M5 label approval lacks Status condition (L2) | - | F1 blocking | - |
| C-006 | M6 GET-only test vs GraphQL edits read (L3) | - | F3 blocking | - |
| C-007 | M7 T11 test list omits constants, accepted/rejected lists (L1) | F2 medium | - | (not checked) |
| C-008 | M8 T8/T9/T10 dependency order wording (L2) | F3 medium | - | - |
| C-009 | M9 login vs id mapping in T4 (L3) | F4 minor | - | - |
| C-010 | M10 line numbers on origin/master unverifiable (L1) | F5 minor | - | - |
| C-011 | M11 no numbered open items after Q35-Q41 (L1) | F6 minor | - | - |
| C-012 | M12 tech reference doc not in any task (L2) | - | - | F4 medium |
| C-013 | M13 test_issue_command pins --pipeline row (L2) | - | - | F5 medium |
| C-014 | M14 plugin guard mirror byte-identity test (L2) | - | - | F6 medium |
| C-015 | M15 publish_pending not callable from package; T14 bundles too much (L2) | - | - | F7 medium |
| C-016 | M16 contract section 5 Worktree slot and brief template drift (L2) | - | - | F8 medium |
| C-017 | M17 comments read should reuse _argv_rest_page (L1) | - | - | F9 minor |

## Contradictions
| # | Point | Positions |
|---|---|---|
| X-001 | M5, M6 severity: V2 blocking; V1 and V3 did not raise them | Decided on evidence in debate-transcript.md |
| X-002 | M2 and M1 blocking per V2/V3; V1 checked "main.py, record.py:370..." and gave PASS-WITH-NOTES without covering T9 | V1 did not read T9 flow against T3 key |

## Unique contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V3 | M1, M12-M17 (code and test cross-reference defects) | High |
| U-002 | V2 | M5, M6 (source-condition and test-wording issues) | Medium |
| U-003 | V1 | M7, M8, M9 (test lists, dependency wording, mapping) | Medium |

## Shared assumptions
None promoted. The three cards all assume the repo state at base 0406ef5b0 and that origin/master line numbers (T16, T17) are not checkable here; STATED in V1 F5.

## Taxonomy coverage
L1 surface: C-007, C-010, C-011, C-017 (4). L2 structural: C-005, C-008, C-012..C-016 (7). L3 state-mechanics: C-001..C-004, C-006, C-009 (6). Gate passed; no forced round.
