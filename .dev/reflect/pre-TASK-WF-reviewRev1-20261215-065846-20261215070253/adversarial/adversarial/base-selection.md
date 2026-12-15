# Base Selection Report

## Quantitative Scoring (50% weight)

Adaptation for review cards (documented so a re-run gives the same numbers): the "source requirements" are the seven card findings that survive as non-rejected merged findings (M1 to M7 in `../merged-verdict.md`); a "claim" is one findings-v2 entry; a "concrete statement" is a finding that cites at least one path:line; internal references are the card's own gap numbers; sections are H2 headings of the card body.

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|--------|--------|-----------------------------|----------------------|
| requirement_coverage | 0.30 | 1.000 (7 of 7: M1-M7) | 0.286 (2 of 7: M1, M5) |
| internal_consistency | 0.25 | 0.857 (1 contradiction in 7 claims: the F1 claim string calls "extra-name" a preservation case while gap 1's text does not) | 0.667 (1 in 3: F2 is tagged `severity: MAJOR` with `blocking: true` and called "Blocking (Decision)", while its F3 uses MAJOR for non-blocking) |
| specificity_ratio | 0.15 | 1.000 (7 of 7 findings cite path:line) | 1.000 (3 of 3) |
| dependency_completeness | 0.15 | 1.000 (gap references "gaps 3 to 6", "gap 7", "gap 4" all resolve) | 1.000 (gaps 1-3 resolve) |
| section_coverage | 0.15 | 1.000 (5 H2: Gaps, Findings block, Verdict, What I checked, Not checked) | 0.600 (3 H2: What I checked, Gaps, Findings block) |
| **quant_score** | | **0.964** | **0.643** |

Computation: V1 = 0.30(1.000) + 0.25(0.857) + 0.15 + 0.15 + 0.15 = 0.964. V2 = 0.30(0.286) + 0.25(0.667) + 0.15 + 0.15 + 0.15(0.600) = 0.643.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

CEV rule: MET needs a cited place in the card (V1 = `variant-1-original.md`, V2 = `variant-2-original.md`, line numbers of those files); no citation means NOT MET.

### Completeness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Covers all explicit requirements (audit of the plan against the review and its Revision 1) | MET | V1:82-98 walks B1-B4, M5-M9, the gh_read callers, the fixtures, the runbook, Wave 6b, the registry | NOT MET | V2:11-12 claims "every Revision 1 repair, shared-file ordering" but gives no per-item evidence and missed the shared-file audit (conceded, `debate/round2-v2.md:5`) |
| Addresses edge cases and failure scenarios | MET | V1:8-14 (before-run failure modes), :16-21 (audit failure) | MET | V2:17 (before-run failure, old-endpoint compatibility) |
| Includes dependencies and prerequisites | MET | V1:39-42 (Task 18 chain), :21 (Constraint 22 shared file) | NOT MET | no dependency analysis in V2:8-29 |
| Defines success or completion criteria (a fix per finding) | MET | V1:15, :21, :32 ("Fix:" lines) | MET | V2:17, :22 ("Split the new-message assertion", "Require matching reads") |
| Specifies what is out of scope or not checked | MET | V1:98-101 ("Not checked") | MET | V2:13 ("Not checked: No commands, tests, live GitHub operations") |
| **Subtotal** | **5/5** | | **3/5** | |

### Correctness (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| No factual errors | NOT MET | V1:13 cites `test_staging_parity.py:589-590` (file has 217 lines); V1:44-46 calls extra-name a preservation case (plan:116 says defect) | MET | judge checked V2:18, :21, :24 citations: true |
| Technical approaches feasible | MET | V1:15, :21 fixes are feasible edits to plan text | MET | V2:17, :22 fixes feasible |
| Terminology consistent | MET | V1 uses BLOCKING / MAJOR / MINOR consistently with `blocking` flags (V1:43-77) | MET | V2 uses Blocking (Decision) and MAJOR consistently in prose (V2:17-23) |
| No internal contradictions | NOT MET | F1 claim string (V1:44-46) vs gap 1 list (V1:9-11) | NOT MET | F2 `severity: MAJOR` with `blocking: true` (V2:35) |
| Claims supported by evidence | MET | every gap cites path:line (V1:8-44) | MET | every gap has an Evidence line (V2:18, :21, :24) |
| **Subtotal** | **3/5** | | **4/5** | |

### Structure (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Logical section ordering | MET | gaps, findings, verdict, checks (V1:8-101) | MET | verdict, checks, gaps, findings (V2:8-43) |
| Consistent hierarchy depth | MET | H2 only, numbered gaps (V1:8-101) | MET | H2 only (V2:10-26) |
| Clear separation of concerns | MET | Gaps vs Findings block vs What I checked | MET | What I checked vs Gaps vs Findings block |
| Navigation aids (cross-references) | MET | verdict cites "gaps 1 and 2", "Gaps 3 to 6", "Gap 7" (V1:78-80) | NOT MET | verdict (V2:8-9) names no gap numbers |
| Follows the card convention (findings-v2 plus calibration) | MET | V1:43-78, :101-102 | MET | V2:29-45 |
| **Subtotal** | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Unambiguous language | MET | V1:8-42 states each defect with file and line | NOT MET | V2:9 "insufficiently specified"; V2:27 "Most requirements have substantive task coverage" |
| Concrete rather than abstract | MET | V1:16-20 names regex, function and registry | MET | V2:17 names the message text and the script line |
| Each section has a clear purpose | MET | headings V1:8, :42, :78, :82, :97 | MET | headings V2:10, :15, :26 |
| Acronyms and domain terms defined | NOT MET | B4, CR-05, R1-R6 used undefined (V1:44, :97) | NOT MET | B1-B4, M5-M7 used undefined (V2:41-43) |
| Actionable next steps | MET | "Fix:" lines V1:15, :21, :32 | MET | V2:17, :22 |
| **Subtotal** | **4/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| At least 3 risks with probability and impact | MET | 7 findings with severity and calibration (V1:43-77, :101-102) | MET | 3 findings with severity and calibration (V2:29-45) |
| Mitigation for each risk | NOT MET | F5, F6, F7 carry no fix (V1:34-44) | NOT MET | F3 carries no fix (V2:24-28) |
| Failure modes and recovery | MET | V1:11-15 (before-run failure and fix) | MET | V2:17 (before-run failure and fix) |
| External dependencies and their failure | MET | V1:27-32 (design on another branch), :97-98 (live issue state not checked) | NOT MET | none in V2:8-29 |
| Detection or validation mechanism | MET | V1:16-19 (the audit test), :26 (plan line 270 catches F3) | MET | V2:17 (the saved before-run) |
| **Subtotal** | **4/5** | | **3/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant 1 | Evidence | Variant 2 | Evidence |
|-----------|-----------|----------|-----------|----------|
| Collection boundaries (empty, single, maximum) | NOT MET | neither empty Task 5 set examined | NOT MET | same |
| State interactions across components | MET | check-runs vs jobs state of the fake (V1:10-13) | MET | old-endpoint compatibility (V2:17) |
| Guard condition gaps | MET | audit guard (V1:16-19), phrase pin (V1:44) | MET | before-run acceptance guard (V2:17) |
| Count divergence | MET | "All 23 gh_read callers ... match" (V1:88) | MET | "all 16 graded findings ... 11 recommended changes ... 18 tasks" (V2:11) |
| Interaction effects | MET | Task 9/10 audit, Task 13 vs token test, Task 18 vs 14 (V1:19, :41, :44) | NOT MET | none in V2:8-29 |
| **Subtotal** | **4/5** | | **3/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 5/5 | 3/5 |
| Correctness | 3/5 | 4/5 |
| Structure | 5/5 | 4/5 |
| Clarity | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 3/5 |
| Invariant & Edge Case Coverage | 4/5 | 3/5 |
| **qual_score** | **25/30 = 0.833** | **20/30 = 0.667** |

### Edge Case Floor Check
Variant 1: 4/5, eligible. Variant 2: 3/5, eligible. Floor not suspended.

## Position-Bias Mitigation

Pass 1 scored the cards in input order (V1, V2); pass 2 scored them in reverse order (V2, V1) from the card text alone. Pass 2 disagreed on two criterion-variant pairs; both were re-evaluated with the two passes' evidence side by side.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness: covers all explicit requirements | V2 | NOT MET | MET | DISAGREE | NOT MET (V2:11-12 is a claim with no per-item evidence, and the card missed the shared-file audit it says it checked) |
| Risk: at least 3 risks with probability and impact | V2 | MET | NOT MET | DISAGREE | MET (exactly 3 findings, each with severity and a calibrated confidence, V2:29-45) |
| all other 58 pairs | V1, V2 | as tabled | same | AGREE | as tabled |

Disagreements re-evaluated: 2
Final verdicts changed: 0

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet:analyzer) | 0.482 | 0.417 | **0.899** | not needed (points won 4) |
| V2 (haiku:qa) | 0.321 | 0.333 | **0.655** | not needed (points won 3) |

**Margin**: 24.4 points (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 1 (sonnet:analyzer, reviewer-1)

### Selection Rationale
Variant 1 covers all seven card findings that survive grading (M1 to M7), its findings cite real path:line evidence, and it alone found the one surviving card-level Medium (the tracked release-testing design copy, C-005). Its weaknesses are grade inflation (F2 Blocking, F3 and F6 MAJOR, all conceded by its own advocate in Round 2) and two form errors in F1 (a wrong line cite and a mislabelled case), which the merge corrects. Debate non-convergence (71%) forced selection by score; the 24.4-point margin makes the choice stable.

### Strengths to Preserve from Base
1. The seven findings, their evidence trails and the "What I checked" walk of every Revision 1 repair (V1:8-44, :82-98).
2. F1's broader trace of Task 5 (missing-job case, moved cut-from case) as context for the repair, marked as conditional where the debate showed it is.
3. F4's tracked-design evidence (`docs/designs/sc-release-testing.md:540`).

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2, gap 1 and F1 (V2:14-18, :29-34): the assumption-free proof of the Task 5 blocker (the PASS text, `scripts/staging_parity.py:652-655`) as M1's lead evidence, and its remedy "keep old-endpoint answers compatible during the before-run" in M1's repair.
2. From Variant 2, gap 2 and F2 (V2:19-22): merged into V1's F5 as one finding (M5), with Variant 2's concrete fix wording kept as context; the grade follows the debate (Note).
3. From Variant 2, gap 3 and F3 (V2:24-28): carried as M8, Rejected as a plan finding, and recorded as a tooling note about the coverage matrix.
4. From the Round 2.5 probe (not a variant, recorded for completeness): INV-001 into M1's repair; INV-002, INV-003, INV-004, INV-005, INV-006, INV-007 and INV-017 as judge-verified rows P1 to P7.
