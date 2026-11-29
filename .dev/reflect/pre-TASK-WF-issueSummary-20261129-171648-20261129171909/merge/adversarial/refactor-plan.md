# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (variant-3-original.md; reviewer-3, refactorer, requested-pinned opus), selected by the Level-1 tiebreaker (base-selection.md)
- Incorporating strengths from: Variant 1 (reviewer-1), Variant 2 (reviewer-2), the agreed debate syntheses, and invariant-probe warnings INV-001, INV-004, INV-006
- Planned changes: 12
- Risk level: Medium overall. The changes modify the base's F1 label and repair text and replace its scope section. No finding is added, removed or regraded: one blocking finding, FAIL.
- Output: `<output>/merged-reviewer-card.md`, where `<output>` = the run directory's `merge/`
- Length: the merged card may exceed the 350-word limit that applied to individual reviewer cards (brief:129), because it carries the merged evidence. Each sentence must carry a citation or a decision.
- Rule for the executor: use the target wording below verbatim. It may only fix grammar. Do not add claims, citations or findings that are not in this plan.

## Planned Changes

### Change 1: Merged header (base modified)
- **Source**: orchestrator metadata (diff-analysis.md Metadata)
- **Target**: base H1 and header lines (replace)
- **Target wording**:
  - H1 `# Merged reviewer card (Tier 2, adversarial merge)`
  - header lines:
    - `source_cards: reviewer-1 (analyzer, sonnet), reviewer-2 (qa, haiku), reviewer-3 (refactorer, opus)`
    - `base: reviewer-3`
    - `identity_source: requested-pinned (served models not observed)`
    - `calibrated_card_confidence: 0.83, 0.88, 0.88 (calibrator_diversity degraded)`
- **Rationale**: identifies the provenance and states identity and independence limits up front (A-010; diff-analysis.md:11; debate-transcript.md:10)
- **Risk**: Low, additive

### Change 2: F1 label without a taxonomy class (from Variant 1)
- **Source**: Variant 1, Findings F1 label; debate points S-001 and C-002 (95%)
- **Target**: base F1 label. Replace "Drift (plan omission)".
- **Target wording**: `F1 HIGH, Blocking (Decision), plan coverage gap (INF-048 PARTIAL; no deviation-taxonomy class in a pre-execution card):`
- **Rationale**: Drift needs work that has already happened (deviation-taxonomy.md:58), and the taxonomy serves post-execution review (:3). V2 and V3 conceded this.
- **Risk**: Medium; modifies existing text

### Change 3: Mechanism with load, hash, embed and test name (from Variant 1, kept with base)
- **Source**: Variant 1 F1 (panel.py:490-502, 579-582; test name); base keeps :714 and the three entries. Debate points C-004, C-005, C-006 (95%, 90%, 95%).
- **Target**: base F1 sentences 2-4 (replace)
- **Target wording**: "Task 2 appends to `environments.gateway.note` in src/superclaude/cli/review/data/review-tiers.default.json (plan:44), while plan:22 limits delivery to three files and plan:49 omits the coupled test. `src/superclaude/cli/review/panel.py:490-502` loads the whole tier object, `:579-582` hashes it as sorted-key JSON, and `:714` embeds that hash in every resolution. `tests/review/test_review_panel_reflect_profile.py::test_packaged_tiers_hash_and_resolutions_are_pinned` (lines 75-89) pins that hash and both resolution strings against `tests/review/fixtures/panel-golden-packaged-tiers.json`, which holds three `tiers_sha256` values (one top-level, two inside the serialized resolutions, lines 2-4)."
- **Risk**: Medium; modifies existing text

### Change 4: Why the edit stays (debate synthesis)
- **Source**: debate point A-005 (95%)
- **Target**: F1, after Change 3 (insert)
- **Target wording**: "source.md:51 requires the review JSON note clarification, so dropping the edit is not a valid repair."
- **Risk**: Low, additive

### Change 5: Affected action (from Variant 2)
- **Source**: Variant 2 F1 "Affected action"; debate point C-015
- **Target**: base "Affected action" (replace)
- **Target wording**: "Affected action: delivering the source.md:51 clarification while keeping existing checks green, which needs the delivery-file limit (plan:22) and Task 2's checks (plan:49) amended."
- **Risk**: Low

### Change 6: Bounded repair (base modified, plus V1, debate and probe)
- **Source**:
  - base repair ("permit only regeneration of that golden ... frozen fixture")
  - Variant 1 (parsed equality outside the note)
  - debate points C-009, C-010, A-006 (95%)
  - invariant probe INV-001, INV-004, INV-006
- **Target**: base "Repair" sentence (replace)
- **Target wording**: "Repair, before execution:
  - Amend plan:22 and plan:49 to permit regenerating only `tests/review/fixtures/panel-golden-packaged-tiers.json` as test data. Set its three `tiers_sha256` occurrences (lines 2-4) to the one value that `sha256_json` (panel.py:579-582) returns for the final parsed tier file (coverage-card.md:205), and keep the file's existing layout.
  - Add `uv run pytest tests/review/test_review_panel_reflect_profile.py` to Task 2's checks. Regenerate and re-run after any later note edit.
  - Reconcile the documentation-only wording at plan:20, plan:22 ('All JSON keys/values outside that note remain byte-for-byte unchanged') and plan:49 ('Confirm documentation-only scope') so that it covers this one test-data regeneration. Also note that the documentation-only wording of source.md:11 and :51 is unaffected, because the golden is test data.
  - Keep parsed JSON equality outside `environments.gateway.note` (plan:48).
  - Leave `tests/review/fixtures/review-tiers.frozen-1.0.0.json` and `panel-golden-default-live7.json` unchanged (test:90-91; tests/review/test_review_panel_exclusion.py:24, :54).
  - Precedent: commit 496664ed2 for #915 changed the JSON and this golden together (coverage-card.md:203)."
- **Risk**: Medium; modifies existing text and adds bounded scope

### Change 7: Forward classification (debate synthesis)
- **Source**: debate point C-002 (95%)
- **Target**: F1, after Change 6 (insert)
- **Target wording**: "Classification: executed unrepaired, the plan would produce a Regression (deviation-taxonomy.md:79). Once plan:22 and plan:49 are amended, the regeneration is an Authorized expansion (deviation-taxonomy.md:28, :32). deviation-taxonomy.md:96 does not apply: the golden is test data, not the runtime data that source.md:26 protects, and its hash change follows from the edit source.md:51 requires."
- **Risk**: Low, additive

### Change 8: Disclosures (debate synthesis)
- **Source**: debate points A-007 (95%) and A-008 (90%)
- **Target**: F1, after Change 7 (insert)
- **Target wording**: "Disclose in the plan or PR:
  - `tiers_sha256`, and through it `policy_sha256` (src/superclaude/cli/review/manifest.py:97-106), change by design, so a resumed review run starts a new invocation (manifest.py:432-448).
  - #926 edits the same file next (.dev/iterations/iteration-3/stories/922.md:15, :34) and must regenerate this golden again.
  - This test is a targeted check for #922, not #926's shared model-tier check."
- **Risk**: Low, additive

### Change 9: Grade rationale and verdict (debate synthesis; base verdict kept)
- **Source**: debate point A-009 (90%); base "FAIL on the blocker"
- **Target**: end of F1 (replace the final sentence)
- **Target wording**: "Grade: Blocking (Decision) under reflect-reviewer.md:119, because correcting the plan changes the plan:22 constraint and the plan:49 checks. Blocking (Missing) would take the same repair route (sc-workflow refs/remediation.md:11). FAIL on the blocker."
- **Risk**: Low

### Change 10: Label the base Note (base modified)
- **Source**: base Note; debate points S-002 and C-014 (V3 wins); structure criterion T5 (base-selection.md)
- **Target**: base "Note:" paragraph (replace)
- **Target wording**: "F2 LOW, Note: plan:22's phrase 'byte-for-byte unchanged in parsed form' mixes byte and parsed equality. `sha256_json` hashes the parsed object (panel.py:579-582), so byte formatting cannot change the hash, and parsed equality (plan:48) is the right check. Wording only; no outcome change."
- **Risk**: Low

### Change 11: Scope and coverage (base modified, plus Variant 2 and the debate)
- **Source**: base scope statement; Variant 2 whole-matrix and lexical statements; debate points C-012 (85%) and A-004; V3's M-001/M-002 correction
- **Target**: base "## Scope and limits", first two sentences (replace)
- **Target wording**:
  - "The three coverage-slice units were audited: two are planned correctly, and one has the fixture/check omission above.
  - Whole matrix, from the coverage card's own judgment (coverage-card.md:115) and not re-audited here: 39 covered, 10 accounted otherwise, 0 truly unmapped.
    - Three rows are PARTIAL: INF-024 (Note N-001), INF-048 (this F1) and INF-049 (mostly out of plan).
    - Four covered rows carry Medium findings M-001 and M-002 (coverage-card.md:133, :158, :160, :166).
    - The lexical matcher's misses are vocabulary mismatches, not missing requirements.
  - No other test pins the note or the packaged hash:
    - tests/review/test_review_panel.py:308 checks only the hash length.
    - tests/skills/test_model_alias_policy.py:54-56 reads only `aliases`.
    - The exclusion test uses the frozen copy.
    - The note text appears nowhere else in tests, src or docs (diff-analysis.md:105)."
- **Risk**: Medium; replaces base sentences

### Change 12: Evidence status, independence and residual limits (debate synthesis, base sentence kept)
- **Source**: debate points A-003 (90%) and A-010 (75%); base "failure is inferred" sentence; invariant probe INV-009 and INV-011 (LOW)
- **Target**: base "## Scope and limits", the remaining sentences (replace, keeping the base's inferred-not-observed sentence)
- **Target wording**:
  - "At baseline the selected checks pass (../artifacts/baseline-dependent-tests.log:7-12; the log names no individual test). coverage-card.md:203 records a read-only recomputation: the HEAD hash equals the golden, and appending one sentence to the note changes it (97740ba4eb18... to 43271a6fb16c...). No test ran after an edit, so the failure is inferred from code, not observed.
  - Independence:
    - All three reviewer briefs pre-seeded this defect (Tier 1 finding B-001 and coverage-slice row 1).
    - For F1, beyond the briefs and the coverage card, the cards add only the load range and the frozen-fixture rule. The byte/parsed Note (F2) is independent.
    - Reviewer identities are requested-pinned, so backend and vendor independence are unverified.
  - Residual limits (not findings):
    - a host tier override or a non-editable install could hash a different file (panel.py:397-424)
    - the local secret scan may flag the new hash (.secrets.baseline:29-31)
  - Live issue comments and Task 1 runtime-source facts were outside the slice. No reviewer ran commands or tests; the baseline log and the coverage-card.md:203 recomputation come from earlier steps of this reflect run."
- **Risk**: Medium; replaces base sentences

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale for Keeping Base / Rejecting |
|------------|-------------------|----------------------------------------|
| C-012 | V2's own tally "48 accounted ... one blocking gap" | Anchored to brief:10, uncited, and it hides three PARTIAL rows. Replaced by the coverage-card:115 statement (all advocates agreed). |
| C-014 / U-008 | V1's "Optional quote/model-name-check suggestions do not block" | Restates brief:23. The debate gave C-014 to V3. M-001/M-002 are covered by Change 11. |
| C-002 | V2 and V3 "Drift (plan omission)" | Wrong class, conceded by both |
| C-002 (R1) | V1's Round 1 "Necessary deviation" for the repair | Withdrawn by V1. Necessary deviation needs a constraint discovered during execution (deviation-taxonomy.md:42). |
| A-009 | V2's Round 1 "Blocking (Missing)" | Withdrawn. :124 excludes absent checks, so :119 governs. |
| A-005 | Dropping the JSON note edit as the repair | Contradicts source.md:51 |
| INV-009, INV-011 | Promote to findings | LOW and environment-dependent; listed as limits only |
| C-010 / A-007 | Base's "keeping ... panel behavior unchanged" | V3 conceded it holds for selection only (debate-transcript.md, V3 Round 1 concession 3). Replaced by the Change 8 disclosure. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Provenance unclear | Restore base H1 and header |
| 2 | Medium | Wrong classification retained | Base label |
| 3 | Medium | Mechanism or citations mis-stated | Base sentences |
| 4, 5, 7, 8, 9 | Low | Additive sentence wrong | Remove the sentence |
| 6 | Medium | Repair over- or under-scoped | Base repair sentence |
| 10 | Low | Note mislabeled | Base Note |
| 11, 12 | Medium | Scope or limits mis-stated | Base scope section |

## Review Status
- Approved by: auto (non-interactive), after analytical review
- Analytical review verdict: APPROVE WITH FIXES. 10 issues: 4 should-fix, 6 nits, all applied.
  - Change 12: independence wording now separates F1 from the independent F2 Note.
  - Change 12: the no-commands sentence now attributes the cited test evidence to earlier steps.
  - Change 7: taxonomy:96 is answered.
  - Change 6: hash computation is unambiguous, with regenerate-then-re-run.
  - F2 label instead of N1.
  - "Residual limits (not findings)"; "could" in place of "would".
  - Citations added (diff-analysis.md:105; Change 1 rationale).
  - Change 5 wording.
  - A rejected-change row for "panel behavior unchanged".
  - The reviewer re-read every cited file:line and found all accurate.
- Approval timestamp: 2026-11-29T18:17:42Z (file time after the fixes were applied; an earlier draft carried a mistyped 18:40:00Z)
