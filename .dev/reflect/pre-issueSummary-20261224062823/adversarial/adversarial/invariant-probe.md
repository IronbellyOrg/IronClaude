# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Run by a separate sub-agent. It read the code and ran no tests. Paths: code in `src/superclaude/cli/issue_watch/`, tests in `tests/issue_watch/`.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Task 1 alone passes its check: config loads with roles off, the five accounts give the stated lines, the new test fails on today's code | ADDRESSED | LOW | `cycle.py:340-365`, `691-692`, `801-812`; `predicates.py:298-319`; `test_cli.py:451`, `630`; `test_first_run.py:446` |
| INV-002 | interaction_effects | Task 2's seeded old entry does not break the later good run, and both temporary reorderings make the test fail | ADDRESSED | LOW | `record.py:919-936`, `991-995`; `cycle.py:1312-1318`; `test_cycle.py:2140` |
| INV-003 | collection_boundaries | Task 3's new text keeps all five pinned phrases and no other test pins the old sentence | ADDRESSED | LOW | `cli.py:567`; `test_cli.py:3209-3228`; `test_dispatch.py:718-721`; `dispatch.py:93` |
| INV-004 | sufficiency_challenge | With the agreed rewording, Task 5's check can pass; only one guide line carries `dispatch.py` line numbers | ADDRESSED | LOW | guide lines 875, 946; `dispatch.py:358-500`; `cli.py:555-587` |
| INV-005 | guard_conditions | Task 5's sentence "loss lines compare who can approve today with who could with role approval on" holds for roles-off configs only: the "before" side is always computed with roles off | UNADDRESSED | LOW | `cycle.py:801-812`; guide line 232 |
| INV-006 | count_divergence | The signed-in account gap (no `owner_account_id`) affects gain lines too, not only losses | ADDRESSED | MEDIUM | `cycle.py:691-692`, `1278`; `predicates.py:309-310` |

## Summary

- **Total findings**: 6
- **ADDRESSED**: 5
- **UNADDRESSED**: 1
  - HIGH: 0
  - MEDIUM: 0
  - LOW: 1
