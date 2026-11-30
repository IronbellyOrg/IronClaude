# Base Selection Report

## Quantitative Scoring (50% weight)

Computed by a script from the card text only; a second run gave a byte-identical result (same output hash). Definitions used, because the cards carry no FR/NFR/R requirement IDs:
- Requirement coverage (RC): the requirement set is the 47 INF rows of `artifacts/reflect-pre/artifacts/coverage.json`, the inventory of the source the cards audited. A row counts as covered when the card names its INF ID, alone or inside a written range or list (for example "INF-001..026, 029..035", "INF-008–014", "INF-036/045"), or repeats at least 3 consecutive content words of the row's quote (coverage.json tokenizer and stopword list).
- Internal consistency (IC): claims = substantive lines (bullets, table data rows, paragraph lines), excluding headings, table header and separator rows and the three header metadata lines. Contradictions = the intra-variant contradictions found in Step 1 (diff-analysis.md: X-007 in V1; X-008 and X-009 in V3; none in V2).
- Specificity ratio (SR): concrete = substantive lines with a digit, backticked code, a file name with extension, an issue number (#N) or an INF ID; vague = lines with a protocol vague term ("appropriate", "as needed", "properly", "adequate", "should consider", "might", "various", "etc.", "best practices", "industry standard"). SR = concrete / (concrete + vague).
- Dependency completeness (DC): internal references = "row N" / "rows N-M" pointers to the card's own deviation table; resolved when every named row exists. A card with no internal reference has no unresolved reference, so 0/0 is recorded as 1.0 for all such cards alike.
- Section coverage (SC): H2 count / largest H2 count (5).

Limit: RC rewards checkable requirement references. V2's 0.0000 means it names no INF ID and quotes no requirement; it does not prove V2 skipped rows (calibration-2 rates its coverage as topic-level, not per-row).

| Metric | Weight | Variant 1 (variant-1-original; analyzer) | Variant 2 (variant-2-original; qa) | Variant 3 (variant-3-original; refactorer) |
|--------|--------|-------------------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.7872 (37/47: all by named ID ranges; misses INF-027, 028, 036-038, 043-047) | 0.0000 (0/47: claims all 47 rows plus one, but names no INF ID and repeats no 3-word run of any quote) | 0.6170 (29/47: 28 named IDs plus INF-027 by a 3-word quote match) |
| internal_consistency | 0.25 | 0.9444 (1 - 1/18; X-007) | 1.0000 (1 - 0/13) | 0.8947 (1 - 2/19; X-008, X-009) |
| specificity_ratio | 0.15 | 1.0000 (14/(14+0)) | 1.0000 (6/(6+0)) | 1.0000 (14/(14+0)) |
| dependency_completeness | 0.15 | 1.0000 (no internal reference; 0/0 recorded as 1.0) | 1.0000 (no internal reference; 0/0 recorded as 1.0) | 1.0000 (2/2: "rows 1–3", "row 4") |
| section_coverage | 0.15 | 0.8000 (4/5 H2) | 0.8000 (4/5 H2) | 1.0000 (5/5 H2) |
| **quant_score** | | **0.8923** | **0.6700** | **0.8588** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent evaluator agents applied the 30-criterion rubric with the Claim-Evidence-Verdict rule: pass 1 in input order (V1, V2, V3; scoring/qual-pass-1.md) and pass 2 in reverse order (V3, V2, V1; scoring/qual-pass-2.md). Neither saw the debate transcript, the rounds, this report or the calibration files. "Source input" for completeness was the full audit task (the plan versus source.md, 47 INF rows), not each card's assigned slice; a slice is noted in the evidence where it matters. The two passes agreed on 84 of 90 criterion verdicts; the 6 disagreements were re-evaluated once with both passes' evidence (scoring/qual-reeval.md), and that verdict is final. Each evidence cell below is shortened from the governing pass or re-evaluation file ("P1=P2" = both passes agreed; text from pass 1).

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| COMP-1 Covers all explicit requirements | NOT MET | P1=P2. Claim: covers all 47 INF requirements of the audit task. Evidence: V1:16 audits only "INF-001..026, 029..035, ... | MET | P1=P2. V2:15 "Spec units audited: **48** — 47 supplied matrix rows plus the omitted route instruction"; V2:16 ... | NOT MET | P1=P2. V3:20 "Spec units audited: 28 (INF-008–014, 017–024, 031, 035–038, 040–047)", the brief-3 slice. 19 rows ... |
| COMP-2 Edge cases/failures | MET | P1=P2. V1:23 tie case: "adds cache first then bundle and takes maximum version, so an equal-version cache wins"; ... | NOT MET | P1=P2. No evidence found — searched Deviations V2:8-12, Adherence summary V2:15-18, Checked scope V2:22-26, Notes ... | MET | P1=P2. V3:15 "If only slots change, a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and ... |
| COMP-3 Dependencies/prerequisites | MET | P1=P2. V1:25 "Maintained IDs derive from packaged tier aliases. New-ID negative cases at ... | MET | P1=P2. V2:16 "including preparatory and PR-phase responsibilities outside the implementation executor"; V2:26 ... | MET | P1=P2. V3:15 "Not Blocking: PR/Coder issue author reads source.md:53 after the executor"; V3:30 "NAMED_IDS derives ... |
| COMP-4 Success/completion criteria | MET | P1=P2. V1:17 states the condition for a satisfied requirement: "Fully adherent or carried by a Constraint or ... | MET | P1=P2. V2:25 "The plan's constraints and task acceptance criteria supply substantive coverage beyond the mechanical ... | NOT MET | P1=P2. No evidence found — searched verdict V3:9, Adherence summary V3:20-22, Clean checks V3:26-30, Notes V3:40-42. ... |
| COMP-5 Out-of-scope items | MET | P1=P2. V1:33 "That is outside this plan's named scope."; V1:35 "No implementation diff or post-change tests were ... | MET | P1=P2. V2:31 "Runtime correctness, deployment changes and backend context limits remain outside this pre-execution ... | MET | P1=P2. V3:42 "No tests, Coder-default inspection or rows outside this slice were checked"; V3:40 "Unverified, not ... |
| **Subtotal** | **4/5** | | **4/5** | | **3/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| CORR-1 No factual errors | NOT MET | P1=P2. Claim: no factual errors. Evidence: V1:24 "Plan lines 20 and 37 retain 1,000,000 and external 850K/900K as ... | MET | P1=P2. Verified V2's checkable claims: coverage.json:52 is INF-035, which quotes only the exclusion sentence of ... | MET | P1=P2. Spot-verified V3's citations: retry.md:162 "it now holds glm-5.3" (canonical and plugin); ... |
| CORR-2 Feasible approaches | MET | P1=P2. V1:23 "Advancing above `2026-11-11.1` with the loader unchanged and a predecessor-cache test addresses this" ... | MET | P1=P2. V2:12 "adding this inventory row changes no implementation decision"; V2:29 "Record the coverage-inventory ... | MET | P1=P2. Proposals stay within the constraints: V3:16 extend the existing `_assert_tiers_match_ccsession_slots` and ... |
| CORR-3 Consistent terminology | NOT MET | P1=P2. Both table rows use Category "No substantive deviation" (V1:12-13), which is not one of the four taxonomy ... | NOT MET | P1=P2. V2:12 Category "Audit-mapping Drift, non-blocking" applies the plan-deviation term Drift to coverage.json (an ... | MET | P1=P2. Every row uses a taxonomy category ("Drift", V3:13-16) and the tally uses the same four categories (V3:22); ... |
| CORR-4 No internal contradictions | NOT MET | P1=P2. V1:16 "about 20 source requirements ... (INF-001..026, 029..035, 039..042 as named in the brief)": the listed ... | MET | P1=P2. Counts reconcile: V2:15 48 units = 47 rows + 1; V2:17 "Fully adherent audit mappings: **47**" plus V2:18 ... | NOT MET | Re-eval (P1 MET, P2 NOT MET): row 4 records Drift against INF-029, outside the card's audited slice (V3:42 says nothing outside it was checked), and 24 adherent + 4 drift units leaves row 4 attached to no audited unit. |
| CORR-5 Claims supported | MET | P1=P2. Rows and checks carry file:line evidence: V1:12 "tests/review/test_review_panel_reflect_profile.py:57-91; ... | NOT MET | P1=P2. V2:22-23 assert checks on about 15 topics ("Checked exact replacements, positions, labels/classes, stable ... | MET | P1=P2. Each row carries 3-9 citations (e.g. V3:13 "source.md:21,19,27,53; ... |
| **Subtotal** | **2/5** | | **3/5** | | **4/5** | |

Note on CORR-1 for Variant 1: the two passes agree on NOT MET because V1:24 attributes the 850K/900K external windows to plan lines 20 and 37, where neither figure appears (diff-analysis.md C-014). They disagree on whether V1:34's "56 old-ID hits" reproduces (pass 1: 50 lines by case-sensitive Grep; pass 2: 56 by a case-insensitive count that includes display names). The verdict does not depend on that count.

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| STRU-1 Logical ordering | MET | P1=P2. Order: header (V1:3-5), Deviations with verdict and table (V1:7-13), Adherence summary (V1:15), What I ... | MET | P1=P2. Order: Deviations (V2:7), Adherence summary (V2:14), Checked scope and reasoning (V2:20), Notes (V2:28). | MET | P1=P2. Order: Deviations (V3:7), Adherence summary (V3:18), Clean checks (V3:24), Challenges to T1 (V3:32), Notes ... |
| STRU-2 Consistent hierarchy | MET | P1=P2. One H1 (V1:1) and four H2 (V1:7, 15, 20, 32); no H3 and no orphaned subsection. | MET | P1=P2. One H1 (V2:1) and four H2 (V2:7, 14, 20, 28); no H3. | MET | P1=P2. One H1 (V3:1) and five H2 (V3:7, 18, 24, 32, 38); no H3. |
| STRU-3 Separation of concerns | MET | Re-eval (P1 NOT MET, P2 MET): the sections keep findings, counts, checked reasoning and notes apart; pass 1's objection (non-taxonomy row labels at V1:12-13) is a terminology issue already scored under CORR-3. | MET | P1=P2. Finding (V2:10-12), counts (V2:15-18), scope and reasoning (V2:22-26) and recommendation plus disclosure ... | MET | P1=P2. Clean checks (V3:26-30) and challenges to the T1 card (V3:34-36) are kept in their own sections, apart from ... |
| STRU-4 Navigation aids | NOT MET | P1=P2. No evidence found — searched all five parts (V1:1-35): no table of contents, index, or internal ... | NOT MET | P1=P2. No evidence found — searched V2:1-31: no table of contents or internal cross-reference; V2:29 "the ... | MET | P1=P2. Internal cross-reference V3:22 "in rows 1–3, plus the row 4 Note" ties the tally to table rows; V3:34-35 ... |
| STRU-5 Artifact conventions | MET | P1=P2. Has the reflect-card parts: verdict line V1:8; six-column table (#, Category, Location, What diverged, ... | MET | P1=P2. Verdict line V2:8; six-column table V2:10; adherence summary V2:15-18; checked scope V2:22-26; notes V2:29-31. | MET | P1=P2. Verdict line V3:9; six-column table V3:11; adherence summary V3:20-22; checked scope V3:24-30; notes V3:38-42. |
| **Subtotal** | **4/5** | | **4/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| CLAR-1 Unambiguous language | NOT MET | P1=P2. V1:16 "about 20 source requirements" is an approximate count next to an explicit 37-ID list, and V1:17 "all ... | MET | P1=P2. No hedging: V2:12 "adding this inventory row changes no implementation decision"; V2:29 "Proceed on this ... | NOT MET | P1=P2. V3:35 "F4 is mostly stale" leaves unsaid which part still holds; V3:16 "can be extended rather than making ... |
| CLAR-2 Concrete | MET | P1=P2. Concrete IDs, regex and versions: V1:22 "replaces `glm-5.3` with `glm-5.4` and `Qwen3.8-max` with lowercase ... | NOT MET | P1=P2. The reasoning is abstract topic lists: V2:22 "Checked exact replacements, positions, labels/classes, stable ... | MET | P1=P2. V3:15 concrete mechanism: "a model absent from CCSESSION_MODEL_ORDER is sorted after listed models and ... |
| CLAR-3 Clear section purpose | MET | P1=P2. Each section sums up in one sentence: Deviations = two LOW notes (V1:8); Adherence = unit counts (V1:16-18); ... | MET | P1=P2. Deviations = one audit note (V2:8); Adherence = counts (V2:15-18); Checked scope = what was checked and the ... | MET | P1=P2. Deviations, Adherence summary, Clean checks, Challenges to T1 and Notes (V3:7, 18, 24, 32, 38) each have one ... |
| CLAR-4 Terms defined | NOT MET | P1=P2. "T1 card" (V1:30), "AC1" (V1:13), "INF-001" (V1:16) and "golden" (V1:26) are used without definition. | NOT MET | P1=P2. "T1 omission count" (V2:26), "matrix" (V2:12) and "audit mappings" (V2:17) are not defined. | NOT MET | P1=P2. "T1" (V3:32), "F1"/"F4" (V3:34-35), "AC1" (V3:13) and "INF-008" (V3:20) are not defined. |
| CLAR-5 Actionable next steps | MET | P1=P2. V1:34 names a decision point and its owner: telling package-dependent from historical assertions in ... | MET | P1=P2. V2:29 "Proceed on this reviewer's evidence. Record the coverage-inventory note without starting a blocking ... | MET | P1=P2. Rows name the missing plan content: V3:13 "The plan drops the dating option"; V3:14 "does not spell out their ... |
| **Subtotal** | **3/5** | | **3/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| RISK-1 >=3 risks with probability/impact | NOT MET | P1=P2. No evidence found — searched Deviations V1:10-13, checks V1:22-30, Notes V1:33-35. Rows carry only a LOW ... | NOT MET | P1=P2. No evidence found — searched V2:8-31: one LOW finding (V2:12), no probability or impact assessment, fewer ... | NOT MET | Re-eval (P1 NOT MET, P2 MET): the three Medium rows (V3:13-15) carry impact labels, but what pass 2 read as likelihood ("reduces the risk", "not Blocking") describes existing safeguards, not a probability. |
| RISK-2 Mitigation per risk | NOT MET | P1=P2. V1:33 identifies the unchecked remote path ("a hosted `models.json` could carry a higher version with the old ... | NOT MET | Re-eval (P1 MET, P2 NOT MET): V2 identifies no risk to mitigate; its single row (V2:12) is a coverage-inventory note with a disposition, not a risk with a mitigation. | NOT MET | Re-eval (P1 NOT MET, P2 MET): rows 1-3 imply mitigations, but the window mismatch at V3:40 ("Unverified, not graded") gets none; V1 failed on the same pattern in both passes. |
| RISK-3 Failure modes/recovery | NOT MET | P1=P2. A failure mode is named (V1:23 equal-version cache masking the bundle) but no recovery procedure is given for ... | NOT MET | P1=P2. No evidence found — searched V2:8-31: no failure mode or recovery procedure. | NOT MET | P1=P2. Failure modes are named (V3:15 picker-position loss; V3:13 false deployed-slot claims) without any recovery ... |
| RISK-4 External dependencies | MET | P1=P2. V1:33 external dependency (the remote `_fetch`, `models.py:260+`, which reads the hosted DEFAULT_URL copy) ... | NOT MET | P1=P2. Coder and deployment are named only as carried or out of scope (V2:26 "the later PR carries the detailed ... | MET | P1=P2. V3:15 external Coder defaults with the failure scenario "If only slots change, a model absent from ... |
| RISK-5 Monitoring/validation | MET | P1=P2. V1:34 "the plan's mandated pytest run catches any missed package-dependent case"; V1:23 "a predecessor-cache ... | NOT MET | P1=P2. V2:24 lists "required test/lint/sync outputs" only as checked deliverables ("These are planned checks, not ... | MET | P1=P2. V3:14 "Strict AC1 would catch it"; V3:29 "tests/commands/test_workflow_command.py:204-220 requires byte ... |
| **Subtotal** | **2/5** | | **0/5** | | **2/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence | Variant 3 | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| INVA-1 Collection boundaries | NOT MET | P1=P2. No evidence found — searched V1:12-35: no empty, single-element or maximum-size collection case (the ... | NOT MET | P1=P2. No evidence found — searched V2:8-31. | NOT MET | P1=P2. No evidence found — searched V3:13-42; absence from CCSESSION_MODEL_ORDER (V3:15) is a membership case, not ... |
| INVA-2 Cross-component state | MET | P1=P2. V1:23 downloaded cache versus bundled copy across `load()`; V1:25 the alias-policy tests depend on packaged ... | NOT MET | P1=P2. V2:22 names "stable environment slots" and "cache-version advancement" only as checked topics; no interaction ... | MET | P1=P2. V3:15 Coder slot and model-order state interacting with the proxy sort ... |
| INVA-3 Guard gaps | MET | P1=P2. V1:22 checks the validation guard: "`qwen4-max` passes the `_ID` regex at `models.py:65`" (verified regex ... | NOT MET | P1=P2. No evidence found — searched V2:12-31: no validation or guard condition is examined. | NOT MET | Re-eval (P1 MET, P2 NOT MET): V3:28 checks a guard and concludes there is no gap (text matching confirmed at proxy :422, :426); the criterion asks for gaps identified, and V3 identifies none. |
| INVA-4 Count divergence | MET | P1=P2. V1:23 strict-versus-equal boundary: "takes maximum version, so an equal-version cache wins. Advancing above ... | MET | P1=P2. V2:15 count divergence between matrix and source: "48 — 47 supplied matrix rows plus the omitted route ... | MET | P1=P2. V3:26 "max returns the first equal item" (equal-version boundary); V3:40 "850K except Grok, while ... |
| INVA-5 Interaction effects | MET | P1=P2. V1:25 policy and data change combine: "New-ID negative cases at test_model_alias_policy.py:312-313 must ... | NOT MET | P1=P2. No evidence found — searched V2:8-31: no effect of combined features or components is discussed. | MET | P1=P2. V3:15 slots changed without model order combine to move qwen4-max; V3:30 "NAMED_IDS derives from review ... |
| **Subtotal** | **4/5** | | **1/5** | | **3/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 | Variant 3 |
|-----------|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 | 3/5 |
| Correctness | 2/5 | 3/5 | 4/5 |
| Structure | 4/5 | 4/5 | 5/5 |
| Clarity | 3/5 | 3/5 | 3/5 |
| Risk Coverage | 2/5 | 0/5 | 2/5 |
| Invariant & Edge Case Coverage | 4/5 | 1/5 | 3/5 |
| **qual_score** | **19/30 = 0.6333** | **15/30 = 0.5000** | **20/30 = 0.6667** |

### Edge Case Floor Check

Floor: at least 1/5 on Invariant & Edge Case Coverage. Variant 1: 4/5, eligible. Variant 2: 1/5, eligible (at the floor). Variant 3: 3/5, eligible. The floor is not suspended; no variant is excluded.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| STRU-3 Separation of concerns | V1 | NOT MET | MET | DISAGREE | MET |
| RISK-2 Mitigation per risk | V2 | MET | NOT MET | DISAGREE | NOT MET |
| CORR-4 No internal contradictions | V3 | MET | NOT MET | DISAGREE | NOT MET |
| RISK-1 >=3 risks with probability/impact | V3 | NOT MET | MET | DISAGREE | NOT MET |
| RISK-2 Mitigation per risk | V3 | NOT MET | MET | DISAGREE | NOT MET |
| INVA-3 Guard gaps | V3 | MET | NOT MET | DISAGREE | NOT MET |

The other 84 criterion-variant pairs agreed in both passes and use the agreed verdict. Pass totals before re-evaluation: pass 1 V1 18, V2 16, V3 22; pass 2 V1 19, V2 15, V3 22.

Disagreements re-evaluated: 6
Final verdicts changed: 6 relative to one pass or the other (each re-evaluation sides with one pass by definition): 4 differ from pass 1 (STRU-3/V1, RISK-2/V2, CORR-4/V3, INVA-3/V3) and 2 differ from pass 2 (RISK-1/V3, RISK-2/V3). No re-evaluation produced a verdict outside the two passes.

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (variant-1-original; analyzer) | 0.446141 | 0.316667 | **0.762807** | 11 of 42 S/C/X points won (26.2%); 16 of 57 with L3 (28.1%) |
| V2 (variant-2-original; qa) | 0.335000 | 0.250000 | **0.585000** | 3 of 42 (7.1%); 3 of 57 (5.3%) |
| V3 (variant-3-original; refactorer) | 0.429395 | 0.333333 | **0.762729** | 21 of 42 (50.0%); 21 of 57 (36.8%) |

Exact values were computed with rational arithmetic (V1 quant 0.892281, V3 quant 0.858791, V2 quant 0.670000).

**Margin**: 0.000079 between V1 and V3 (0.0079 percentage points), below the 5% (0.05) threshold. V2 trails by 0.1778.
**Tiebreaker applied**: Yes, level 1 (debate performance). Variant 3 won 21 of the 42 diff points in the Step 2 scoring matrix and Variant 1 won 11 (50.0% against 26.2%). Counting the 8 forced-round L3 points as well, the tally is 21 against 16 of 57 (36.8% against 28.1%). Either way the gap is more than 5%, so level 1 decides and levels 2 (correctness count: V3 4/5, V1 2/5) and 3 (input order) are not needed. Level 2 would also have selected Variant 3.

### Calibration context (not part of the formula)

The protocol formula has no calibration term, so the blind calibration scores do not change the numbers above. They are attached as evidence weight: C1 = 0.79 (calibration-1.md), C2 = 0.60 (calibration-2.md), C3 = 0.83 (calibration-3.md). All three fall below the 0.85 reflect threshold, so each card carries reduced weight, and calibrator diversity was degraded (every requested class was already a reviewer). The selected base also has the highest calibrated confidence; Variant 2, the lowest-scoring card here, also has the lowest calibration (0.60: citation grounding 0.55, risk coverage 0.50). No backend model identity is verified, so no claim of model independence is made.

## Selected Base: Variant 3 (variant-3-original; reviewer-3, refactorer; requested class opus, backend unverified)

### Selection Rationale
Variant 1 and Variant 3 finished level on combined score (0.762807 against 0.762729). Variant 1 leads the quantitative layer (0.8923 against 0.8588) because it names more requirement IDs (37 against 29 of 47); Variant 3 leads the qualitative layer (20 against 19 of 30), mainly on correctness (4 against 2) and structure (5 against 4). The tiebreaker's first level, debate performance, decides it: in Step 2 the three advocates judged Variant 3's approach superior on 21 diff points and Variant 1's on 11, including every point that carries a surviving plan finding (C-006 and X-002 for MF-02; C-007 and X-003 for MF-03). Variant 3 also passes the edge-case floor (3/5). Variant 2 is eligible but trails by 0.1778.

### Strengths to Preserve from Base
1. The two findings the debate sustained as Medium, with their mechanisms and citations: MODEL-TIERS old rows keep current "Tier 2, 2b, 3" Status cells (V3 row 2; C-006, X-002) and the Coder proposal has no required content (V3 row 3; C-007, X-003).
2. Plan-line Location anchors on every row (S-005) and an exact, summable unit list tied to rows (S-007).
3. The separate "Challenges to T1" section with cited dispositions for F1 and F4 (S-002, C-012, X-005).
4. Fully checked citations in rows and clean checks: retry mirror byte identity, proxy response-text matching, frozen golden loading (C-015, C-017, C-018).
5. The external-window conflict flagged as unsettled (C-014, X-006) and the source-snapshot link problem (C-023, U-007).
6. The residual-risk statement about false deployed-slot claims (C-022).

### Strengths to Incorporate from Non-Base Variants
1. From Variant 1, Verdict line (V1:8): binary "PASS." followed by severity counts (S-006); the base's "PASS (with notes)" wording is replaced.
2. From Variant 1, "What I checked and why it holds" (V1:22-30): cited checks for exact IDs and casing against `models.py:65` and the gateway record (C-020), cache precedence and the `_fetch` boundary (C-013), alias policy at `test_model_alias_policy.py:312-313` (C-016), display labels (C-009), the #935/#941 seats (C-021) and the mechanical 20/47 versus semantic coverage basis (C-004).
3. From Variant 1, Notes (V1:34): the executor-judgment boundary for old-ID cases in `test_ccsession_tiers.py` with the pytest backstop, without the disputed hit count (C-019).
4. From Variant 2, Deviations row 1 (V2:12): the coverage-inventory note that coverage.json omits the quick-workflow route instruction (C-011, U-009), recorded as an audit-artifact note, not a plan deviation.
5. From the debate (X-001, X-004, C-002): the base's row 1 (retry dating) becomes a Note, its row 4 (helper reuse) is not a plan deviation, and the deviation categories are corrected to the four-category taxonomy.
6. From the Round 2.5 invariant probe (invariant-probe.md): the UNADDRESSED items, with INV-010, INV-011 and INV-014 at MEDIUM, graded under the governing consequence rule in the refactoring plan.
