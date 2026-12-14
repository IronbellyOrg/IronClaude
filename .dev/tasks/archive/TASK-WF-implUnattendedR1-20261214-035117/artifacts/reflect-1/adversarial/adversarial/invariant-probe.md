# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis (opus-class fault-finder, independent of both advocates)

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | C-004's E-NO-AC scenario produces a new false freeze | ADDRESSED | LOW | E-NO-AC is already a frozen `failed` (WORKER-CONTRACT.md:343, 354); the grade still stands on the killed-run path (header-only ledger, no contract). managed-workspace.md:38-44, plan:110 |
| INV-002 | state_variables | Preflight contracts fit the freeze rule and the "contract is a claim, ledger is proof" rule | UNADDRESSED | MEDIUM | WORKER-CONTRACT.md:343 freezes any failed or blocked contract; Task 9 exempts only E-PLAN-NOT-REVIEWED (plan:165); a successful preflight has no ledger (plan:106) yet the coordinator must check the ledger's last line (source.md:154). Spec-origin gap, not raised by either card |
| INV-003 | state_variables | The helper can tell an eligible Ruling from an ineligible one | UNADDRESSED | MEDIUM | Tasks 4 and 5 need the eligibility test (plan:89, 97, 106); plan never points to refs/retry.md:504 clauses (a) and (b); no fixture has an ineligible Ruling |
| INV-004 | guard_conditions | C-003's argument that fixing it breaks Task 8's "exactly these changes" check | UNADDRESSED | MEDIUM | Task 8 already edits Wave 0 step 1 in place (plan:149; SKILL.md:60); refusal text fits that edit without a new line; Blocking still stands on substance because SKILL.md:61 walks unknown `--` tokens as options, so an attended `--plan-only plan.md` builds. Fix needs a Task 11 pin comparing the two copies of the text and a qualifier on plan:15 |
| INV-005 | guard_conditions | R2-F3 carries the safety harm UI-30(b) describes | UNADDRESSED | MEDIUM | plan:39 already refuses outside `.dev/`, inside `.dev/implement/` and `.dev/tasks/`; revert leaves non-`files=` paths alone (refs/retry.md:211); archive moves only descendants. Grade rests on the rule's wording (required behaviour changes), not on a safety harm |
| INV-006 | guard_conditions | The two grades follow one rule: R1-2 Medium (harm test) and R2-F3 Blocking (wording test) | UNADDRESSED | HIGH | Correcting plan:106 changes required behaviour named in UI-37 (preflight returns what a real run would); ledger.md:164 row B continues the ladder; after a hand-back lifts the freeze (WORKER-CONTRACT.md:349) a preflight would wrongly say operator-review-not-run. Applying one standard either moves R1-2 to Blocking or R2-F3 to Medium |
| INV-007 | count_divergence | Counts and anchors (221-line SKILL.md under a 230 cap, 23 entries becoming 24, test line anchors) are right | ADDRESSED | LOW | wc -l 221; cap 215+15=230 (test_implement_commit_option.py:18-19); 13 P1 + 10 P2 = 23 (test_worker_contract.py:2501, 2508); anchors 1015, 2302, 2480, 2500, 2517, 2551 match |
| INV-008 | count_divergence | The new STOP row fits the table | UNADDRESSED | LOW | plan:149 lists four values after the code, table has three columns (SKILL.md:33); row regex at test_implement_commit_option.py:108 tolerates it |
| INV-009 | collection_boundaries | `--stop none` always maps to a status | UNADDRESSED | MEDIUM | Task 4 maps it only for a last halt/blocked line or all-complete (plan:89); header-only ledger with tasks left, start-only ledger, and an eligible Ruling with no post-ruling complete (row R, ledger.md:158) have no status; plan:97 fixture vs source.md:177 and plan:89 ("never succeeded") |
| INV-010 | collection_boundaries | An empty 0-byte ledger is E-LEDGER-CORRUPT | UNADDRESSED | LOW | Protocol defines the code for a truncated last line only (SKILL.md:76, ledger.md:127); missing ledger gets a header (ledger.md:139) |
| INV-011 | sufficiency_challenge | Making `write`'s `--plan` and `--tasks-total` optional (C-002) alone gives every pre-run refusal a contract | UNADDRESSED | HIGH | Task 7 intake runs parse, stops on a refusal, only then check-dir (plan:138), so E-NO-SOURCE, E-LEGACY, E-NO-RULING from parse never learn that a usable report directory exists; parse stops at a banned token (SKILL.md:61); UI-07 `plan_path` is not marked nullable (source.md:49); Task 4's fixture covers no pre-source refusal (plan:97). The fix must also reorder the intake, make parse return `report_dir` on refusal, make `plan_path` nullable and add a pre-source refusal fixture |
| INV-012 | interaction_effects | C-004 and R1-2 can be fixed separately | UNADDRESSED | MEDIUM | Both rewrite the same Task 5 preflight logic (plan:106, 110); it must follow ledger.md:153-165 first-match order and the re-pin of both plan and source hashes (managed-workspace.md:44) |
| INV-013 | interaction_effects | R2-F8 (key sets disagree across Tasks 3, 4, 5) is only a Note | UNADDRESSED | MEDIUM | Task 4 "no key outside the UI-07 set" (plan:96) vs Task 5 `implement.plan_only`, `implement.preflight` (plan:106, UI-37) |
| INV-014 | state_variables | R2-F4 (no checkout-root source) affects check-dir only | UNADDRESSED | MEDIUM | `write` also needs the checkout root to drop paths outside the checkout (plan:72) and has no root argument; precedent `archive_workspace.py --root` (managed-workspace.md State step) |

## Summary

- **Total findings**: 14
- **ADDRESSED**: 2
- **UNADDRESSED**: 12
  - HIGH: 2 (INV-006, INV-011)
  - MEDIUM: 8 (INV-002, INV-003, INV-004, INV-005, INV-009, INV-012, INV-013, INV-014)
  - LOW: 2 (INV-008, INV-010)

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-006, INV-011
WARNING: 8 MEDIUM-severity UNADDRESSED invariant(s) detected (do not block convergence): INV-002, INV-003, INV-004, INV-005, INV-009, INV-012, INV-013, INV-014

## Resolution (forced Round 3, after the probe)

| ID | Resolution | Outcome |
|----|-----------|---------|
| INV-006 | One grading standard (the Blocking rule: correcting changes a named decision, acceptance check or required behaviour). R1-2 and R2-F5 merged with C-004 into one Task 5 finding graded Blocking (MF-3); R2-F3 stays Blocking (MF-4); R2-F4, R2-F6, R2-F7 stay Medium. Both advocates ACCEPT | ADDRESSED (HIGH cleared) |
| INV-011 | C-002 stays Blocking with a widened consequence: nullable plan inputs (`plan_sha256: null`, `plan_path: null`, `tasks_total: 0`), intake reorder so a parse refusal still writes a contract, pre-source refusal fixtures. Variant A advocate ACCEPT; Variant B advocate QUALIFY (adopted) | ADDRESSED (HIGH cleared) |
| INV-004 | Folded into MF-2: the Task 8 "exactly these changes" check is not an obstacle; add a pin comparing the two copies of the refusal text and a qualifier on plan:15 | ADDRESSED in merge |
| INV-005 | Folded into MF-4: no safety harm; grade rests on the stated required behaviour | ADDRESSED in merge |
| INV-012, INV-013, INV-014 | Folded into MF-3, MF-8 (Note regraded to Medium) and MF-5 | ADDRESSED in merge |
| INV-002, INV-003, INV-009 | New Medium observations the cards never raised; not debated and not verified by a second reader. Listed under `probe_observations` in merged-verdict.yaml, not graded as findings | Recorded, not blocking |
| INV-008, INV-010 | Low; recorded only | Recorded |

Gate result after resolution: count(HIGH + UNADDRESSED) = 0. Convergence status: CONVERGED. `unaddressed_invariants` in the return contract is empty.
