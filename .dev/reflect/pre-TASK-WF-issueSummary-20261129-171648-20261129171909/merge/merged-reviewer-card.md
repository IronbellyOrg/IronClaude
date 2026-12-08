<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3, refactorer) -->
<!-- Merge date: 2026-11-29T18:19:50Z -->

<!-- Source: Base (original, modified) — H1 replaced with the merged-card title per Change #1 (orchestrator metadata, diff-analysis.md Metadata) -->
# Merged reviewer card (Tier 2, adversarial merge)

<!-- Source: Base (original, modified) — header lines replaced per Change #1 (orchestrator metadata, diff-analysis.md Metadata) -->
source_cards: reviewer-1 (analyzer, sonnet), reviewer-2 (qa, haiku), reviewer-3 (refactorer, opus)
base: reviewer-3
identity_source: requested-pinned (served models not observed)
calibrated_card_confidence: 0.83, 0.88, 0.88 (calibrator_diversity degraded)

<!-- Source: Base (original) — section heading -->
## Findings

<!-- Source: Base (original, modified) — F1 label "Drift (plan omission)" replaced per Change #2 (Variant 1, Findings F1 label; debate points S-001, C-002); first base sentence kept -->
F1 HIGH, Blocking (Decision), plan coverage gap (INF-048 PARTIAL; no deviation-taxonomy class in a pre-execution card): plan:22,44,49 require a note edit but exclude the coupled fixture and omit its test.

<!-- Source: Variant 1, Findings F1 (panel.py:490-502, :579-582, test name), base :714 and three-entry detail kept — merged per Change #3 (debate points C-004, C-005, C-006) -->
Task 2 appends to `environments.gateway.note` in src/superclaude/cli/review/data/review-tiers.default.json (plan:44), while plan:22 limits delivery to three files and plan:49 omits the coupled test. `src/superclaude/cli/review/panel.py:490-502` loads the whole tier object, `:579-582` hashes it as sorted-key JSON, and `:714` embeds that hash in every resolution. `tests/review/test_review_panel_reflect_profile.py::test_packaged_tiers_hash_and_resolutions_are_pinned` (lines 75-89) pins that hash and both resolution strings against `tests/review/fixtures/panel-golden-packaged-tiers.json`, which holds three `tiers_sha256` values (one top-level, two inside the serialized resolutions, lines 2-4).

<!-- Source: debate synthesis, point A-005 — merged per Change #4 -->
source.md:51 requires the review JSON note clarification, so dropping the edit is not a valid repair.

<!-- Source: Variant 2, Findings F1 "Affected action" (debate point C-015) — merged per Change #5 -->
Affected action: delivering the source.md:51 clarification while keeping existing checks green, which needs the delivery-file limit (plan:22) and Task 2's checks (plan:49) amended.

<!-- Source: Base (original, modified) — repair bounded per Change #6: base "permit only regeneration of that golden ... frozen fixture" kept; Variant 1 parsed equality outside the note; debate points C-009, C-010, A-006; invariant probe INV-001, INV-004, INV-006 -->
Repair, before execution:

- Amend plan:22 and plan:49 to permit regenerating only `tests/review/fixtures/panel-golden-packaged-tiers.json` as test data. Set its three `tiers_sha256` occurrences (lines 2-4) to the one value that `sha256_json` (panel.py:579-582) returns for the final parsed tier file (coverage-card.md:205), and keep the file's existing layout.
- Add `uv run pytest tests/review/test_review_panel_reflect_profile.py` to Task 2's checks. Regenerate and re-run after any later note edit.
- Reconcile the documentation-only wording at plan:20, plan:22 ('All JSON keys/values outside that note remain byte-for-byte unchanged') and plan:49 ('Confirm documentation-only scope') so that it covers this one test-data regeneration. Also note that the documentation-only wording of source.md:11 and :51 is unaffected, because the golden is test data.
- Keep parsed JSON equality outside `environments.gateway.note` (plan:48).
- Leave `tests/review/fixtures/review-tiers.frozen-1.0.0.json` and `panel-golden-default-live7.json` unchanged (test:90-91; tests/review/test_review_panel_exclusion.py:24, :54).
- Precedent: commit 496664ed2 for #915 changed the JSON and this golden together (coverage-card.md:203).

<!-- Source: debate synthesis, point C-002 — merged per Change #7 -->
Classification: executed unrepaired, the plan would produce a Regression (deviation-taxonomy.md:79). Once plan:22 and plan:49 are amended, the regeneration is an Authorized expansion (deviation-taxonomy.md:28, :32). deviation-taxonomy.md:96 does not apply: the golden is test data, not the runtime data that source.md:26 protects, and its hash change follows from the edit source.md:51 requires.

<!-- Source: debate synthesis, points A-007 and A-008 — merged per Change #8 -->
Disclose in the plan or PR:

- `tiers_sha256`, and through it `policy_sha256` (src/superclaude/cli/review/manifest.py:97-106), change by design, so a resumed review run starts a new invocation (manifest.py:432-448).
- #926 edits the same file next (.dev/iterations/iteration-3/stories/922.md:15, :34) and must regenerate this golden again.
- This test is a targeted check for #922, not #926's shared model-tier check.

<!-- Source: debate synthesis, point A-009 — merged per Change #9; base verdict "FAIL on the blocker" kept -->
Grade: Blocking (Decision) under reflect-reviewer.md:119, because correcting the plan changes the plan:22 constraint and the plan:49 checks. Blocking (Missing) would take the same repair route (sc-workflow refs/remediation.md:11). FAIL on the blocker.

<!-- Source: Base (original, modified) — Note labeled F2 LOW and its hash reasoning added per Change #10 (debate points S-002, C-014; structure criterion T5) -->
F2 LOW, Note: plan:22's phrase 'byte-for-byte unchanged in parsed form' mixes byte and parsed equality. `sha256_json` hashes the parsed object (panel.py:579-582), so byte formatting cannot change the hash, and parsed equality (plan:48) is the right check. Wording only; no outcome change.

<!-- Source: Base (original) — section heading -->
## Scope and limits

<!-- Source: Base (original, modified) — first two scope sentences replaced per Change #11 (Variant 2 whole-matrix and lexical statements; debate points C-012, A-004; V3's M-001/M-002 correction) -->
- The three coverage-slice units were audited: two are planned correctly, and one has the fixture/check omission above.
- Whole matrix, from the coverage card's own judgment (coverage-card.md:115) and not re-audited here: 39 covered, 10 accounted otherwise, 0 truly unmapped.
  - Three rows are PARTIAL: INF-024 (Note N-001), INF-048 (this F1) and INF-049 (mostly out of plan).
  - Four covered rows carry Medium findings M-001 and M-002 (coverage-card.md:133, :158, :160, :166).
  - The lexical matcher's misses are vocabulary mismatches, not missing requirements.
- No other test pins the note or the packaged hash:
  - tests/review/test_review_panel.py:308 checks only the hash length.
  - tests/skills/test_model_alias_policy.py:54-56 reads only `aliases`.
  - The exclusion test uses the frozen copy.
  - The note text appears nowhere else in tests, src or docs (diff-analysis.md:105).

<!-- Source: Base (original, modified) — remaining scope sentences replaced per Change #12, base inferred-not-observed and outside-the-slice sentences kept (debate points A-003, A-010; invariant probe INV-009, INV-011) -->
- At baseline the selected checks pass (../artifacts/baseline-dependent-tests.log:7-12; the log names no individual test). coverage-card.md:203 records a read-only recomputation: the HEAD hash equals the golden, and appending one sentence to the note changes it (97740ba4eb18... to 43271a6fb16c...). No test ran after an edit, so the failure is inferred from code, not observed.
- Independence:
  - All three reviewer briefs pre-seeded this defect (Tier 1 finding B-001 and coverage-slice row 1).
  - For F1, beyond the briefs and the coverage card, the cards add only the load range and the frozen-fixture rule. The byte/parsed Note (F2) is independent.
  - Reviewer identities are requested-pinned, so backend and vendor independence are unverified.
- Residual limits (not findings):
  - a host tier override or a non-editable install could hash a different file (panel.py:397-424)
  - the local secret scan may flag the new hash (.secrets.baseline:29-31)
- Live issue comments and Task 1 runtime-source facts were outside the slice. No reviewer ran commands or tests; the baseline log and the coverage-card.md:203 recomputation come from earlier steps of this reflect run.
