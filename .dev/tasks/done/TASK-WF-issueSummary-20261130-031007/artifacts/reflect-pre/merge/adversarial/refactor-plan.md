# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (variant-3-original; reviewer-3, refactorer; requested class opus, backend unverified), selected in base-selection.md by tiebreaker level 1 (combined 0.762729 against Variant 1's 0.762807; debate points won 21 against 11).
- Incorporating strengths from: Variant 1 (variant-1-original; analyzer), Variant 2 (variant-2-original; qa), plus the Round 2.5 invariant probe (invariant-probe.md) and the forced L3 round.
- Planned changes: 8
- Risk level: Medium overall (Changes 3, 4 and 5 restructure the base's finding tables and counts; the rest are additive or line replacements).
- Merged output: `../merged-review-card.md` (that is, the merge/ directory beside this adversarial/ directory).
- Grading rule applied to every finding (governing consequence rule): Blocking only when correcting the plan text would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a stated reason is false (Decision); or a deliverable or step named by the source or acceptance criteria is absent in substance (Missing); or following the plan would lose or expose data or act outside its declared scope (Safety). A real substance defect that nothing named rests on is Medium. A defect of form only is a Note. A reviewer's or probe's label (MEDIUM, LOW, HIGH) is recorded but is not the grade.
- Merged verdict that results: PASS. Blocking 0; Medium 4 (M-01 to M-04); Note 8 (M-05 to M-12); findings labelled HIGH by any source: 0. The verdict follows from the register in Change 4, not from the advocates' agreement alone.

## Planned Changes

### Change 1: Merged header and provenance (orchestration)
- **Source**: debate-transcript.md Metadata; artifacts/calibration-{1,2,3}.md; tier_decision.yaml (requested classes sonnet/haiku/opus, identity_source requested-pinned).
- **Target**: Base, title and header lines V3:1-5 (insert after the existing three header lines).
- **Rationale**: The merged card must say it merges three cards, which cards, their calibrated weights, and that no backend identity or model independence is verified.
- **Integration point**: Keep the H1 text and add " (merged)". Replace "**Reviewer persona:** refactorer" with "**Reviewer persona:** merged (analyzer, qa, refactorer)". Keep the grounding-root and diff-scope lines unchanged. Add one line: "**Source cards:** reviewer-1 (analyzer, requested sonnet, calibrated C=0.79), reviewer-2 (qa, requested haiku, C=0.60), reviewer-3 (refactorer, requested opus, C=0.83); backend identities unverified; calibrator diversity degraded; merged by sc-adversarial-protocol Mode A with Variant 3 as base."
- **Risk**: Low, additive.

### Change 2: Binary verdict line (from Variant 1)
- **Source**: Variant 1, Deviations verdict line (V1:8).
- **Target**: Base, Deviations verdict line V3:9 (replace).
- **Rationale**: S-006 won by Variant 1 at 90% (R2 3/3; the Variant 3 advocate conceded, round1-advocate-3.md:55): the review verdict is binary, and "PASS (with notes)" blurs it.
- **Integration point**: Replace V3:9 with: "**Verdict: PASS.** Zero Blocking, four Medium (one source deviation, M-01; one plan ambiguity, M-02; two invariant-probe risks, M-03 and M-04), eight Notes (M-05 to M-12). Requested classes sonnet/haiku/opus; backend identities unverified."
- **Risk**: Low, a one-line replacement whose counts come from the register below.

### Change 3: Deviations table keeps only the source deviation and adds a Grade column
- **Source**: Base rows V3:13-16; debate points X-001, X-003, X-004, X-008, X-009, C-002; invariant-probe.md INV-011.
- **Target**: Base, Deviations table V3:11-16 (restructure).
- **Rationale**: The debate kept one taxonomy deviation. Row 3 (Coder proposal content, INF-036/045) is Drift, Medium, unanimous (X-003 95%, MF-03 Medium 3/3). Row 1 is adherent with a wording residue (X-001 80%, MF-01 Note 3/3). Row 2's substance survives as Medium, but all three advocates agree its Drift category does not (X-009 90%; round2-advocate-3.md:11 "Concede the X-009 label, keep the substance"). Row 4 is advice with no audited unit (X-004 80%, X-008 80%, MF-04 Not a defect 3/3). C-002 (EQUAL, 90%) found every card misusing the taxonomy, so the merged table uses only the four categories.
- **Integration point**: Table header becomes `| # | Category | Location | What diverged | Evidence | Label | Grade |`. One row, ID M-01, built from base row 3 (V3:15) with its text and citations kept, plus this sentence appended to "What diverged": "The proposal also omits consumers derived from the swapped slots: `ANTHROPIC_DEFAULT_HAIKU_MODEL` follows `T2Model02`, so swapping that slot moves Claude Code's background model to glm-5.4; retry-ladder rung 1 is `T2Model02`; a legacy `T3Model04=Qwen3.8-max` remains for older ccsession versions (invariant-probe.md INV-011)." Add to Evidence: "invariant-probe.md INV-011 (defaults.sh:61-67,104-112 as read by the fault-finder; retry.md:162)". Label: "MEDIUM (reviewer-3); MEDIUM (INV-011)". Grade: "Medium: real substance (AC3, plan:56, gives the proposal no content against source.md:47,53); not Blocking because the deliverable exists, plan:49 keeps 926.md and the pull request aligned, and nothing else this executor produces turns on the proposal's contents; the consequence lands when the owner files the Coder issue (MF-03 Medium 3/3; round1-advocate-3.md:124)". Rows 1, 2 and 4 move as stated in Change 4 and Change 8.
- **Risk**: Medium, restructures the base's main table.

### Change 4: New section "Other findings (not source deviations)" with the merged finding register
- **Source**: Base rows V3:13-14 and Notes V3:40-41; Variant 3's T1 challenge V3:34; Variant 2's T1 dispositions V2:26; invariant-probe.md INV-001, INV-004, INV-005, INV-006, INV-008, INV-010, INV-012, INV-014; forced L3 round (L3-V1-2 = L3-V2-1 = L3-V3-1); debate grades MF-01, MF-09, MF-10, MF-11, MF-13.
- **Target**: Base, new H2 section inserted directly after "## Deviations" and before "## Adherence summary" (insert).
- **Rationale**: These findings are graded but are not deviations from the source under the four-category taxonomy, so keeping them out of the Deviations table fixes the C-002 / X-009 category problem without dropping their substance. The three Medium probe items were raised by the independent fault-finder, not by any card; they are included because the gate records them as UNADDRESSED MEDIUM warnings (debate-transcript.md Convergence Assessment).
- **Integration point**: One table `| ID | Kind | Location | Finding | Evidence | Label | Grade |` with these rows, in this order, text taken from the cited sources (shorten, do not add facts):

| ID | Kind | Location | Finding (summary to expand from source) | Evidence to carry | Label | Grade and rule basis |
|----|------|----------|------------------------------------------|-------------------|-------|----------------------|
| M-02 | Plan ambiguity | Plan line 47; AC1 line 54 | Base row 2 text (V3:14): preserving old score/price rows "as historical" does not say what happens to their current "Tier 2, 2b, 3" Status cells or the page's removal/exception records; plus INV-005: marking new scores unknown needs the page's owner-exception record for unscored tier members, citing the applied 2026-11-30 decision (source.md:50). AC1 (plan:54) carries the outcome only in general words. | V3:14 citations (MODEL-TIERS.md:98-100,117-118,174-175,180-189,212-214,226,257-259; source.md:19); INV-005 (MODEL-TIERS.md:156,194-210,212-214) | MEDIUM (reviewer-3); LOW (INV-005) | Medium: substance; X-002 95% and MF-02 Medium 3/3; not Blocking because AC1 already requires current references to describe the new pair, so no acceptance check changes |
| M-03 | Plan risk (invariant probe) | Task 1 line 31; AC1 line 36 | INV-010: AC1 removes the old `Qwen3.8-max` display override (`ccsession-models.json:169`). While Coder slots still serve Qwen3.8-max, tier-mode labels then fall back to `pretty()`, which yields "Qwen3.8 Max" instead of "Qwen 3.8 Max", and `tests/unit/test_ccsession_tiers.py:3533` (synthetic old-ID env, MODEL_ORDER at :3396-3400) expects "Qwen 3.8 Max". Plan line 31 forbids rewriting synthetic cases "solely for string consistency", so the plan does not say whether to update that expectation, keep the old override, or record the transient label change. | INV-010 (local-gateway-alias-proxy.py:303-315,337,351-357; ccsession-models.json:169; test_ccsession_tiers.py:3396-3407,3507-3534) | MEDIUM (INV-010) | Medium: substance; not Blocking because the targeted pytest gate (plan:39) runs this file and AC4 requires resolving in-scope regressions, and the label of the still-deployed old model is not a named acceptance outcome; correcting the plan needs one sentence choosing a path, not a changed acceptance check |
| M-04 | Plan risk (invariant probe) | Task 1 lines 31, 38 | INV-014: no planned assertion is an independent oracle for the exact spellings. The packaged golden is regenerated from the implementation, new literals are written by the same executor, and the only pre-existing expectations (`claude-gw-glm-5.4`, `claude-gw-qwen4-max`) pass through a lowercasing alias function, so a consistent casing error (for example `Qwen4-max`) in both data files would pass every planned gate. The gateway record (`gateway-observations.json:9`) is the only oracle and no assertion reads it. | INV-014 (test_model_alias_policy.py:312-313; models.py:338; gateway-observations.json:9; plan:33,36) | MEDIUM (INV-014) | Medium: robustness; AC1 (plan:36) already names the exact strings for the reviewer, so no acceptance check changes |
| M-05 | Note | Plan line 47 | Base row 1 (V3:13): the source allows updating the retry sentence or dating it; the plan names only updating. A plain swap of "now holds glm-5.3" would be false while the deployed Tier 3 slot still holds glm-5.3 (INV-012); plan:47's separation clause and C4 (plan:21) already require truthful wording. | V3:13 citations; INV-012 (retry.md:162) | MEDIUM (reviewer-3); LOW (INV-012) | Note: X-001 80% and MF-01 Note 3/3; the plan permits the correct wording |
| M-06 | Note | Plan line 47; AC2 line 55 | Window figures: MODEL-TIERS.md:68 says 850K for each model except Grok, which disagrees with the 900K Tier 2b/3 slot windows (source.md:51; gateway-observations.json:28); the window a named model gets also depends on the code path (launch by name takes the first slot in tier order; the shim's named fallback takes the best list position) (INV-006). The plan's "explain retained context configuration" could restate the inaccurate single figure. | V3:40; INV-006; diff-analysis.md C-014, A-012 | not graded (reviewer-3); LOW (INV-006) | Note: MF-09 Note 3/3, A-012 QUALIFY 3/3; documentation accuracy, no acceptance check rests on the 850K figure |
| M-07 | Note | Task 2 AC3 line 56 | T1 F1: the combined record's required contents do not name the #915 pilot's no-smoke fact; it is already preserved in gateway-observations.json:30-31, which Task 2 copies byte-for-byte. | V3:34; t1-card.md:99-102 | MEDIUM (T1 F1) | Note: MF-10 Note 3/3, X-005 95% |
| M-08 | Note | source.md:36-37; plan line 49 | Base Note (V3:41): the source snapshot's relative links to analysis/ and accuracy-check.md point at the claim directory, not the package; the copied claim evidence needs an explicit mapping. | V3:41; diff-analysis.md C-023 | (Note, reviewer-3) | Note: MF-11 Note 3/3 |
| M-09 | Note | Plan line 49; source.md:39 | T1 F3: ownership of the combined check and the Decided block is stated two ways; the plan's assignment to Task 2 is workable and the Decided append belongs to the claim step. | V2:26; t1-card.md:109-111 | (T1 F3, note) | Note: MF-13 Note 3/3 |
| M-10 | Note | Constraint C4 line 21; AC2 line 55 | Between merge and the owner-filed Coder change, package and deployed slots disagree: named requests for glm-5.4/qwen4-max pass the package alias policy but get no tier failover and the 1M fallback window, and the planned tests see only package state. Record this transition in model-tier-check.json. | Forced round L3-V1-2, L3-V2-1, L3-V3-1 (declared duplicates); INV-001 | MEDIUM (INV-001, ADDRESSED) | Note: forced-round grade Note 3/3; C4 and plan:47 already require the separation |
| M-11 | Note | Task 1 line 29 | INV-004: the plan bounds the new bundled version only from below; a far-future value would make installs ignore later master copies. The repo convention is the change date (CHANGELOG.md:150). | INV-004 (models.py:66,153,244) | LOW (INV-004) | Note: convention, no acceptance check rests on it |
| M-12 | Note | Task 1 AC1 line 36 | INV-008: uniqueness of the new picker aliases among the 89 gateway models is UNVERIFIED, not disproven (suffixes are assigned in input order). | INV-008 (models.py:336-338,361-378; gateway-observations.json:8-9); L3-V2-3 | LOW (INV-008) | Note: L3-V2-3 Not a defect 3/3; recorded only as unverified |

- **Risk**: Medium, a new section that carries most of the register.

### Change 5: Adherence summary rewritten for the merged audit
- **Source**: Base V3:20-22; Variant 1 V1:16-18 and V1:30 (mechanical versus semantic basis, C-004); Variant 2 V2:15-18 (48th unit, C-011); base-selection.md requirement-coverage detail.
- **Target**: Base, "## Adherence summary" V3:18-22 (replace the three bullets).
- **Rationale**: C-003 (V3 80%) and S-007 (V3 90%) favour an exact, summable unit list; the merged card covers the union of what the cards audited. The base's own counts change because rows 1, 2 and 4 left the Deviations table.
- **Integration point**: Replace with four bullets:
  1. "Spec units: 48, the 47 INF rows of coverage.json plus 1 route instruction coverage.json omits (source.md:41; reviewer-2). Named per-row audit: 45 of 47 INF rows (INF-001-026 and 029-047, the union of reviewer-1's and reviewer-3's listed IDs). INF-027 and INF-028 were addressed at topic level through the T1 dispositions (F1: reviewer-2, reviewer-3; F3: reviewer-2)."
  2. "Mechanical keyword coverage is 20 of 47 (coverage.json). Of the other 27, all except INF-036 and INF-045 (M-01) are carried semantically, either by plan Constraints, which the matcher does not read, or by task text and acceptance criteria whose wording falls below the matcher's 0.6 overlap threshold (reviewer-1; coverage.json:11,14)."
  3. "Of 48 units: adherent or fully carried 45 (44 INF rows plus the route instruction, which plan:5 `depth: quick` satisfies); partially carried 1 (INF-008, see M-02); Drift 2 (INF-036 and INF-045, both M-01)."
  4. "Authorized expansion: 0 | Necessary deviation: 0 | Drift: 1 finding (M-01) | Regression: 0. Other graded findings: 3 Medium (M-02 to M-04), 8 Notes (M-05 to M-12)."
- **Risk**: Medium, changes the base's counts; every number is stated above.

### Change 6: Clean checks extended with Variant 1's verified checks
- **Source**: Variant 1, "What I checked and why it holds" V1:22-28 (C-009, C-013, C-016, C-020, C-021 won by Variant 1, 95% each) and V1:12-13; forced-round loader items (L3-V1-1 = L3-V2-2 = L3-V3-2, L3-V1-3; Not a defect 3/3).
- **Target**: Base, "## Clean checks" V3:24-30 (append after the base bullets, which stay unchanged).
- **Rationale**: Variant 1 holds the widest cited checks the base lacks; Variant 3's advocate conceded its slice never checked spelling/casing, labels, the fetch path or the exact alias-policy lines (round1-advocate-3.md:53).
- **Integration point**: Append bullets, each keeping Variant 1's citations: exact IDs and casing (V1:22); cache precedence, plus "the remote `_fetch` path and hosted copy were checked during the debate and are not a defect (MF-08 Not a defect 3/3)" (V1:23,33); alias policy (V1:25); golden generation (V1:26; complements the base's frozen-golden bullet, C-010); review seats and the #935/#941 note (V1:27); no cross-repository claim (V1:28); display labels follow the existing pattern (V1:13; MF-05 Not a defect 3/3); the reflect-profile golden path needs no assertion edits (V1:12; MF-06 Not a defect 3/3); loader guards (version must pass `_NAME` and sort strictly above `2026-11-11.1`; the swap must keep the parallel lists in step) are covered by the plan (forced L3 round, Not a defect 3/3). Do not carry Variant 1's 850K/900K plan-line attribution (V1:24) or its "about 20" count (V1:16).
- **Risk**: Low, append only.

### Change 7: Challenges to T1 completed
- **Source**: Variant 2 V2:26; debate C-012 (V3 95%), X-005, MF-03, MF-12, MF-13.
- **Target**: Base, "## Challenges to T1" V3:32-36 (append one bullet; keep the three base bullets).
- **Rationale**: The base addresses F1 and F4; Variant 2 gives dispositions for F2 and F3.
- **Integration point**: Append: "F2 is upheld as M-01 (Medium). F3 is a Note (M-09): the plan's assignment is workable and the Decided append belongs to the claim step (reviewer-2). F5 matches reviewer-1's label check (clean). F6 (weak matches) is a matcher caveat, not a plan defect."
- **Risk**: Low, append only.

### Change 8: Notes rebuilt
- **Source**: Base Notes V3:40-42; base row 4 (V3:16); Variant 1 V1:34-35; Variant 2 V2:12, V2:31.
- **Target**: Base, "## Notes" V3:38-42 (replace V3:40 and V3:41, which became M-06 and M-08; keep V3:42).
- **Rationale**: Items graded in Change 4 must not appear twice. Non-finding notes from all three cards are kept: row 4 advice (MF-04 Not a defect), the executor-judgment boundary for old-ID test cases (C-019 V1 95%), the coverage-inventory audit note (C-011 V2 95%; MF-07 Not a defect for the plan), and the disclosures (C-024 EQUAL).
- **Integration point**: Bullets: (a) "Executor advice, not a deviation: extend `_assert_tiers_match_ccsession_slots` (tests/review/test_review_panel_live7.py:94-100) and `test_load_prefers_numerically_newer_copy` (tests/unit/test_ccsession_tiers.py:315-325) rather than adding parallel helpers (reviewer-3)." (b) "Old-ID cases in tests/unit/test_ccsession_tiers.py: separating package-dependent from historical or synthetic cases is the executor's judgment, backed by the mandated pytest run (reviewer-1); see M-03 for one case where that judgment is not obvious." Do not carry the hit count. (c) "Audit artifact, not the plan: coverage.json has no row for the route instruction at source.md:41; the plan's `depth: quick` (plan:5) already satisfies it (reviewer-2)." (d) Keep V3:42's disclosure, prefixed "Reviewer-3:" so "this slice" refers to reviewer-3's 28 listed units, and add: "No implementation diff or post-change test was assessed by any card (reviewer-1, reviewer-2). The invariant probe was run by an independent fault-finder; its UNADDRESSED MEDIUM items are M-01 (INV-011 part), M-03 and M-04. All reviewer and calibrator identities are requested classes only."
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-022 | Variant 2: "Proceed on this reviewer's evidence. Record the coverage-inventory note without starting a blocking revision cycle." (V2:29) | Variant 3's residual-risk statement won 3/3 at 90%: naming the false-deployed-slot hazard (V3:42) serves the later fix pass; Variant 2's line is kept only as the audit note in Change 8(c). |
| C-003, S-007 | Variant 2: "Spec units audited: 48" and "Fully adherent audit mappings: 47" with no per-row anchors (V2:15-17) | Variant 3's summable, ID-anchored count won (C-003 80%, S-007 90%); Variant 2's 48th unit is kept (Change 5), its unanchored adherence claim is not, because MF-02 and MF-03 sit inside its "47 adherent" (conceded at round1-advocate-2.md:10-12). |
| X-007, C-019 | Variant 1: "about 20 source requirements" (V1:16) and "56 old-ID hits" (V1:34) | X-007 (V2's consistent count won 80%) and C-019 (keep the boundary, drop the number): the "about 20" count contradicts the 37 IDs Variant 1 lists, and the hit count reproduced in one qualitative pass (56, case-insensitive) but not the other (50 lines), so no count is carried. |
| C-014, X-006 | Variant 1: "Plan lines 20 and 37 retain 1,000,000 and external 850K/900K as configuration" (V1:24) | Neither figure is in the plan (diff-analysis.md C-014); Variant 3's unsettled-figures framing won 95% and becomes M-06. |
| X-001 | Variant 3 base row 1 graded Medium Drift (V3:13) | The base's own grade is not kept: X-001 went to Variant 1's reading 2 of 3 (80%) and MF-01 is Note 3/3, because the source's "update or date" is a disjunction and plan:47 plus C4 permit truthful wording. Kept as M-05 (Note). |
| X-004, X-008 | Variant 3 base row 4 as a Drift deviation (V3:16) | Not a deviation: INF-029 is outside the base's audited slice and plan:31 already targets the existing suites (X-004 80%, X-008 80%, MF-04 Not a defect 3/3; conceded at round1-advocate-3.md:51). Kept as executor advice, Change 8(a). |
| X-009, C-002 | Variant 3 base row 2 categorised Drift (V3:14) | Category not kept, substance kept: AC1 (plan:54) partly carries the requirement, so it is a Medium plan ambiguity, M-02 (X-009 90%; round2-advocate-3.md:11). |
| C-002 | Variant 1's "No substantive deviation" category (V1:12-13) and Variant 2's "Audit-mapping Drift" (V2:12) | Neither is one of the four taxonomy categories applied to a plan deviation (C-002 EQUAL 90%); the merged Deviations table uses only taxonomy categories, and non-deviation items go to Change 4 or Change 8. |
| MF-08, C-013 | Variant 1's remote `_fetch` / hosted higher-version caveat as an open risk (V1:33) | Resolved during the debate as not a defect (MF-08 3/3; forced-round loader items 3/3). Carried only as a resolved clean check (Change 6). |
| MF-12 | T1 F4 sibling-story sequencing as an open finding | Not a defect 3/3: PR #941 for issue 922 is merged at HEAD d42e1b241 and #915's text is already present, so #926 runs last as source.md:49 allows (V3:35). The base's existing F4 challenge bullet is kept unchanged. |
| A-002 | Shared condition of the A-002 QUALIFY 3/3: the merged report should give each Medium item its smallest fix and mark the Notes needing no action (refactor-plan-review.md R-01) | Not incorporated in this merge. R-01 is a Medium finding of a PASS review, and under the governing review rule a non-blocking finding is recorded and does not start a fix pass. The smallest fixes stay on disk for the reflect report: rounds/round1-advocate-3.md:123-124 (MF-02, MF-03), t1-card.md:107 (F2), invariant-probe.md INV-010 and INV-014, and R-01's proposed wording in refactor-plan-review.md. |
| A-009 | Shared condition of the A-009 QUALIFY 3/3: list as UNVERIFIED in model-tier-check.json whether the new models return the error-body texts the proxy matches (refactor-plan-review.md R-05) | Not incorporated, for the same reason (R-05 is a Note); the debate itself called it "not a plan defect". The item remains in the three Round 2 files' A-009 rows and in diff-analysis.md A-009. |
| A-012 | Advocates 2 and 3 in Round 1 rejected the 850K/900K figures outright (REJECT) | All three settled on QUALIFY in Round 2: the figures stay as configuration with the conflict recorded (M-06), not rejected. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Header misstates the sources or identities | Restore base V3:1-5 |
| 2 | Low | Verdict counts disagree with the register | Recount from the Change 4 table and Change 3 row; restore V3:9 |
| 3 | Medium | Deviations table loses a base citation or misgrades M-01 | Restore base table V3:11-16 and reapply row by row |
| 4 | Medium | A register row adds a fact not in its cited source, or drops one | Remove the section; findings stay recoverable from invariant-probe.md and the debate grades |
| 5 | Medium | Unit counts do not sum to 48 (47 INF rows plus the route instruction) or contradict the register | Restore base V3:18-22 |
| 6 | Low | Appended check carries a Variant 1 error (V1:16, V1:24) | Remove the appended bullets |
| 7 | Low | Disposition contradicts the register | Remove the appended bullet |
| 8 | Low | A Note duplicates a register row | Restore base V3:38-42 |

## Review Status
- [x] Auto-approved (default; the run is non-interactive)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-11-30T05:27:47Z
- Analytical review: refactor-plan-review.md by an independent reviewer agent. Verdict PASS (Blocking 0, Medium 3, Note 4); it disputed none of the twelve grades M-01 to M-12 and checked M-03 and M-04 hardest against the cited lines.
- Applied after review (author corrections of false or miscounted statements in this plan's own text, with no re-review): R-02 (Change 5 bullet 2 said the matcher does not read acceptance criteria; coverage.json:11 shows it does), R-03 (unit tally now sums to the declared 48), R-04 (M-01's not-Blocking reason now uses the debate's reason), R-06 (F1/F3 attribution; "Reviewer-3:" prefix on the kept V3:42 sentence).
- Recorded, not applied (non-blocking; no fix pass under the governing review rule): R-01 (A-002 smallest fixes; see Changes NOT Being Made), R-05 (A-009 UNVERIFIED item; see Changes NOT Being Made), R-07 (base hedge "F4 is mostly stale" kept word for word although MF-12 ended Not a defect 3/3). These are follow-up candidates for the parent run.
