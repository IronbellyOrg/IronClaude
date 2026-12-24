# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

The probed consensus is the plan plus one new rule: an expected entry whose file the candidate skipped as a whole is a problem.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | a renamed test always has a new id to check | ADDRESSED | HIGH | record.py:136-141; ci_selection.py:1121-1129 |
| INV-002 | guard_conditions | the file of an entry is the text before `::` (wrong for a rename line: it gives the old file) | UNADDRESSED | MEDIUM | plan line 32; ci_selection.py:1123 |
| INV-003 | interaction_effects | a rename line to a skipped file already fails (a ledger row on the old id silences it) | UNADDRESSED | MEDIUM | ci_selection.py:1131 |
| INV-004 | collection_boundaries | one record shows the skip (each shard writes its own list) | UNADDRESSED | MEDIUM | lanes.yaml:19-32; ci_selection.py:988-1006 |
| INV-005 | sufficiency_challenge | users list both names (listing only the old one passes) | UNADDRESSED | MEDIUM | ci_selection.py:1125-1129 |
| INV-006 | sufficiency_challenge | every new non-passing test has an id (an unlisted new file skipped whole is no difference) | UNADDRESSED | MEDIUM | ci_selection.py:803; record.py:136-141 |
| INV-007 | state_variables | a renamed test's new id is new (rename onto a deleted skipped test's name) | UNADDRESSED | LOW | ci_selection.py:1115-1129 |
| INV-008 | state_variables | a renamed test is still collected (deselected new name) | UNADDRESSED | LOW | record.py:125-134; ci_selection.py:808-816 |
| INV-009 | collection_boundaries | an arrow splits a line in one place | UNADDRESSED | LOW | plan line 30 |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 1
- **UNADDRESSED**: 8
  - HIGH: 0
  - MEDIUM: 5
  - LOW: 3
