# Base Selection Report

## Quantitative Scoring (50% weight)

Computed by the orchestrator from the card text; no LLM judgment. The spec has no formal requirement IDs, so requirement coverage uses section-level topic matching against the spec's nine requirement topics: scope items 1-5 (source.md:11-19) and constraint bullets 1-4 (source.md:23-26). A topic counts when the card raises a finding on it or reports a check of it.

| Topic (source.md line) | V1 | V2 | V3 |
|---|---|---|---|
| R1 move the 12 in batches, Task 3 assertion (11-15) | yes (checked: 12 `sonnet` sources) | yes (checked: 12; audit-scanner assertion) | yes (checked: 12; test:325) |
| R2 plugin copies and the parity test (16) | yes (F6; 22 plugin files) | yes (F1; 22 plugin files) | yes (F6, F7; parity checked) |
| R3 caller-override inventory (17) | no | yes (F2) | yes (F8, F9) |
| R4 docs rewrite (18) | yes (F1, F5) | yes (checked: 194 vs 150) | yes (F1, F2) |
| R5 blocker Resolved section (19) | no | no | no |
| R6 untouched exceptions (23) | yes (checked: 32 inherit, 2 opus, 6 pins) | no | yes (checked: 32 inherit, 52 with a model line) |
| R7 exact line, kept position (24) | yes (F6: frontmatter closing line) | no | yes (checked: no nested `model:`, files start with `---`) |
| R8 edit locations, sync, staging (25) | yes (F2) | yes (F3; 33-file arithmetic) | yes (F3; `make verify-sync`; 33 staged) |
| R9 final local gates (26) | no | yes (checked: named test files and Make targets exist) | yes (checked: every named test folder exists) |
| Covered | 6/9 | 6/9 | 8/9 |

| Metric | Weight | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) | Variant 3 (opus:refactorer) |
|--------|--------|-------------------|-------------------|-----|
| requirement_coverage | 0.30 | 0.667 (6/9 topics) | 0.667 (6/9) | 0.889 (8/9) |
| internal_consistency | 0.25 | 0.970 (1 contradiction in 33 finding/check lines: F1 headed "Blocking (Decision)" with body "Borderline Medium") | 1.000 (0 in 17) | 1.000 (0 in 33) |
| specificity_ratio | 0.15 | 1.000 (0 vague indicators; Grep for appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices: no match) | 1.000 (0 vague) | 1.000 (0 vague) |
| dependency_completeness | 0.15 | 1.000 (no internal cross-references; plan, spec and repo citations are external and excluded) | 1.000 (none) | 1.000 (none) |
| section_coverage | 0.15 | 1.000 (3 H2 of max 3) | 1.000 (3/3) | 1.000 (3/3) |
| **quant_score** | | **0.892** | **0.900** | **0.967** |

Finding/check line counts come from a Grep of each card for finding headings, bullets and numbered lines (V1 33, V2 17, V3 33). DC is 0/0 for every card and is set to 1.000 by convention (no unresolved reference).

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent judge passes (opus class, no access to the debate): pass 1 in input order V1, V2, V3 (`scoring/judge-pass1.md`); pass 2 in reverse order V3, V2, V1 (`scoring/judge-pass2.md`). Criteria were read for a plan-audit card. The six disagreements were re-evaluated by a third opus-class evaluator with both passes' evidence (`scoring/reeval.md`); its verdict is final. The tables list only criteria that are NOT MET after resolution; every other criterion is MET in both passes, with the passes' CEV evidence in the judge files.

### Completeness (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 1 Covers all explicit requirements | NOT MET: misses the README clause and the retry.md re-check; checked section truncated (both passes) | NOT MET (re-evaluated): spec item 5 (Task 9, source.md:19) never audited; misses the line-50 grep gap | NOT MET (re-evaluated): spec item 5 (source.md:19; plan:110-117) absent |
| 2-5 | MET | MET | MET |
| **Subtotal** | **4/5** | **4/5** | **4/5** |

### Correctness (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 1 No factual errors | NOT MET: F2 says source.md:25 limits edits to the listed paths; it allows `src/superclaude/` (both passes) | MET | MET |
| 5 Claims supported by evidence | NOT MET: F2's own citation (source.md:25) contradicts it; F5 cites 129-142 for line 150 (both passes) | MET (re-evaluated): every factual claim is backed by its citation | MET |
| 2-4 | MET | MET | MET |
| **Subtotal** | **3/5** | **5/5** | **5/5** |

### Structure (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 2 Consistent hierarchy | MET | MET | NOT MET (re-evaluated): F1-F6 use Evidence/Fix/Confidence sub-bullets, F7-F9 put them inline; F3 and F5 have no Fix bullet |
| 5 Follows card conventions | NOT MET: self-assessed confidence "Not delivered (truncated)" (both passes) | MET | MET |
| 1, 3, 4 | MET | MET | MET |
| **Subtotal** | **4/5** | **5/5** | **4/5** |

### Clarity (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 1 Unambiguous language | NOT MET: F1 headed Blocking, body "Borderline Medium" (both passes) | MET | MET |
| 4 Terms defined on first use | NOT MET: "consumer-unknown", "Blocking (Decision)", "picker ID" undefined | NOT MET: "Blocking (Missing)", "requirement-bearing span" undefined | NOT MET: "consumer-unknown", "follow-up candidate" undefined |
| 2, 3, 5 | MET | MET | MET |
| **Subtotal** | **3/5** | **4/5** | **4/5** |

### Risk Coverage (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 1 At least 3 risks with impact | MET | NOT MET: only F2 carries a deliverable impact (both passes) | MET |
| 2 Mitigation for each risk | MET | MET | NOT MET (re-evaluated): F3 and F5 (Medium) have no fix |
| 3 Failure modes | MET | NOT MET: F1 disclaims a failure (both passes) | MET |
| 4 External dependencies | MET | NOT MET: no gateway, tier workspace or proxy discussed (both passes) | MET |
| 5 Detection mechanism | MET | NOT MET (re-evaluated): fixes are a test skip, a manual read and a matrix row | MET |
| **Subtotal** | **5/5** | **1/5** | **4/5** |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V2 | V3 |
|-----------|----|----|----|
| 1 Collection boundaries | NOT MET: no empty/single/maximum case (both passes) | NOT MET (both passes) | MET: F6 empty plugin folder, `assert files` |
| 2-5 | MET | MET | MET |
| **Subtotal** | **4/5** | **4/5** | **5/5** |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 3/5 | 5/5 | 5/5 |
| Structure | 4/5 | 5/5 | 4/5 |
| Clarity | 3/5 | 4/5 | 4/5 |
| Risk Coverage | 5/5 | 1/5 | 4/5 |
| Invariant & Edge Case | 4/5 | 4/5 | 5/5 |
| **qual_score** | **23/30 = 0.767** | **23/30 = 0.767** | **26/30 = 0.867** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case | Eligible as base (floor 1/5) |
|---|---|---|
| V1 | 4/5 | yes |
| V2 | 4/5 | yes |
| V3 | 5/5 | yes |

## Position-Bias Mitigation

Pass 1 totals: V1 23, V2 24, V3 29. Pass 2 totals: V1 23, V2 23, V3 26. Disagreements: 6 of 90 criterion-variant pairs, all re-evaluated (`scoring/reeval.md`). The re-evaluator applied one standard to all three cards (for Completeness 1: every numbered spec item audited, the standard both passes had applied to V1).

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 1 | V2 | MET | NOT MET | DISAGREE | NOT MET (spec item 5 never audited; line-50 gap missed) |
| Correctness 5 | V2 | NOT MET | MET | DISAGREE | MET (every factual claim backed by its citation; grade disputes are not scored under this criterion for any card) |
| Risk Coverage 5 | V2 | MET | NOT MET | DISAGREE | NOT MET (no detection mechanism for any of its three risks) |
| Completeness 1 | V3 | MET | NOT MET | DISAGREE | NOT MET (spec item 5 absent) |
| Structure 2 | V3 | MET | NOT MET | DISAGREE | NOT MET (two formats in one findings list) |
| Risk Coverage 2 | V3 | MET | NOT MET | DISAGREE | NOT MET (F3 and F5 have no fix) |

Disagreements re-evaluated: 6
Final verdicts changed: relative to pass 1, 6 (all six pairs); relative to pass 2, 1 (V2 Correctness 5).

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet:analyzer) | 0.446 | 0.383 | **0.830** | not needed (5 points named superior) |
| V2 (haiku:qa) | 0.450 | 0.383 | **0.833** | not needed (5 points) |
| V3 (opus:refactorer) | 0.483 | 0.433 | **0.917** | not needed (20 points) |

**Margin**: 8.3% between V3 (0.917) and V2 (0.833) (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 3 (opus:refactorer)

### Selection Rationale
V3 has the highest combined score (0.917) by a margin of 8.3%, the highest requirement coverage (8 of 9 spec topics), full correctness (5/5, no verified factual error), the only full Invariant & Edge Case score (5/5) and the most debate points (20 of 23 named superior). It also has the highest calibrated confidence (0.82). Its weak spots, all confirmed in the debate or by the judges: no verdict line, two formats in one findings list, no fix text on F3 and F5, the conditional README reasoning in F7, line 45 in F2, the Medium grade on F5, and the overstated reuse claim in F9.

### Strengths to Preserve from Base
1. F1: the Task 8 acceptance check cannot match docs:50, with the affected action named and the issue-anchored fix `wait(s|ing)? for \[?issue #?932` (C-001, 97%).
2. F3 with the correct scope attribution (source.md:25 vs plan:21) and the Haiku-only guard (C-004, X-001).
3. F4's framing of the tier-workspace limit as the spec's premise, not a plan deviation, with the failure marked UNVERIFIED (C-005, X-002).
4. F2's line 39 (C-006), F6's non-empty guard with the repo precedent (C-008).
5. The broad "Checked, no defect" section (U-010).

### Strengths to Incorporate from Non-Base Variants
1. From V1 F1: the per-line account of which pattern part catches lines 3, 33 and 194 (C-001).
2. From V1 F2: `src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68` becomes false (C-004).
3. From V1 F3: plugin `workflow-reviser` users are the group most likely outside a tier workspace (C-005).
4. From V2: an explicit verdict line (S-001) and a "What changes if corrected" field on every finding (S-003).
5. From V2 F1: the README exclusion as an input boundary graded Medium, replacing V3 F7's conditional reasoning (C-002).
6. From V2 F2: the missing record of the retry.md re-check, kept as a Note (C-003).
7. From the debate (A-003, no card): Task 1's named reads omit `sc-reflect-protocol/SKILL.md` §11.3, the computed model class for `confidence-calibrator` (Medium).
