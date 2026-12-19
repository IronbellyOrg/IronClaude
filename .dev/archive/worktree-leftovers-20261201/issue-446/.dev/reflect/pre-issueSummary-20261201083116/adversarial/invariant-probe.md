# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: independent local agent (not an advocate). Input: consensus after Round 2, Round 1 + Round 2 transcripts, diff-analysis.md; ground truth checked in the plan, source.md, WORKER-CONTRACT.md, test_worker_contract.py and the technical reference. No branch-trace.md exists for this run, so sufficiency findings use inline source enumeration.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | Changing "directly after" to "before" at plan:28 alone keeps the private-index sub-bullet last, so the "last bullet of this rule" pointer (WORKER-CONTRACT.md:43) stays true | UNADDRESSED | MEDIUM | Pointer at contract :43, private-index sub-bullet at :46 is last in WC-9; plan:36-39 never check bullet order; debate agreed QA checks acceptance criteria, not prose (A-002). Fix needs a plan:38 criterion that the private-index sub-bullet stays the last WC-9 sub-bullet. With it, insert-before is safe: Task 3 delimiter (WC-10 at :47), heading line :42 and plan:28's "remove the last sentence" step are unaffected |
| INV-002 | count_divergence | Adding four pins to plan:37 carries through to Task 2 | UNADDRESSED | MEDIUM | plan:47 "the five phrases from Task 1" and plan:50 "the five new phrases": if left, Task 2 passes with five pins and C-002 stays open. Change to nine, or "every phrase listed in Task 1's acceptance criteria" |
| INV-003 | sufficiency_challenge | Pinning four more phrases alone closes C-002 | UNADDRESSED | MEDIUM | Task 1 prose words them freely (plan:30, plan:32); same mismatch class as C-003 (plan:31 vs :37). The fix must quote each new clause verbatim in plan:30-32 and plan:37. Does not reverse the Blocking grade |
| INV-004 | sufficiency_challenge | Inserting before closes C-005 | ADDRESSED | LOW | plan:38 still freezes the sub-bullet Task 1 edits (contract :46); consensus pairs the fix with the N-001 carve-out. "last bullet of this rule" occurs only at contract :43 |
| INV-005 | state_variables | Task 5 can shift citations by a fixed offset | ADDRESSED | LOW | With insert-before: new lock bullet :46, private-index :47, WC-10 :48, WC-5 :62. Tech-ref :713 citations already off (`:45`, `:59`, `:42`-`:44`). plan:84, :87 require re-reading; C-006 covers it |
| INV-006 | interaction_effects | Task 4's "same four facts" stays aligned after new pins | UNADDRESSED | LOW | plan:71, :75 list four facts; contract would also state no-raise, no Orca env change, age-is-a-hint. source.md:11 asks only to align the repeated rule; defensible |
| INV-007 | collection_boundaries | Whole-file pins can only be satisfied inside WC-9 | ADDRESSED | LOW | test:897-898 whole-file search; proposed clauses absent from contract today; no uniqueness guard like test:1243 `body.count(phrase) == 1`; covered by A-001 Note |
| INV-008 | count_divergence | Existing mutation test shows each new pin matters (plan:51-52) | ADDRESSED | LOW | test:1279-1280 removes all phrases incl. heading; heading removal alone fails test:900-902, so the parametrized mutation test passes regardless of new pins; covered by C-004 Note |
| INV-009 | guard_conditions | Task 3 companion proves the old sentence is absent from WC-9 | ADDRESSED | LOW | plan:58 does not say where the old sentence is put back; Task 1's whole-file absence check (plan:37) is the backstop; covered by C-007 |
| INV-010 | state_variables | Tech-ref `index.lock` count stays one after Tasks 4-5 | ADDRESSED | LOW | tech-ref:713 is the only hit today; Task 5 changes only citation numbers |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 6
- **UNADDRESSED**: 4
  - HIGH: 0
  - MEDIUM: 3 (INV-001, INV-002, INV-003)
  - LOW: 1 (INV-006)

Invariant probe gate: no HIGH + UNADDRESSED items, so convergence is not blocked.

WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s) detected. Items: INV-001, INV-002, INV-003. These do not block convergence; the refactor plan folds them into the merged card's fix text for C-005 and C-002.
