# Merge Execution Log

## Metadata
- Base: Variant 3 (reviewer-3, refactorer, requested-pinned opus), file `merge/adversarial/variant-3-original.md`
- Plan: `merge/adversarial/refactor-plan.md` (12 changes, approved auto, analytical review APPROVE WITH FIXES)
- Output: `merge/merged-reviewer-card.md`
- Executor: merge-executor agent
- Changes applied: 12 of 12
- Status: success
- Timestamp: 2026-11-29T18:19:50Z (from `date -u` at merge start)

## Execution Notes
- Target wording was used verbatim. No grammar fixes were needed. Only the outer quotation marks of each target wording were dropped, and the plan's bullet layout was rendered as Markdown lists, with a blank line between each lead-in ("Repair, before execution:", "Disclose in the plan or PR:") and its list.
- F1 is split into eight consecutive paragraph or list blocks under `## Findings` so that each block carries its own `<!-- Source: ... -->` tag. All eight sit between the F1 label and the F2 label, so they belong to F1 by position.
- The two section headings (`## Findings`, `## Scope and limits`) carry `Source: Base (original)` tags. The card has 15 Source tags, plus the 3 document provenance comments.
- Observation, not acted on: the plan's approval timestamp (2026-11-29T18:40:00Z) is about 20 minutes later than this merge's clock reading (2026-11-29T18:19:50Z).

## Changes Applied

### Change 1: Merged header (base modified)
- **Status**: Applied
- **Source**: orchestrator metadata (diff-analysis.md Metadata)
- **Target**: Base H1 and header lines (replace)
- **Before**: H1 `# Reviewer 3 card`. Header lines: `persona: refactorer`, `model_class: opus`, `identity_source: requested-pinned`.
- **After**: H1 `# Merged reviewer card (Tier 2, adversarial merge)`. Four header lines: `source_cards` (the three reviewers with persona and model), `base: reviewer-3`, `identity_source: requested-pinned (served models not observed)`, `calibrated_card_confidence: 0.83, 0.88, 0.88 (calibrator_diversity degraded)`.
- **Provenance tag**: `<!-- Source: Base (original, modified) — H1 replaced with the merged-card title per Change #1 (orchestrator metadata, diff-analysis.md Metadata) -->` and `<!-- Source: Base (original, modified) — header lines replaced per Change #1 (orchestrator metadata, diff-analysis.md Metadata) -->`
- **Validation**: Structural integrity PASS (single H1 kept) | References PASS | Contradictions PASS (`identity_source` agrees with the Change 12 requested-pinned independence item)

### Change 2: F1 label without a taxonomy class (from Variant 1)
- **Status**: Applied
- **Source**: Variant 1, Findings F1 label; debate points S-001, C-002
- **Target**: Base F1 label (replace "Drift (plan omission)")
- **Before**: `F1 HIGH, Blocking (Decision), Drift (plan omission):`
- **After**: `F1 HIGH, Blocking (Decision), plan coverage gap (INF-048 PARTIAL; no deviation-taxonomy class in a pre-execution card):`, followed by the base's first F1 sentence, kept unchanged ("plan:22,44,49 require a note edit but exclude the coupled fixture and omit its test.").
- **Provenance tag**: `<!-- Source: Base (original, modified) — F1 label "Drift (plan omission)" replaced per Change #2 (Variant 1, Findings F1 label; debate points S-001, C-002); first base sentence kept -->`
- **Validation**: Structural integrity PASS | References PASS (INF-048 matches "INF-048 (this F1)" in Scope) | Contradictions PASS (the phrase "Drift (plan omission)" survives only inside the provenance comment)

### Change 3: Mechanism with load, hash, embed and test name
- **Status**: Applied
- **Source**: Variant 1, Findings F1 (panel.py:490-502, :579-582, test name); base :714 and three-entry detail kept; debate points C-004, C-005, C-006
- **Target**: Base F1 sentences 2-4 (replace)
- **Before**: test:75-89 pins the parsed hash and both resolution strings; panel.py:490-495 loads the object and :714 embeds its hash; the golden holds three `tiers_sha256` entries.
- **After**: three sentences. Task 2 appends to the note (plan:44) while plan:22 limits delivery and plan:49 omits the test. panel.py:490-502 loads, :579-582 hashes as sorted-key JSON, and :714 embeds. The named test (lines 75-89) pins the hash and resolutions against the golden, whose three values are at lines 2-4.
- **Provenance tag**: `<!-- Source: Variant 1, Findings F1 (panel.py:490-502, :579-582, test name), base :714 and three-entry detail kept — merged per Change #3 (debate points C-004, C-005, C-006) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS. Observation: the plan replaces sentences 2-4 only, so base sentence 1 stays, and it restates what Change 3's first sentence says (plan:22/44/49 require the edit, exclude the fixture and omit the test). The two overlap but do not contradict each other.

### Change 4: Why the edit stays (debate synthesis)
- **Status**: Applied
- **Source**: debate point A-005
- **Target**: F1, after Change 3 (insert)
- **Before**: Did not exist.
- **After**: source.md:51 requires the note clarification, so dropping the edit is not a valid repair.
- **Provenance tag**: `<!-- Source: debate synthesis, point A-005 — merged per Change #4 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (it agrees with the Changes NOT Being Made row A-005)

### Change 5: Affected action (from Variant 2)
- **Status**: Applied
- **Source**: Variant 2, Findings F1 "Affected action"; debate point C-015
- **Target**: Base "Affected action" (replace)
- **Before**: `Affected action: Task 2 delivery scope and related checks.`
- **After**: The affected action is delivering the source.md:51 clarification with checks green, which needs plan:22 and plan:49 amended.
- **Provenance tag**: `<!-- Source: Variant 2, Findings F1 "Affected action" (debate point C-015) — merged per Change #5 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Bounded repair
- **Status**: Applied
- **Source**: base repair; Variant 1 (parsed equality outside the note); debate points C-009, C-010, A-006; invariant probe INV-001, INV-004, INV-006
- **Target**: Base "Repair" sentence (replace)
- **Before**: `Repair: permit only regeneration of that golden as test data and add the pinned-profile test, keeping the frozen fixture and panel behavior unchanged.`
- **After**: The lead-in "Repair, before execution:" and six bullets: (1) amend plan:22 and plan:49 to permit regenerating only the packaged golden, with all three `tiers_sha256` set to the `sha256_json` value of the final parsed tier file and the layout kept; (2) add the pytest check, regenerating and re-running after any later note edit; (3) reconcile the documentation-only wording at plan:20, :22 and :49, noting that source.md:11 and :51 are unaffected; (4) keep parsed equality outside the note (plan:48); (5) leave the frozen fixture and `panel-golden-default-live7.json` unchanged; (6) cite commit 496664ed2 as precedent. The phrase "panel behavior unchanged" is removed, as the Changes NOT Being Made row C-010 / A-007 directs.
- **Provenance tag**: `<!-- Source: Base (original, modified) — repair bounded per Change #6: base "permit only regeneration of that golden ... frozen fixture" kept; Variant 1 parsed equality outside the note; debate points C-009, C-010, A-006; invariant probe INV-001, INV-004, INV-006 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS. The two tensions this change touches are recorded under the re-scan below.

### Change 7: Forward classification (debate synthesis)
- **Status**: Applied
- **Source**: debate point C-002
- **Target**: F1, after Change 6 (insert)
- **Before**: Did not exist.
- **After**: Executed unrepaired, the plan is a Regression (taxonomy:79). Once amended, the regeneration is an Authorized expansion (:28, :32). taxonomy:96 does not apply because the golden is test data.
- **Provenance tag**: `<!-- Source: debate synthesis, point C-002 — merged per Change #7 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS. The F1 label says "no deviation-taxonomy class in a pre-execution card", and this block names classes only for the future, conditioned on execution, so the two do not conflict.

### Change 8: Disclosures (debate synthesis)
- **Status**: Applied
- **Source**: debate points A-007, A-008
- **Target**: F1, after Change 7 (insert)
- **Before**: Did not exist.
- **After**: The lead-in "Disclose in the plan or PR:" and three bullets: `tiers_sha256` and `policy_sha256` change by design, so a resumed run starts a new invocation; #926 edits the same file next and must regenerate the golden again; this test is a targeted #922 check, not #926's shared check.
- **Provenance tag**: `<!-- Source: debate synthesis, points A-007 and A-008 — merged per Change #8 -->`
- **Validation**: Structural integrity PASS (the bullet "#926 edits ..." has no space after `#`, so it does not render as a heading) | References PASS | Contradictions PASS

### Change 9: Grade rationale and verdict (debate synthesis; base verdict kept)
- **Status**: Applied
- **Source**: debate point A-009; base "FAIL on the blocker"
- **Target**: End of F1 (replace the final sentence)
- **Before**: `FAIL on the blocker.`
- **After**: The grade is Blocking (Decision) under reflect-reviewer.md:119. Blocking (Missing) would take the same repair route (remediation.md:11). `FAIL on the blocker.`
- **Provenance tag**: `<!-- Source: debate synthesis, point A-009 — merged per Change #9; base verdict "FAIL on the blocker" kept -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS ("Blocking (Missing)" is a hypothetical comparison, not a second grade)

### Change 10: Label the base Note
- **Status**: Applied
- **Source**: base Note; debate points S-002, C-014; structure criterion T5
- **Target**: Base "Note:" paragraph (replace)
- **Before**: `Note: plan:22's phrase 'byte-for-byte unchanged in parsed form' mixes byte and parsed equality; wording only, no outcome change.`
- **After**: `F2 LOW, Note:` the same phrase, plus the reasoning that `sha256_json` hashes the parsed object (panel.py:579-582), so byte formatting cannot change the hash and parsed equality (plan:48) is the right check. Wording only; no outcome change.
- **Provenance tag**: `<!-- Source: Base (original, modified) — Note labeled F2 LOW and its hash reasoning added per Change #10 (debate points S-002, C-014; structure criterion T5) -->`
- **Validation**: Structural integrity PASS (F2 follows F1) | References PASS (F2 matches "The byte/parsed Note (F2)" in Scope) | Contradictions PASS

### Change 11: Scope and coverage
- **Status**: Applied
- **Source**: base scope statement; Variant 2 whole-matrix and lexical statements; debate points C-012, A-004; V3's M-001/M-002 correction
- **Target**: Base `## Scope and limits`, first two sentences (replace)
- **Before**: `Refactorer audited the three coverage-slice units: two planned correctly, one fixture/check omission. Other review tests do not pin this note.`
- **After**: A three-item list. The slice audit: two units correct, one omission. The whole matrix from coverage-card.md:115: 39/10/0, with three PARTIAL rows, four covered rows carrying M-001/M-002, and lexical misses that are vocabulary mismatches. Four items show that no other test pins the note or hash.
- **Provenance tag**: `<!-- Source: Base (original, modified) — first two scope sentences replaced per Change #11 (Variant 2 whole-matrix and lexical statements; debate points C-012, A-004; V3's M-001/M-002 correction) -->`
- **Validation**: Structural integrity PASS (nested list, two levels) | References PASS ("INF-048 (this F1)" and "the fixture/check omission above" point to F1) | Contradictions PASS

### Change 12: Evidence status, independence and residual limits
- **Status**: Applied
- **Source**: debate points A-003, A-010; base inferred-not-observed sentence; invariant probe INV-009, INV-011
- **Target**: Base `## Scope and limits`, remaining sentences (replace, keeping the inferred-not-observed sentence)
- **Before**: `Live issue comments and Task 1 runtime-source facts were outside the slice. No commands or tests ran; failure is inferred from code, not observed.`
- **After**: A four-item list. Baseline: checks pass, the coverage-card.md:203 recomputation, and the kept inferred-not-observed sentence. Independence: briefs pre-seeded F1; for F1 the cards add only the load range and the frozen-fixture rule; F2 is independent; identities are requested-pinned. Residual limits, which are not findings: host override or non-editable install, and the secret scan. The final item keeps the base's outside-the-slice sentence and attributes the test evidence to earlier steps.
- **Provenance tag**: `<!-- Source: Base (original, modified) — remaining scope sentences replaced per Change #12, base inferred-not-observed and outside-the-slice sentences kept (debate points A-003, A-010; invariant probe INV-009, INV-011) -->`
- **Validation**: Structural integrity PASS | References PASS (F1, F2) | Contradictions PASS (independence statement checked; see the re-scan)

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1 (`# Merged reviewer card (Tier 2, adversarial merge)`, line 6) and two H2 headings (`## Findings` line 15, `## Scope and limits` line 56). No H3 and no skipped levels. This is the same skeleton as the base.
- Section ordering: PASS. H1, then the header lines, then Findings (F1 label at line 18, F2 label at line 53), then Scope and limits.
- Document flow: PASS. Every block under `## Findings` belongs to F1 or F2, so there are no orphans. Each F1 continuation block opens with a lead-in that ties it to F1 ("Affected action:", "Repair, before execution:", "Classification:", "Disclose in the plan or PR:", "Grade:"). Every block has one Source tag (15 in all). No comment contains a stray `--`.
- Verdict shape: PASS. There is exactly one finding labeled Blocking: F1 HIGH, Blocking (Decision). There is exactly one Note, F2 LOW. "FAIL on the blocker." appears once in the card text (line 50). "Blocking (Missing)" on the same line is a hypothetical grade comparison, not a finding.

### Internal References
- Total references: 4 (Scope "INF-048 (this F1)", "the fixture/check omission above", "For F1, beyond the briefs ...", "The byte/parsed Note (F2)")
- Resolved: 4
- Broken: 0
- Note: "Note N-001" (INF-024) and M-001, M-002 and B-001 are coverage-card or Tier 1 IDs, not card-internal IDs. They were not resolved here. "Note N-001" is not the F2 Note.

### Contradiction Re-Scan
- New contradictions introduced: 0
- Checks performed:
  1. **The "only" repair bound against everything else the card permits.** No contradiction. "Regenerate and re-run after any later note edit" applies to the same golden. The #926 regeneration is future work under another issue, and the card does not authorize it. The plan:20/22/49 wording reconciliation changes plan text, not delivery files, so the file bound does not cover it.
  2. **Independence statement against the F2 Note.** No contradiction. F2 now cites panel.py:579-582 (merged into F1 from Variant 1). "Independent" refers to where the finding came from, not to its citations. coverage-card.md:203 already names `sha256_json`, panel.py and :714, and the test name appears in the briefs (reviewer-1/2/3.md:94) and coverage-card.md:204. So the claim that for F1 "the cards add only the load range and the frozen-fixture rule" still holds. The F1 content added from the debate (Changes 4, 7, 8, 9) is outside that claim, because the claim covers only "the cards".
  3. **F1 label ("no deviation-taxonomy class") against the Classification block.** No contradiction. Classification names classes only for the future, conditioned on execution.
  4. **F2's plan:22 quote against the repair's plan:22 quote.** No contradiction. Both are fragments of one sentence, checked at the task plan's line 22: "All JSON keys/values outside that note remain byte-for-byte unchanged in parsed form."
- Tensions recorded for the orchestrator. They are not contradictions, and I did not resolve them because that is a plan decision:
  - T-1: The residual limit "the local secret scan may flag the new hash (.secrets.baseline:29-31)" may require an update to `.secrets.baseline`. That file is outside the repair's "regenerating only" bound. The plan chose to list INV-011 as a limit only (Changes NOT Being Made row INV-009, INV-011).
  - T-2: Repair bullet 1, Change 5, Change 7 and Change 9 name only plan:22 and plan:49 as the lines to amend. Repair bullet 3 also reconciles wording at plan:20. That is a wording-only reconciliation and does not change scope.

## Summary
- Total changes planned: 12
- Successfully applied: 12
- Failed: 0
- Skipped: 0
- Merged card word count: 792 words excluding the provenance comment lines; 1118 words including them. Refactor plan line 9 lets the merged card exceed the 350-word reviewer-card limit.
- Post-merge validation: PASS (0 new contradictions; 2 tensions recorded above, T-1 and T-2)

## Orchestrator disposition of tensions (2026-11-29T18:23Z)
- T-1: kept as a residual limit, with no plan change. It is the LOW invariant INV-009. The refactor plan deliberately listed it as a limit rather than a finding, and the #915 precedent commit 496664ed2 committed the same three-line hash change. A possible `.secrets.baseline` update would be a separate decision for the plan's repair round, not part of this merge.
- T-2: accepted as written. Rewording plan:20 changes plan text only, not delivered files. It comes from the MEDIUM invariant INV-004, so it does not widen the "regenerate only" bound.
- The repeated first F1 sentence and the timestamp skew were noted. The refactor-plan approval timestamp was corrected to its real file time, 18:17:42Z.
