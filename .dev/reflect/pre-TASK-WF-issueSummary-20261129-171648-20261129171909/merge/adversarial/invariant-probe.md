# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was an independent, read-only general-purpose agent, not an advocate. No branch-trace.md exists for this run, so the Category 6 evidence is an inline source enumeration.

What was probed: the consensus repair claim. It reads: amend plan:22 and plan:49 to permit regenerating only `tests/review/fixtures/panel-golden-packaged-tiers.json` (three lines); add the pinned-profile test to Task 2's checks; keep parsed equality outside `environments.gateway.note`; keep the frozen tier file and the frozen golden unchanged. With that repair, a Task 2 executed as planned keeps the existing suite green.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The golden is regenerated once and stays valid. The repair does not require regenerating after the final note text, or re-running the test after any later note edit (implement QA retry, PR review-fix round). | UNADDRESSED | MEDIUM | test_review_panel_reflect_profile.py:77, :89; panel.py:714; the test is added only to Task 2's checks (plan:49) |
| INV-002 | state_variables | The policy_sha256 change does not invalidate stored runs | ADDRESSED | LOW | manifest.py:97-108, :443-448 (a changed policy hash starts a new invocation); existing panel manifests already record older hashes |
| INV-003 | guard_conditions | No validator or policy check rejects the appended note or the MODEL-TIERS.md edit | ADDRESSED | LOW | panel.py:369-373 (note must be a string); test_model_alias_policy.py:54-59 reads only `aliases`, and :39-49 and :121-122 allow gateway text under cli/review/data/ and ccsession-tag/; no test reads MODEL-TIERS.md content |
| INV-004 | guard_conditions | Amending only plan:22 and plan:49 removes the plan's self-contradiction. It does not: plan:20 "Documentation only", plan:22 "All JSON keys/values outside that note remain byte-for-byte unchanged" (read literally, this also covers the golden, a JSON file) and plan:49 "Confirm documentation-only scope" remain, as does source.md:11 and :51 "documentation-only". A QA pass or a later audit could fail the regeneration under that wording. | UNADDRESSED | MEDIUM | plan:20, :22, :49; source.md:11, :51 |
| INV-005 | count_divergence | Exactly three values change (top-level hash plus the hash inside each of two resolution strings) | ADDRESSED | LOW | fixture:2-4; resolve() reads only the anthropic-only environment (panel.py:613-616) and never writes the note (panel.py:708-719); precedent commit 496664ed2 also changed 3 lines |
| INV-006 | count_divergence | Regeneration yields a three-line diff. There is no generator script; the file's layout (1-space indent, sorted keys, trailing newline) must be reproduced, and the hash must come from `pnl.sha256_json` on the parsed object, not sha256 of the file bytes. | UNADDRESSED | LOW | No regeneration helper in tests/review or scripts; panel.py:579-582 |
| INV-007 | collection_boundaries | No other golden, fixture or environment depends on the packaged tier file or the note | ADDRESSED | LOW | test_review_panel_exclusion.py:24, :54 use the frozen tier file; test_review_panel.py:308 checks length only; the note appears only at panel.py:369-372 |
| INV-008 | interaction_effects | Mirror and sync checks accept the edits | ADDRESSED | LOW | CI runs make sync-dev before verify-sync (test.yml:125-131); no copy of the JSON under plugins/ or .claude/ |
| INV-009 | interaction_effects | Committing a new 64-hex hash passes the local secret scan (HexHighEntropyString limit 3.0; the golden is not excluded) | UNADDRESSED | LOW | .secrets.baseline:29-31; .pre-commit-config.yaml:46-54; precedent commit 496664ed2; CI does not run pre-commit |
| INV-010 | interaction_effects | #926 regenerates after #922 merges; with overlapping branches, the hash must be recomputed from the merged JSON, not taken from either side | ADDRESSED | LOW | 922.md:15 (run in sequence), :34 |
| INV-011 | sufficiency_challenge | The repair alone keeps the suite green. The checks between edit and assertion, in order: tier-file override lookup (panel.py:397-419; SUPERCLAUDE_REVIEW_TIERS, project or home .superclaude/review-tiers.json, all absent here); packaged default read from the installed package (panel.py:422-424; editable install, and CI installs with -e at test.yml:29); schema validation (panel.py:258-374); deterministic hash (579-582); resolve() changes only :714; the test's own comparisons (test:89, :91). Falsifiers: a host with a tier override, a non-editable install, and the fact that the test has not been run. | UNADDRESSED | LOW | as cited; every check passes in this environment |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 6
- **UNADDRESSED**: 5
  - HIGH: 0
  - MEDIUM: 2 (INV-001, INV-004)
  - LOW: 3 (INV-006, INV-009, INV-011)

Invariant gate: PASS (0 HIGH UNADDRESSED).

WARNING: 2 MEDIUM-severity UNADDRESSED invariants detected: INV-001, INV-004. These do not block convergence but should be reviewed. Both are carried into the refactor plan as repair-wording changes.

The orchestrator spot-checked: plan:20, :22, :49; source.md:11 ("documentation-only"); panel.py:397-424 (override lookup and packaged default); .secrets.baseline:29-31 (HexHighEntropyString limit 3.0). All confirmed.
