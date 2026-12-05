# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was an independent general-purpose agent, read-only. It probed the consensus reached after Round 2 (FAIL; Blocking B1, B2=QA-4, B3=QA-2, QA-3). The orchestrator re-read the contract lines behind INV-005, INV-007 and INV-008 (WORKER-CONTRACT.md:139, :328, :431, :434, :449) and confirmed them.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Adding an O9 row to `STANDING_ORDERS` is enough to make Task 3's pytest pass | UNADDRESSED | MEDIUM | TESTS:4601-4618 delete a phrase across the whole contract and expect that order's own message. An O9 key phrase that also occurs in O1-O8 trips the earlier order first. For example, "without asking" is in O1 (CONTRACT:309, TESTS:4489). The fix also needs: the bullet placed before the closing sentence (TESTS:4592-4594, CONTRACT:318); the prefix `- 2026-12-04 (O9):` (TESTS:4588); the message "eight order bullets" updated (TESTS:4584) |
| INV-002 | interaction_effects | O9 placement does not interact with the closing-sentence check | UNADDRESSED | LOW | PLAN:63 "after the existing orders O1 to O8"; TESTS:4592 takes the last non-empty line as the closing sentence |
| INV-003 | collection_boundaries | The new sub-bullets do not collide with the `_PM_ORDER` first-occurrence checks | ADDRESSED (one gap) | LOW | TESTS:5328-5330. Task 1 has the "no `_PM_ORDER` phrase before the end" criterion (PLAN:44); Task 2 has none. If the accounting sub-bullet quoted "Archive and then delete worktree", the order test would fail. That failure would be visible, not silent |
| INV-004 | interaction_effects | Appending the Never entry and inserting text into line 446 break no existing test | ADDRESSED | LOW | TESTS:5396-5400, 5148-5150, 5279, 5409; the other contract readers do not slice on lines 446 or 457 |
| INV-005 | guard_conditions | "No hand-back pending" can become true again after a hand-back round | UNADDRESSED | MEDIUM | PLAN:19, :32; SPEC:15. The run note keeps "remaining sent" and the `HANDBACK STOPPED` lines (CONTRACT:449), and nothing clears them. A later done closeout swaps the mark for `terminal-pending` (PLAN:36) but may never release. Waiting rows are not unexplained, so nobody is told (PLAN:50). No walkthrough case covers it (PLAN:86) |
| INV-006 | interaction_effects | The Never entry permits every release path the sub-bullet defines | UNADDRESSED | MEDIUM | PLAN:63 (Never entry); PLAN:38 (a person's order reopens `not-releasable`; late order after the worktree is deleted). A reopened `not-releasable` mark does not meet the three conditions of the order (PLAN:36). The state a reopened mark returns to is never named; SPEC:110 still says `asked`, which SPEC:17 drops |
| INV-007 | state_variables | The adoption row and its `by-dispatch` pointer can hold several Dispatches per issue, one per retry | UNADDRESSED | MEDIUM | The adoption row is keyed by issue and stage only; a new attempt gets `already-started` (CONTRACT:431); `adopt-mark` refuses a second `started` (CONTRACT:434). PLAN:34 ("every retry is a new Task, so one issue can have several") and the PLAN:86 retries case rest on CONTRACT:328, which is about supervised Tasks. This fails safe: the terminal is kept |
| INV-008 | guard_conditions | A row that is `reclaimable` with next action `release` has no open terminal ask (S14) | UNADDRESSED | MEDIUM | S14 applies to every open worker terminal (CONTRACT:139); no order changes S14 (CONTRACT:318); the releasable-row test (PLAN:37) never checks for an open ask. Whether Orca can report `reclaimable` while an ask is open is unverified |
| INV-009 | count_divergence | "Eight codes" agrees with where the codes are allowed | ADDRESSED (as M1) | LOW | PLAN:35; SPEC:91-92 |
| INV-010 | sufficiency_challenge | Fixing B2 alone makes the vocabulary test pass | ADDRESSED | LOW | The only extra hyphenated backticked token in PLAN:32-38 and :50 is `waiting-on-person`; `closed_now`, `left_open` and `no_verdict` use underscores |
| INV-011 | sufficiency_challenge | M3 is a wording risk, not a check that cannot be met | ADDRESSED | LOW | The full command `orca terminal close --terminal <handle> --tab --json` (CONTRACT:439) is absent from the block; SPEC:353 |
| INV-012 | interaction_effects | The Cleanup question text and the accounting notice line agree | UNADDRESSED | LOW | The Cleanup sub-bullet quotes its exact question (CONTRACT:451) and is not edited; the notice line sits in the accounting sub-bullet (PLAN:50) |
| INV-013 | state_variables | Task 4's `settlement_standing_order` phrases all occur in `_post_merge_block()` | ADDRESSED | LOW | The block ends at `- **Run note.**` (CONTRACT:452; TESTS:5232-5234); PLAN:79 catches a phrase copied from outside the block (same as N2) |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 6
- **UNADDRESSED**: 7
  - HIGH: 0
  - MEDIUM: 5 (INV-001, INV-005, INV-006, INV-007, INV-008)
  - LOW: 2 (INV-002, INV-012)

Invariant probe gate: no HIGH-severity UNADDRESSED item, so convergence is not blocked.

WARNING: 5 MEDIUM-severity UNADDRESSED invariant(s) detected. Items: INV-001, INV-005, INV-006, INV-007, INV-008. They do not block convergence and should be reviewed. The merge carries them: INV-001 becomes part of the change required for B1; INV-005 to INV-008 become Medium findings, marked as found by the probe and not by either card.
