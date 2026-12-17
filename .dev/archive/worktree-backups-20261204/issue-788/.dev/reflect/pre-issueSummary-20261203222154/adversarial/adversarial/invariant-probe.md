# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: debate/round2.5-fault-finder.md (independent fault-finder; no Stage 1 branch-trace.md exists; nothing was run).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The two tests alone show "no second start happens"; the tests never call Orca `worker-start`, they exercise the primitives the coordinator must consult | UNADDRESSED | MEDIUM | PLAN:15 Goal says "starts no second worker"; the only gate on `worker-start` is prose (WORKER-CONTRACT.md:422, 431, 434); gates G2 (helpers to CLI verbs), G3 (coordinator behaviour), G4 (`worker-list` read-back) are not shown |
| INV-002 | sufficiency_challenge | Task 2 shows recovery "finds the Dispatch through the adoption row and the pointer" | UNADDRESSED | MEDIUM | `src/superclaude` has no reader of `by-dispatch/` (only `write_dispatch_pointer`, handoff.py:548-578, and prose at WORKER-CONTRACT.md:434); the lookup is test-side code, a round trip of the literal `ctx_788`; partial states (row started with no pointer; handoff started with row uncertain) never entered |
| INV-003 | sufficiency_challenge | Library calls stand for the CLI verbs the coordinator runs | UNADDRESSED | LOW | cli.py:147-150 (issue folder basename must equal the issue number), cli.py:360-366 (`--set` values are strings), cli.py:43-53 (`blocked` and `conflict` print JSON with exit 0, `ApprovalError` maps to `refused:`) |
| INV-004 | state_variables | The adoption key (issue, stage) is the same on both wakes; the test hard-codes "implement" | UNADDRESSED | MEDIUM | approval_record.py:126-129 (row path embeds the stage), 247-265 (another stage gives `created`); CLI default stage is `plan` (cli.py:58); WORKER-CONTRACT.md:431 does not say where the stage string comes from |
| INV-005 | guard_conditions | "Revision still 2" holds only because the second mark carries `execution.*` keys | ADDRESSED (in part) | LOW | handoff.py:479-481, 625, 639-650: a same-state mark without execution keys would write revision 3; the test fails loudly, not silently |
| INV-006 | state_variables | A lost reply always leaves the row `uncertain` | UNADDRESSED | LOW | a crash before `adopt-mark uncertain` leaves `reserved`; approval_record.py:248-253 and 287-291 treat both alike, so no divergence |
| INV-007 | count_divergence | Revision 2 and one intent file are what the coordinator would see | UNADDRESSED | LOW | the real coordinator makes H3 and H5 same-state marks first (WORKER-CONTRACT.md:428, 430), reaching start-reserved at revision 4; the plan's numbers are right for its own path (handoff.py:615) |
| INV-008 | collection_boundaries | Finding the record through the pointer in `read_all` tests the pointer | UNADDRESSED | LOW | one-element list; the pointer-body and `dispatch_id` comparisons still discriminate; two attempts for one issue not exercised (handoff.py:434) |
| INV-009 | interaction_effects | Notes 1, 2 and 7 (pin the reason, share a helper, share a directory) do not interact badly | ADDRESSED | LOW | the shared helper must stop at the lost reply; two different lock files, no nested lock (approval_record.py:90-105, handoff.py:429-430); the pinned reason and the `create_start_intent` check cover different guards |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 2 (INV-005 in part, INV-009)
- **UNADDRESSED**: 7
  - HIGH: 0
  - MEDIUM: 3 (INV-001, INV-002, INV-004)
  - LOW: 4 (INV-003, INV-006, INV-007, INV-008)

Gate result: no HIGH-severity UNADDRESSED item, so the invariant probe does not block convergence. The three MEDIUM items are logged as warnings: WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s) detected, items INV-001, INV-002, INV-004. They do not block convergence but are carried into the merged verdict as follow-up Notes.
