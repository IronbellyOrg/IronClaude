# Diagnosability Tasklist
**Issue**: Closeout script steps do not refuse a pull request that has not merged
**Verdict**: partial  **Complexity**: trivial  **failing_component**: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh  **Round**: 1 of 3  **re-run permitted**: unknown  **discriminator-required**: yes (literal trigger: 11 surviving producer rows)  **capability-verdict**: n/a
**branch**: issue-1030  **repro-venue-id**: settle.sh step run by hand on an unfinished PR

## Emitter search
emitters-found: 11 (the result printers P1-P11 in producers.md)
already-read-files: 1 (settle.sh)
usable-capture-routes: 1 (stdout of a hand run through a fake `gh` and `orca` on PATH in a scratch repo; the test file already builds such fixtures)
No production-source edit is proposed. Execution is pending: re-run permitted is unknown, so no run was made.

## Discriminator rows
core-rows=0, pack-rows=0, total-rows=0
No exact/reference pair is queued: S1.6.0b classification found no read/parse primitive at any producer; each producer prints a fixed token (a printf of a literal status word). The rows differ only in which step they sit in, and the source shows all 11 lack the merge predicate.
Pending measurement (informational, single claim "no step refuses an open PR"):
- M1 claim: `settle.sh audit <PR>` with an open-PR fixture prints `AUDIT clear|flagged` (not `escalated`). value-if-claim-true: line starts `AUDIT clear` or `AUDIT flagged`; value-if-false: `AUDIT escalated`. consistent / refuted / inconclusive mapping: true => consistent, false => refuted, empty or error => unobserved. State: pending (re-run permission unknown; run through the existing scratch fixtures, never live gh).
- M2 to M5 (same shape) for issue, evidence, entry (with --issue-open) and task (with --dispatch): pending.

## Bracket
not triggered.

## Fix candidate
none authored here; the fix is the shared merge decision named in the issue, handled by the Tier 3 plan.

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; reversible. No diagnostic code is added to settle.sh by this tasklist.

## Implementation tasks
### Task 1: Run the five measurements through the existing test fixtures (tests/skills/test_closeout_protocol.py make_world) with the target PR fixture set to open, then to closed without merge.
- Type: telemetry / artifact capture. Verification: five stdout lines recorded. Rollback: delete the added fixture cases.

## Verification
Outcome mapping above.

## Rollback
No source change is made by this tasklist.

## Patch-round counter
branch=issue-1030, venue=settle.sh step run by hand on an unfinished PR, round=1 of 3 (authoritative store .dev/troubleshoot/diagnosability-rounds.json; snapshot in this directory).
