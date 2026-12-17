# Invariant Probe Results (Round 2.5), run 2

Fault-finder: `reflect-reviewer` agent, opus alias, read-only (it could not write its own file; the orchestrator saved its reply here). Claim under test (consensus-summary.md): "Correcting the two Blocking points (DP-1 and DP-2) and the six Medium points is enough to make the plan safe to execute." The orchestrator verified INV-001 and INV-003 against the code (classify.py:118-119, 225-252, 432-443; probes.py:839-865, 1968-1970; WORKER-CONTRACT.md:327) and graded all six by the review severity rule; the probe's HIGH/MEDIUM/LOW label is information, not the grade.

| ID | Category | Assumption | Status | Probe label | Orchestrator grade | Evidence |
|----|----------|------------|--------|-------------|--------------------|----------|
| INV-001 | interaction_effects | "A guard-refused Orca body finishes a row before the contract is read" (source M5, PLAN:127). For a `blocked` contract this is false: rule 1 `blocked_contract` runs before rule 7 `finished`, and a settled Orca outcome (a guard refusal reports `worker_done --outcome failed`) makes `_blocked_contract` return waiting. So the Task 7 test "a row with a kept `blocked` copy and a guard-refused Orca body is finished by the guard rule" cannot pass with a realistic fixture. Also, WORKER-CONTRACT.md:327 says a guard-refused body comes with no contract at all (nothing ran), so no kept copy can exist for such a row. | UNADDRESSED | HIGH | Blocking (Decision): a named Task 7 test and its acceptance line cannot hold; replaces diff point DP-7 | PLAN:127, 129, 132; classify.py:118-119, 225-252, 361-365, 432-443; WORKER-CONTRACT.md:327 |
| INV-002 | interaction_effects | A kept `blocked` copy is classified by Task 7's changes alone. Rule 1 takes it first and gives "waiting (a)"; for an original `blocked` contract the same happens today. | UNADDRESSED | MEDIUM | Note: existing meaning of a blocked contract, no consumer shown that a kept copy must differ | PLAN:127, 129; classify.py:123-128, 225-252; report.py:174-187 |
| INV-003 | state_variables | The plan never says which path an accepted copy's `ContractRecord.path` holds. `_scope_guard` keeps only contracts inside the sweep's folders (probes.py:1968-1970); the original's path sits in a removed worktree and would be dropped. The plan's "parsed kept copy <path>" evidence implies the copy's path, but the instruction is silent. | UNADDRESSED | MEDIUM | Note: implied by the evidence string; the Task 8 full-run test would show it | PLAN:96, 98, 142; probes.py:839-865, 1901, 1968-1970 |
| INV-004 | collection_boundaries | The exemption is per child, but keep is per dispatch; a child can hold several dispatches (every retry is a new Task) and a settled dispatch that was never admitted gets no copy. The rule text does not say which dispatches need `--check`. | UNADDRESSED | MEDIUM | Note: those rows stay "could not determine", as today | PLAN:129, 155; WORKER-CONTRACT.md:81, 85, 291-292 |
| INV-005 | guard_conditions | Every read error maps to "kept copy refused: not readable", which hides the "inconsistent observation" signal `_source_flags` uses. | UNADDRESSED | LOW | Note | PLAN:96; probes.py:692-706; classify.py:930-934 |
| INV-006 | sufficiency_challenge | If the original changes after admit, `--check` fails and a rerun with different bytes is refused; the rule text names no way out. | UNADDRESSED | LOW | Note | PLAN:52, 65, 155 |

Not findings (checked by the fault-finder): the keep root matching the sweep root (PLAN:155), retirement of the Coordinator checkout (PLAN:155), a removed worktree path staying in scope (scope.py:45-56), a gone transcript not forcing could not determine (classify.py:999), identical duplicate Orca rows merging (classify.py:621-638). count_divergence: none.

## Summary

- **Total findings**: 6
- **ADDRESSED**: 0
- **UNADDRESSED**: 6
  - HIGH by probe label: 1 (INV-001)
  - MEDIUM by probe label: 3 (INV-002, INV-003, INV-004)
  - LOW: 2 (INV-005, INV-006)

## Gate

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant detected (INV-001). It is graded Blocking (Decision) and carried into the merged findings. Depth is `standard`, so no Round 3 exists; the item goes into the return contract as `unaddressed_invariants`.
