# Refactoring plan (merge of the two reviewer cards into one verdict)

## Overview
- Base: Variant 1 (analyzer, opus class).
- Incorporated from Variant 2: C-002, C-003, C-004, C-010.
- Incorporated from the invariant probe: INV-001, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-010.
- Approval: auto-approved (non-interactive).

## Planned Changes
1. Change 1, source V1 finding 1 plus V2 finding 1 plus INV-001, target "Blocking": keep as Blocking (Decision) M1; add INV-001 (entry count follows the final wording; a new allow-list entry hits nothing if the reworded sentence drops "Ruling" and "halt") and the T4.AC3 one-versus-two count. Risk Low.
2. Change 2, source V2 finding 2, target "Blocking": add as Blocking (Decision) M2 (relay scan fails on Task 4's ledger sentence); fold V1 note 7 into it; include INV-002 (the Halt row at qa.md:248 passes only because its wording avoids "coordinator's relay"). Risk Low.
3. Change 3, source V2 finding 3, target "Blocking": add as Blocking (Missing) M3 narrowed to the combined merge-plus-follow-up review scope (source.md:30), graded by the orchestrator adjudication (see invariant-probe.md). Risk Medium (the two advocates disagreed).
4. Change 4, source V1 findings 2, 3, 4, 5 plus INV-005, INV-007, INV-010, INV-006, INV-008 and V2 finding 4, target "Medium": keep as Medium items M4 (Task 7 omits the pin at test_confirmation_channels.py:95 broken by Task 2), M5 (Task 2 lowercase "reading" against the capital pin), M6 (Scope bullet versus S14, extended to :148, :150, :458, :463), M7 (Ruling-halt bullet names two recorders), M8 (Task 9 final-state log ordering and file list), M9 (restatements of the rule that no test pins, and the return-contract.md:30 line that no task names), M10 (Depends-on ordering and the "peer"/WC-18/WC-19 guards). Risk Low.
5. Change 5, source V1 finding 6 plus V2 finding 5 plus INV-003, target "Note": N1 T1.AC5 wording ("changed lines" not "hunks"), N2 coverage matrix is a sample, N3 T9.AC3 names four files though about 16 change.

## Changes NOT Being Made
- V2's grade of Blocking for the final-state log ordering (C-004): not adopted. Both advocates ended at Medium after round 2.
- V2's claim that per-task fresh reviews are missing: not adopted (V2's advocate conceded it; /sc:implement runs fresh subagent reviews, qa.md:315-317).
- The fault-finder's HIGH label for INV-007: kept as a probe severity, graded Medium in the merged verdict (recoverable by the plan's own instruction to replace intentionally changed pins).

## Risk Summary
All changes are classification changes in a report; no rollback needed.

## Review Status
auto-approved
