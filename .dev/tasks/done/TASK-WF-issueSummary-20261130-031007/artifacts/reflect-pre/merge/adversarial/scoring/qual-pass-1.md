# Qualitative Pass 1 (order: Variant 1, Variant 2, Variant 3)

## Completeness

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| COMP-1 | V1 | NOT MET | Claim: covers all 47 INF requirements of the audit task. Evidence: V1:16 audits only "INF-001..026, 029..035, 039..042 as named in the brief" (37 IDs, the brief-1 slice). INF-027, 028, 036-038 and 043-047 (10 rows, including the Coder-proposal rows 036/045 and the evidence rows 043/046) are never assessed. Verdict: the full plan-versus-source task is not covered. |
| COMP-2 | V1 | MET | V1:23 tie case: "adds cache first then bundle and takes maximum version, so an equal-version cache wins"; V1:33 failure scenario: "whether a hosted `models.json` could carry a higher version with the old IDs"; V1:22 casing edge: "`qwen4-max` passes the `_ID` regex at `models.py:65`" (verified models.py:65). |
| COMP-3 | V1 | MET | V1:25 "Maintained IDs derive from packaged tier aliases. New-ID negative cases at test_model_alias_policy.py:312-313 must change when data changes" (verified: :312-313 hold `claude-gw-glm-5.4` and `claude-gw-qwen4-max`); V1:28 Coder prerequisite "only documented coordination is required". |
| COMP-4 | V1 | MET | V1:17 states the condition for a satisfied requirement: "Fully adherent or carried by a Constraint or acceptance criterion"; V1:30 "semantically carried rows are covered by Constraints/AC". |
| COMP-5 | V1 | MET | V1:33 "That is outside this plan's named scope."; V1:35 "No implementation diff or post-change tests were assessed." |
| COMP-1 | V2 | MET | V2:15 "Spec units audited: **48** — 47 supplied matrix rows plus the omitted route instruction"; V2:16 "Substantive plan coverage: **48**". Brief-2 assigned all 47 rows; the card accounts for every INF row plus one source requirement (source.md:41) missing from the matrix. |
| COMP-2 | V2 | NOT MET | No evidence found — searched Deviations V2:8-12, Adherence summary V2:15-18, Checked scope V2:22-26, Notes V2:29-31. V2:22 lists checked topics ("cache-version advancement", "retained windows") without naming any edge case or failure scenario. |
| COMP-3 | V2 | MET | V2:16 "including preparatory and PR-phase responsibilities outside the implementation executor"; V2:26 "keeping the story decisions in the later PR carries the detailed Coder coordination requirements. PR linking and claim-phase decisions remain orchestration responsibilities". |
| COMP-4 | V2 | MET | V2:25 "The plan's constraints and task acceptance criteria supply substantive coverage beyond the mechanical matcher" defines what counts as covered; V2:29 gives the completion disposition "Record the coverage-inventory note without starting a blocking revision cycle." |
| COMP-5 | V2 | MET | V2:31 "Runtime correctness, deployment changes and backend context limits remain outside this pre-execution review." |
| COMP-1 | V3 | NOT MET | V3:20 "Spec units audited: 28 (INF-008–014, 017–024, 031, 035–038, 040–047)", the brief-3 slice. 19 rows (INF-001-007, 015-016, 025-030, 032-034, 039), including the core replacement rows INF-001/039 and the cache row INF-005, are not assessed; V3:42 confirms "rows outside this slice" were not checked. |
| COMP-2 | V3 | MET | V3:15 "If only slots change, a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and qwen4-max loses the prior picker position" (verified local-gateway-alias-proxy.py:363-366); V3:13 "Literal new-pair wording can falsely claim deployed slots already changed"; V3:26 equal-item tie. |
| COMP-3 | V3 | MET | V3:15 "Not Blocking: PR/Coder issue author reads source.md:53 after the executor"; V3:30 "NAMED_IDS derives from review tiers, so new aliases become accepted automatically". |
| COMP-4 | V3 | NOT MET | No evidence found — searched verdict V3:9, Adherence summary V3:20-22, Clean checks V3:26-30, Notes V3:40-42. "Fully adherent: 24" (V3:21) and "PASS (with notes)" (V3:9) are given without stating what makes a unit adherent or what PASS requires. |
| COMP-5 | V3 | MET | V3:42 "No tests, Coder-default inspection or rows outside this slice were checked"; V3:40 "Unverified, not graded". |

## Correctness

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| CORR-1 | V1 | NOT MET | Claim: no factual errors. Evidence: V1:24 "Plan lines 20 and 37 retain 1,000,000 and external 850K/900K as configuration" — plan:20 and plan:37 carry only the 1,000,000 profile setting and retained windows; neither 850K nor 900K appears anywhere in the plan (read plan:1-57). V1:34 "56 old-ID hits" does not reproduce: a line count of `glm-5\.3` or `Qwen3\.8-max` in tests/unit/test_ccsession_tiers.py gives 50. Verdict: at least one citation that does not support its claim, plus an unreproducible count. |
| CORR-2 | V1 | MET | V1:23 "Advancing above `2026-11-11.1` with the loader unchanged and a predecessor-cache test addresses this" matches models.py:233-244 (max over [cache, bundled]; the first maximal item wins) and needs no change outside the source's constraints. |
| CORR-3 | V1 | NOT MET | Both table rows use Category "No substantive deviation" (V1:12-13), which is not one of the four taxonomy categories, while V1:18 tallies in the taxonomy ("Authorized expansion: 0 ... Drift: 0 ... Regression: 0"). The category vocabulary is not used consistently. |
| CORR-4 | V1 | NOT MET | V1:16 "about 20 source requirements ... (INF-001..026, 029..035, 039..042 as named in the brief)": the listed ranges contain 37 IDs (26 + 7 + 4), so V1:17 "all of them" refers to two incompatible counts. |
| CORR-5 | V1 | MET | Rows and checks carry file:line evidence: V1:12 "tests/review/test_review_panel_reflect_profile.py:57-91; source.md:24; plan:33"; V1:22 "`source.md:50` and `gateway-observations.json:9-10`" (verified :9-10 hold verified_ids and replaced_ids); V1:23 `models.py:233-244` (verified). The one non-supporting citation (V1:24) is scored under CORR-1. |
| CORR-1 | V2 | MET | Verified V2's checkable claims: coverage.json:52 is INF-035, which quotes only the exclusion sentence of source.md:41; source.md:41 contains "Retain the story's quick written workflow, then implement its printed checked plan"; plan:5 is `depth: quick`. V2:26 "Preserving the source and supporting evidence retains the prior pilot's negative observation" holds: gateway-observations.json:30-31 record the #915 pilot path and "Neither new model was sent", and plan:49 preserves that file byte-for-byte. No factual error found. |
| CORR-2 | V2 | MET | V2:12 "adding this inventory row changes no implementation decision"; V2:29 "Record the coverage-inventory note without starting a blocking revision cycle" — feasible within the read-only, no-revision constraints of brief-2. |
| CORR-3 | V2 | NOT MET | V2:12 Category "Audit-mapping Drift, non-blocking" applies the plan-deviation term Drift to coverage.json (an audit artifact), and V2:18 tallies it as "Drift: **1** audit-mapping note" next to V2:8 "zero blocking plan deviations"; the taxonomy count mixes audit-artifact and plan deviations. |
| CORR-4 | V2 | MET | Counts reconcile: V2:15 48 units = 47 rows + 1; V2:17 "Fully adherent audit mappings: **47**" plus V2:18 "Drift: **1**" = 48; V2:8 "One audit-artifact Note, zero blocking plan deviations" matches the single LOW row at V2:12. No contradiction found. |
| CORR-5 | V2 | NOT MET | V2:22-23 assert checks on about 15 topics ("Checked exact replacements, positions, labels/classes, stable environment slots, retained windows, cache-version advancement...") with no citation or reasoning, and the 48/48 substantive-coverage claim (V2:16) has no per-row mapping. Only the table row (V2:12) carries evidence. |
| CORR-1 | V3 | MET | Spot-verified V3's citations: retry.md:162 "it now holds glm-5.3" (canonical and plugin); MODEL-TIERS.md:117-118 and :174-175 "**Tier 2, 2b, 3**"; MODEL-TIERS.md:68 "850K for each model except Grok 4.7"; README.md:641 "owner decision of 2026-11-12"; README.md:688 order ends "Qwen3.8-max"; review-panel-live7.md:50 "supplied by the owner on 2026-11-11"; proxy :363-366 sort with `len(order)` default; proxy :419-426 response-text constants; test_review_panel_live7.py:100 `tier3[0] == "glm-5.3"`; test_ccsession_tiers.py:315 `test_load_prefers_numerically_newer_copy`; test_review_panel_exclusion.py:24 frozen tiers and :54 frozen golden; test_workflow_command.py:219-220 byte compare; Glob finds only retry.md under plugins/superclaude/skills; packaged golden has tiers_sha256/tiers_version and no glm/qwen; gateway-observations.json:30-31; HEAD d42e1b241 is the merge of PR #941 from issue-922. No factual error found. |
| CORR-2 | V3 | MET | Proposals stay within the constraints: V3:16 extend the existing `_assert_tiers_match_ccsession_slots` and `test_load_prefers_numerically_newer_copy` (both exist); V3:28 "no runtime change is needed"; row 3 asks only for proposal content, no Coder write (V3:15). |
| CORR-3 | V3 | MET | Every row uses a taxonomy category ("Drift", V3:13-16) and the tally uses the same four categories (V3:22); severity words map consistently ("Medium:" to MEDIUM, "Note:" to LOW) and match V3:9 "zero Blocking, three Medium, one Note". Borderline: row 4 labels a reuse suggestion Drift, but V3:22 separates it explicitly as "the row 4 Note". |
| CORR-4 | V3 | MET | V3:9 "Four deviations" = four rows; V3:22 "Drift: 4 units (INF-008, INF-012, INF-036/045), in rows 1–3, plus the row 4 Note"; 24 adherent + 4 drift units = 28 audited (V3:20-21). Considered row 2 "Strict AC1 would catch it" (V3:14): it explains why the row is Medium rather than Blocking, not a reversal of the finding. No contradiction found. |
| CORR-5 | V3 | MET | Each row carries 3-9 citations (e.g. V3:13 "source.md:21,19,27,53; src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:11-12,76; ...README.md:629,641; ...retry.md:162; docs/reference/review-panel-live7.md:50"); clean checks (V3:26-30) and T1 challenges (V3:34-35) each cite file:line or a commit. |

## Structure

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| STRU-1 | V1 | MET | Order: header (V1:3-5), Deviations with verdict and table (V1:7-13), Adherence summary (V1:15), What I checked (V1:20), Notes (V1:32): findings, then counts, then reasoning, then limits. |
| STRU-2 | V1 | MET | One H1 (V1:1) and four H2 (V1:7, 15, 20, 32); no H3 and no orphaned subsection. |
| STRU-3 | V1 | NOT MET | The Deviations table holds two rows whose Category is "No substantive deviation" (V1:12-13), so clean-check content sits in the findings section and overlaps "What I checked and why it holds"; the T1 challenge is folded into the checks list (V1:30). |
| STRU-4 | V1 | NOT MET | No evidence found — searched all five parts (V1:1-35): no table of contents, index, or internal cross-reference to a row or section; file:line citations point outside the card. |
| STRU-5 | V1 | MET | Has the reflect-card parts: verdict line V1:8; six-column table (#, Category, Location, What diverged, Evidence, Label) V1:10; adherence summary V1:15-18; checked scope V1:20-30; notes V1:32-35. |
| STRU-1 | V2 | MET | Order: Deviations (V2:7), Adherence summary (V2:14), Checked scope and reasoning (V2:20), Notes (V2:28). |
| STRU-2 | V2 | MET | One H1 (V2:1) and four H2 (V2:7, 14, 20, 28); no H3. |
| STRU-3 | V2 | MET | Finding (V2:10-12), counts (V2:15-18), scope and reasoning (V2:22-26) and recommendation plus disclosure (V2:29-31) sit in separate sections; the deviation table holds only a finding. |
| STRU-4 | V2 | NOT MET | No evidence found — searched V2:1-31: no table of contents or internal cross-reference; V2:29 "the coverage-inventory note" points at row 1 only implicitly. |
| STRU-5 | V2 | MET | Verdict line V2:8; six-column table V2:10; adherence summary V2:15-18; checked scope V2:22-26; notes V2:29-31. |
| STRU-1 | V3 | MET | Order: Deviations (V3:7), Adherence summary (V3:18), Clean checks (V3:24), Challenges to T1 (V3:32), Notes (V3:38). |
| STRU-2 | V3 | MET | One H1 (V3:1) and five H2 (V3:7, 18, 24, 32, 38); no H3. |
| STRU-3 | V3 | MET | Clean checks (V3:26-30) and challenges to the T1 card (V3:34-36) are kept in their own sections, apart from the deviation table (V3:13-16) and the notes (V3:40-42). |
| STRU-4 | V3 | MET | Internal cross-reference V3:22 "in rows 1–3, plus the row 4 Note" ties the tally to table rows; V3:34-35 refer to T1 findings by ID ("F1 should be a Note", "F4 is mostly stale"). |
| STRU-5 | V3 | MET | Verdict line V3:9; six-column table V3:11; adherence summary V3:20-22; checked scope V3:24-30; notes V3:38-42. |

## Clarity

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| CLAR-1 | V1 | NOT MET | V1:16 "about 20 source requirements" is an approximate count next to an explicit 37-ID list, and V1:17 "all of them" inherits that ambiguity. |
| CLAR-2 | V1 | MET | Concrete IDs, regex and versions: V1:22 "replaces `glm-5.3` with `glm-5.4` and `Qwen3.8-max` with lowercase `qwen4-max`"; V1:23 "Advancing above `2026-11-11.1`". |
| CLAR-3 | V1 | MET | Each section sums up in one sentence: Deviations = two LOW notes (V1:8); Adherence = unit counts (V1:16-18); checks = why the plan holds (V1:20); Notes = unchecked areas and disclosures (V1:33-35). |
| CLAR-4 | V1 | NOT MET | "T1 card" (V1:30), "AC1" (V1:13), "INF-001" (V1:16) and "golden" (V1:26) are used without definition. |
| CLAR-5 | V1 | MET | V1:34 names a decision point and its owner: telling package-dependent from historical assertions in test_ccsession_tiers.py "is a judgment call for the executor, and the plan's mandated pytest run catches any missed package-dependent case." |
| CLAR-1 | V2 | MET | No hedging: V2:12 "adding this inventory row changes no implementation decision"; V2:29 "Proceed on this reviewer's evidence."; counts are exact (V2:15-18). |
| CLAR-2 | V2 | NOT MET | The reasoning is abstract topic lists: V2:22 "Checked exact replacements, positions, labels/classes, stable environment slots, retained windows..."; V2:23 "Checked the current-documentation boundary, retry mirror, historical measurements..." with no file, line, value or ID. |
| CLAR-3 | V2 | MET | Deviations = one audit note (V2:8); Adherence = counts (V2:15-18); Checked scope = what was checked and the T1 dispositions (V2:22-26); Notes = recommendation and disclosure (V2:29-31). |
| CLAR-4 | V2 | NOT MET | "T1 omission count" (V2:26), "matrix" (V2:12) and "audit mappings" (V2:17) are not defined. |
| CLAR-5 | V2 | MET | V2:29 "Proceed on this reviewer's evidence. Record the coverage-inventory note without starting a blocking revision cycle." |
| CLAR-1 | V3 | NOT MET | V3:35 "F4 is mostly stale" leaves unsaid which part still holds; V3:16 "can be extended rather than making parallel helpers" is soft should-consider phrasing. |
| CLAR-2 | V3 | MET | V3:15 concrete mechanism: "a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and qwen4-max loses the prior picker position"; V3:14 names exact rows "MODEL-TIERS.md:98-100,117-118,174-175". |
| CLAR-3 | V3 | MET | Deviations, Adherence summary, Clean checks, Challenges to T1 and Notes (V3:7, 18, 24, 32, 38) each have one purpose stated by its heading and content. |
| CLAR-4 | V3 | NOT MET | "T1" (V3:32), "F1"/"F4" (V3:34-35), "AC1" (V3:13) and "INF-008" (V3:20) are not defined. |
| CLAR-5 | V3 | MET | Rows name the missing plan content: V3:13 "The plan drops the dating option"; V3:14 "does not spell out their current Status cells"; V3:15 "omits its specified contents: slots, short aliases and model order together"; V3:41 "copied claim evidence needs an explicit mapping". |

## Risk Coverage

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| RISK-1 | V1 | NOT MET | No evidence found — searched Deviations V1:10-13, checks V1:22-30, Notes V1:33-35. Rows carry only a LOW label; no probability is assessed for any risk. |
| RISK-2 | V1 | NOT MET | V1:33 identifies the unchecked remote path ("a hosted `models.json` could carry a higher version with the old IDs"; "The plan's loader-precedence test covers only the local cache") and gives no mitigation, only "outside this plan's named scope". |
| RISK-3 | V1 | NOT MET | A failure mode is named (V1:23 equal-version cache masking the bundle) but no recovery procedure is given for it or any other; no recovery found — searched V1:22-35. |
| RISK-4 | V1 | MET | V1:33 external dependency (the remote `_fetch`, `models.py:260+`, which reads the hosted DEFAULT_URL copy) with its failure scenario "a hosted `models.json` could carry a higher version with the old IDs" (verified models.py:59-61 and :260). |
| RISK-5 | V1 | MET | V1:34 "the plan's mandated pytest run catches any missed package-dependent case"; V1:23 "a predecessor-cache test addresses this". |
| RISK-1 | V2 | NOT MET | No evidence found — searched V2:8-31: one LOW finding (V2:12), no probability or impact assessment, fewer than three risks. |
| RISK-2 | V2 | MET | The single identified issue (matrix omission, V2:12) has a disposition: "The plan already declares quick depth, so adding this inventory row changes no implementation decision"; V2:29 "Record the coverage-inventory note". |
| RISK-3 | V2 | NOT MET | No evidence found — searched V2:8-31: no failure mode or recovery procedure. |
| RISK-4 | V2 | NOT MET | Coder and deployment are named only as carried or out of scope (V2:26 "the later PR carries the detailed Coder coordination requirements"; V2:31 "deployment changes ... remain outside this pre-execution review"); no failure scenario for either. |
| RISK-5 | V2 | NOT MET | V2:24 lists "required test/lint/sync outputs" only as checked deliverables ("These are planned checks, not observed post-change passes"), not as a detector tied to any identified risk. |
| RISK-1 | V3 | NOT MET | Three Medium risks carry impact labels (V3:13-15) but no probability assessment; "reduces the risk" (V3:13) is not a probability estimate. |
| RISK-2 | V3 | NOT MET | Rows 1-3 carry mitigations (V3:13 "Line 47's separation ... reduces the risk"; V3:14 "Strict AC1 would catch it"; V3:15 the PR author "reads source.md:53"), but the window discrepancy flagged at V3:40 ("Unverified, not graded") has no mitigation. |
| RISK-3 | V3 | NOT MET | Failure modes are named (V3:15 picker-position loss; V3:13 false deployed-slot claims) without any recovery procedure; searched V3:13-42. |
| RISK-4 | V3 | MET | V3:15 external Coder defaults with the failure scenario "If only slots change, a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and qwen4-max loses the prior picker position"; V3:13 deployed slots versus package wording. |
| RISK-5 | V3 | MET | V3:14 "Strict AC1 would catch it"; V3:29 "tests/commands/test_workflow_command.py:204-220 requires byte identity" (verified :219-220) as the detector of mirror drift. |

## Invariant & Edge Case Coverage

| Criterion | Variant | Verdict | CEV evidence |
|---|---|---|---|
| INVA-1 | V1 | NOT MET | No evidence found — searched V1:12-35: no empty, single-element or maximum-size collection case (the cache/bundle tie is scored under INVA-4). |
| INVA-2 | V1 | MET | V1:23 downloaded cache versus bundled copy across `load()`; V1:25 the alias-policy tests depend on packaged tier data ("Maintained IDs derive from packaged tier aliases"). |
| INVA-3 | V1 | MET | V1:22 checks the validation guard: "`qwen4-max` passes the `_ID` regex at `models.py:65`" (verified regex `^[A-Za-z0-9._/:\-\[\]]{1,128}$`). |
| INVA-4 | V1 | MET | V1:23 strict-versus-equal boundary: "takes maximum version, so an equal-version cache wins. Advancing above `2026-11-11.1`". |
| INVA-5 | V1 | MET | V1:25 policy and data change combine: "New-ID negative cases at test_model_alias_policy.py:312-313 must change when data changes". |
| INVA-1 | V2 | NOT MET | No evidence found — searched V2:8-31. |
| INVA-2 | V2 | NOT MET | V2:22 names "stable environment slots" and "cache-version advancement" only as checked topics; no interaction across components is analysed. |
| INVA-3 | V2 | NOT MET | No evidence found — searched V2:12-31: no validation or guard condition is examined. |
| INVA-4 | V2 | MET | V2:15 count divergence between matrix and source: "48 — 47 supplied matrix rows plus the omitted route instruction" (verified: coverage.json:52 quotes only the exclusion sentence of source.md:41). |
| INVA-5 | V2 | NOT MET | No evidence found — searched V2:8-31: no effect of combined features or components is discussed. |
| INVA-1 | V3 | NOT MET | No evidence found — searched V3:13-42; absence from CCSESSION_MODEL_ORDER (V3:15) is a membership case, not an empty, single-element or maximum-size case. |
| INVA-2 | V3 | MET | V3:15 Coder slot and model-order state interacting with the proxy sort (local-gateway-alias-proxy.py:363-366); V3:26 cache versus bundle in models.py:233-244. |
| INVA-3 | V3 | MET | V3:28 checks guard conditions: "text-only/always-thinking handling uses response text, not model IDs (local-gateway-alias-proxy.py:419-426)" (verified `_TEXT_ONLY` and `_EFFORT_REJECT` match error-body text). |
| INVA-4 | V3 | MET | V3:26 "max returns the first equal item" (equal-version boundary); V3:40 "850K except Grok, while observations give 900K slot windows in tiers 2b/3" (verified MODEL-TIERS.md:68 against gateway-observations.json:28). |
| INVA-5 | V3 | MET | V3:15 slots changed without model order combine to move qwen4-max; V3:30 "NAMED_IDS derives from review tiers, so new aliases become accepted automatically; the new-ID negative examples need removal". |

## Subtotals

| Variant | COMP | CORR | STRU | CLAR | RISK | INVA | Total/30 |
|---|---|---|---|---|---|---|---|
| V1 | 4 | 2 | 3 | 3 | 2 | 4 | 18 |
| V2 | 4 | 3 | 4 | 3 | 1 | 1 | 16 |
| V3 | 3 | 5 | 5 | 3 | 2 | 4 | 22 |
