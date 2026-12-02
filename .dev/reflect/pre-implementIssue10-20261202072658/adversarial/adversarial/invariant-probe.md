# Invariant Probe (Round 2.5)

Fault-finder: independent agent (sonnet), read-only, six-category checklist, run after Round 2.
Orchestrator verification: INV-001 and INV-002 re-Read by the orchestrator (ledger.py:331-339; findings.py:442-447; findings_v2.py:122-134).

| ID | Category | Assumption | Status | Severity | Evidence | Plan task | Disposition |
|----|----------|------------|--------|----------|----------|-----------|-------------|
| INV-001 | sufficiency_challenge | Task 2 makes an anchor-less finding a normal ledger row | UNADDRESSED | MEDIUM | ledger.py:331-339 (resolved_check only when `hunks_touch(row.get("span"), ops)`); findings.py:446-447 (`hunks_touch(None, ...)` False); ledger.py:254-258 (clearing needs resolved_check) | Task 2 | merged finding M10 (Medium) |
| INV-002 | guard_conditions | "no anchor" means the key is absent | UNADDRESSED | MEDIUM (orchestrator: LOW) | findings_v2.py:124,131 treat `anchor: null` as absent; findings.py:349 reads finding["anchor"] | Task 1 | merged finding M15 (Note) |
| INV-003 | collection_boundaries | An anchor-less row "clusters only by refs" is acceptable | UNADDRESSED | MEDIUM | findings.py:371-379 (no refs and no spans means same_defect False); ledger.py:166-171, 182-205 (new row every round); ledger.py:182 first member builds the row | Task 2 | merged into M10 |
| INV-004 | count_divergence | One row per final record gives confirmed == len(brief_ids) | UNADDRESSED (consensus d1 names only the unresolved prior) | MEDIUM | stoprule.py:1156-1159, 1169, 1296-1332 (a claim linked to a prior and the prior are two rows, one defect) | Task 5, 6 | merged into M5 |
| INV-005 | count_divergence | Every blocking defect behind a stoprule FAIL has a ledger row | UNADDRESSED | MEDIUM | stoprule.py:1170-1171, 1269-1271 (audit hunks counted); final_records has no hunk record (1290-1333) | Task 5 | merged into M5 |
| INV-006 | collection_boundaries | "no final or verdict record" is a valid not-finalized test | UNADDRESSED | MEDIUM (orchestrator: LOW) | a finalized PASS with no claims and no priors has no final records but has a verdict record (stoprule.py:1296-1332, 1336-1348) | Task 5, 6 | merged finding M16 (Note) |
| INV-007 | state_variables | save then load proves the shape is valid | UNADDRESSED | LOW | ledger.py:41-67 (load checks only the schema string; save validates nothing) | Task 6 | merged into M16 (Note) |
| INV-008 | guard_conditions | Parsing the fence directly gives stoprule's digest | UNADDRESSED | LOW | stoprule.py:139-147, 170-173 | Task 5 | dropped: plan line 97 tells the executor to read load_ledger (150-167); first-match fence rule comes with it |
| INV-009 | interaction_effects | The digest stays meaningful after defer or merge_round | UNADDRESSED | LOW | ledger.py:350-360 | Task 5 | merged into M16 (Note) |

## Sufficiency challenge (category 6) answer
After Tasks 1 and 2 nothing on the merge_round path reads `anchor` or a span without a guard (reads: findings.py:349, ledger.py:194, 452, 462 are the plan's; ledger.py:228 is behind the `m["span"]` filter at :226; same_defect, cluster, _view and refs_norm use `.get` or accept None). Task 2 therefore stops the crash. It does not make the row usable over time (INV-001, INV-003).

## Unaddressed HIGH-severity invariants
None. unaddressed_invariants: [].
