
# Invariant probe and consensus (Round 2.5)

The consensus the fault-finder probed is `consensus-after-round2.md`; its findings, the gate trace for the sufficiency challenge and the existence check of named tests are in `invariant-probe.md` (40 findings; summary: 22 ADDRESSED, 18 UNADDRESSED: HIGH 2, MEDIUM 7, LOW 9). All of Round 3 above responds to it.

# Scoring Matrix

Winner = the approach a majority of advocates ended on after Round 3 (a point counts as agreed when at least 2 of 3 advocates end on the same approach; "A/B" means the approaches of A and B coincide). Confidence follows the protocol's ranges: 90-100 unanimous with strong evidence, 70-89 clear majority with evidence, 50-69 contested with a slight edge. "Conceded" names the advocate that gave the point up.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | A (identifier scheme FR/T/R/Q) | 80% | B adopted A's identifiers in Round 2; C scored A in Round 1 |
| S-002 | L1 | A (decisions grouped by item) | 75% | B adopted it in Round 2; C scored A in Round 1 |
| S-003 | L2 | A (numbered tests, assertion that fails) | 95% | all three adopted it (C conceded traceability) |
| S-004 | L2 | A (exact replacement wording) | 90% | all three; B's Round 2 gives exact text for every edit |
| S-005 | L1 | B (categorized list, relative paths) with A's FR and test IDs | 70% | B and C scored B; B's Round 2 position adds A's IDs |
| C-001 | L2 | A (separate `_raise_route` after `_headline`) | 90% | B conceded in Round 1 (outside caller `launch_before_after.py:132`); C conceded |
| C-002 | L3 | B (raise any first word that is not exactly `brainstorm` when this call wrote `complex`) | 90% | A adopted in Round 2 after `brief.py:173-175` refuses other words; C took the hybrid |
| C-003 | L3 | A and B (no route repair on a failed estimate job) | 85% | early return `LK:1544-1548` precedes `_headline`; C conceded; residual R-failed-job named |
| C-004 | L1 | B's tail `(the worker wrote: <value>)` with A's verb "raised" | 75% | no separator parsing needed; B's Round 2 chose it |
| C-005 | L2 | B and C (no `spec_route` output key) | 90% | A conceded: no named consumer |
| C-006 | L2 | Hybrid: A's inventory rows 1-8 plus B's docs/designs sentence plus C's estimator-status sentence; templates untouched | 90% | A's inventory verified complete by B; C conceded the missed rows |
| C-007 | L2 | B and C (fill the three header keys at build time) | 90% | A conceded: stored set is fixed by `table.py:42, 324`; owner range is the header meaning (`policy.json` O-6, design 3.2) |
| C-008 | L3 | B (one shared block finder, refuse before writing) with C's no-partial-output rule | 80% | A and B converged in Round 2; C kept explicit-null preservation; no membership validator |
| C-009 | L2 | B (exact command, kept source commit, serialized comparison) | 90% | B showed the command reproduces the shipped file byte for byte today; acceptance made base-relative by INV-026 |
| C-010 | L2 | B (figure-free paragraph), wording corrected by B2 | 90% | probe INV-017 showed the "only complex classes" sentence false |
| C-011 | L2 | B (decision record only, nothing in `refs/estimate.md`, no code change) | 85% | A dropped its `RebuildError` change; C withdrew the extra rebuild test |
| C-012 | L1 | A (pull request description under a fixed heading) | 85% | B and C conceded durability |
| C-013 | L3 | A with C (one-line invariant plus a hermetic thin-class case) | 80% | probe INV-024 confirmed the invariant holds where asserted |
| C-014 | L1 | A and B (verified `done` path in both copies; literal band command) | 85% | C conceded it left the path unnamed |
| X-001 | L2 | B and C (fill; schema_version unchanged; header test via the claim-side reader, amendment B1) | 90% | A conceded in Round 2; B1 replaces A's regex test because the fence rule differs |
| X-002 | L3 | A and B (rule f stays) | 90% | C conceded; named residual |
| X-003 | L3 | B (zero or two route lines byte-equal; no insert; no refusal) | 90% | A and C converged on it |
| X-004 | L2 | A and B (no template change) | 85% | C conceded for this change; vague phrase kept as follow-up |
| X-005 | L2 | A and B (no figures or dataset history in the installed ref) | 95% | all three |
| X-006 | L2 | A and B (keep `bc5a7a4`) | 95% | adoption rebuild kept the switch commit; all three |
| A-001 | L2 | QUALIFY (all three) | 85% | command reproduces the shipped table today; refusal means stop and report |
| A-002 | L2 | REJECT as stated, closed by A's inventory | 90% | B verified the inventory complete |
| A-003 | L3 | QUALIFY (all three) | 85% | known consumers safe; others unverified (probe INV-001 to INV-005) |
| A-004 | L2 | ACCEPT (A and C), QUALIFY (B: owner confirms) | 85% | structural complex is a stronger reason to brainstorm |

# Convergence Assessment

- Points resolved: 29 of 29 (S 5, C 14, X 6, A 4)
- Alignment: 100% (Round 1: 25 of 29 = 86%; Round 2: 29 of 29; Round 3 kept 29 of 29 and resolved the invariant findings)
- Threshold: 75%
- Taxonomy coverage: L1, L2 and L3 each debated in every round; no forced round was needed
- Invariant gate: Round 2.5 found 2 HIGH UNADDRESSED findings (INV-025, INV-040), which blocked convergence; both were verified by the orchestrator against `tests/estimate/test_estimate_table.py:119-121` and `tests/skills/test_issue_estimate_apply.py:1342-1354` and resolved in Round 3 by amendments all three advocates accepted. 7 MEDIUM findings were resolved by amendment or named residual; 9 LOW findings were accepted as named residuals or small amendments.
- Status: CONVERGED
- Unresolved points: none. Open items that need the owner (not debate): the direction of the route rule (raise only; Q1), item 5 documentation only, item 6 left refused, the header test coupling (dropped), and the optional follow-up to tie step 1 of a `--stage spec` file to the route.
- Residuals accepted in Round 3 (12, merged list in `round3-advocate-B.md`): R-failed-job, R-dup, R-rounding, R-templates, R-model-read, R-bug-no-stage, R-unmatched, R-u2028, R-no-complexity-line, R-reclaim-window, R-quoted-route, R-stale-copy.
