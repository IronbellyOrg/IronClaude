# Base Selection Report

Variants: A = Variant 1 (reviewer-1, sonnet:analyzer), B = Variant 2 (reviewer-2, haiku:qa), C = Variant 3 (reviewer-3, opus:refactorer).

## Quantitative Scoring (50% weight)

Source requirements: source.md has no FR/NFR IDs, so section-level topic matching was used over 14 requirement topics taken from source.md:11, :19-:20, :23, :26-:27, :28: (1) 1-2-3-4 s wait schedule; (2) re-check after each wait / continue when gone; (3) report the actual path; (4) age from modification time; (5) never delete, move or edit the lock; (6) no raised bound for long hooks / no Orca environment change; (7) contract test; (8) align the technical reference; (9) sync, lint, targeted tests; (10) keep WC-9 git-write restrictions; (11) keep the WC-5 mapping; (12) no unrelated routing-guide change; (13) age is a hint, not proof; (14) keep the sc-git-protocol lock refusal.

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 0.286 (4/14: topics 4, 7, 8, 11) | 1.000 (14/14; card :10, :14, :18-21) | 0.571 (8/14: topics 2, 4, 6, 7, 8, 9, 11, 14) |
| internal_consistency | 0.25 | 1.000 (0 contradictions / 12 claims) | 0.900 (1 / 10: one finding graded MEDIUM and Blocking at :10) | 1.000 (0 / 20) |
| specificity_ratio | 0.15 | 1.000 (10 concrete / 0 vague) | 1.000 (8 / 0) | 0.909 (20 concrete / 2 vague: "ideally" :11, "defensible" :16) |
| dependency_completeness | 0.15 | 1.000 (no unresolved internal refs) | 1.000 | 1.000 |
| section_coverage | 0.15 | 0.667 (2 H2 / max 3) | 1.000 (3 H2) | 0.667 (2 H2) |
| **quant_score** | | **0.736** | **0.975** | **0.808** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Evaluated by two independent scorer agents (Pass 1 input order, Pass 2 reverse order) with Claim-Evidence-Verdict per criterion; disagreements re-evaluated by a third agent (see Position-Bias Mitigation). Final verdicts below.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | Misses the source.md:11 test requirement (variant-1:19) | MET | :10 source.md:11; :14 source.md:19, :26 | MET | :11 source.md:11; :29-30 |
| Edge cases / failures | MET | :10 copy of the wording fails the acceptance check | MET | :10 deleting instructions leaves checks passing | MET | :10 pointer aims at a bullet that allows no refs |
| Dependencies / prerequisites | MET | :22 dependency order | NOT MET | none | MET | :17 dependency; :27 Makefile scope |
| Success / completion criteria | MET | :6 PASS with all-Note findings | NOT MET (re-eval) | :6 bare FAIL; :10 double grade | MET | :6 FAIL (2 blocking, 1 medium, 5 notes) |
| Out of scope / not checked | NOT MET | no statement | MET | :23 runtime unverified | MET | :32 no commands run; :16 narrow scope |
| **Subtotal** | **3/5** | | **3/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| No factual errors | NOT MET | PASS contradicts two verified blockers (conceded) | MET | INF-008 slip verified | MET | F1, F2 verified |
| Feasible approaches | MET | :12 re-read, do not shift | NOT MET | no fix | MET | :10 reorder; :11 add phrases |
| Consistent terminology | MET | Note throughout | NOT MET | :10 mixed scales | MET | grades match :6 counts |
| No internal contradictions | MET | none | NOT MET | :10 Medium and Blocking | MET | 8 findings = 2+1+5 |
| Claims supported by evidence | MET | file:line throughout | MET | test :896-902, source.md:11 | MET | file:line throughout |
| **Subtotal** | **4/5** | | **2/5** | | **5/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Logical ordering | MET | verdict, findings, checked | MET | verdict, deviation, note, checked | MET | findings by severity |
| Consistent hierarchy | MET | H2 sections | MET | H2 sections | MET | H2 sections |
| Separation of concerns | MET | findings apart from checked list | MET (re-eval) | :8-10, :12-14, :16-21 own sections | MET | defects apart from clean list |
| Navigation aids | NOT MET (re-eval) | citations are evidence, no summary | NOT MET (re-eval) | no summary | MET | :6 count summary |
| Artifact conventions | MET | graded findings, verdict, checked | NOT MET | grade unresolved | MET | all parts present |
| **Subtotal** | **4/5** | | **3/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Unambiguous language | MET | plain notes | NOT MET | :10 two grades | NOT MET (re-eval) | :11 "ideally the no-raise phrase" |
| Concrete | MET | `:59` vs `:61` | MET | four behaviours named | MET | exact phrases and lines |
| Clear section purpose | MET | clear | NOT MET | matrix note's role unclear | MET | clear |
| Terms defined | NOT MET | `_check_rule` undefined | NOT MET | INF-008, Drift undefined | NOT MET | `_check_rule`, RULE_PHRASES undefined |
| Actionable next steps | MET (re-eval) | :12 "must re-read the edited contract" | NOT MET | no fix | MET | "Fix:" on F1, F2 |
| **Subtotal** | **4/5** | | **1/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| >=3 risks with impact | NOT MET (re-eval) | only :10, :12 | NOT MET | one risk | MET | :10, :11, :12, :14 |
| Mitigation for each | NOT MET | :10 none | NOT MET | none | NOT MET | findings 3-7 none |
| Failure modes | MET | :10 | MET | :10 | MET | :10 |
| External dependencies | NOT MET (re-eval) | :21 helpers exist, no failure case | MET (re-eval) | :10 checker only searches listed phrases | MET | :27 Makefile; :29 safety.md:32 |
| Validation mechanism | MET | :11 mutation test | MET | :21 tests, lint, sync | MET | :13 per-phrase pattern |
| **Subtotal** | **2/5** | | **3/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Collection boundaries | MET | :17 anchor occurs once | NOT MET | no occurrence counts | MET | :22 phrases unique; :26 one index.lock |
| State interactions | MET | :12 contract vs tech-ref | MET | :10 spec, checker, contract | MET | :10 :43 vs :46 |
| Guard-condition gaps | NOT MET | :11 misses checker gap | MET | :10 checker only finds listed phrases | MET | :14 whole-file search |
| Count divergence / off-by-one | MET | :12 shift by +1 warning | MET | :14 :19 vs :20 | MET | :10 last-bullet shift; :15-16 |
| Interaction effects | MET | :10 Task 1 vs Task 2 | MET | :20 heading vs same-line rule | MET | :14 Task 3 vs Task 2 |
| **Subtotal** | **4/5** | | **4/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 | Variant 3 |
|-----------|-----------|-----------|-----------|
| Completeness | 3/5 | 3/5 | 5/5 |
| Correctness | 4/5 | 2/5 | 5/5 |
| Structure | 4/5 | 3/5 | 5/5 |
| Clarity | 4/5 | 1/5 | 3/5 |
| Risk Coverage | 2/5 | 3/5 | 4/5 |
| Invariant & Edge Case | 4/5 | 4/5 | 5/5 |
| **qual_score** | **21/30 = 0.700** | **16/30 = 0.533** | **27/30 = 0.900** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case | Eligible as base |
|---------|----------------------|------------------|
| Variant 1 | 4/5 | Yes |
| Variant 2 | 4/5 | Yes |
| Variant 3 | 5/5 | Yes |

## Position-Bias Mitigation

Pass 1 totals: V1 22, V2 18, V3 27. Pass 2 totals: V1 22, V2 14, V3 28.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Structure: navigation aids | V1 | MET | NOT MET | DISAGREE | NOT MET |
| Clarity: actionable next steps | V1 | NOT MET | MET | DISAGREE | MET |
| Risk: >=3 risks | V1 | NOT MET | MET | DISAGREE | NOT MET |
| Risk: external dependencies | V1 | MET | NOT MET | DISAGREE | NOT MET |
| Completeness: success criteria | V2 | MET | NOT MET | DISAGREE | NOT MET |
| Structure: separation of concerns | V2 | MET | NOT MET | DISAGREE | MET |
| Structure: navigation aids | V2 | MET | NOT MET | DISAGREE | NOT MET |
| Risk: external dependencies | V2 | MET | NOT MET | DISAGREE | MET |
| Clarity: unambiguous language | V3 | NOT MET | MET | DISAGREE | NOT MET |

All other 81 criterion-variant pairs agreed. Disagreements re-evaluated: 9. Final verdicts differing from Pass 1: 5; from Pass 2: 4.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate points won (diff points where it is named winner or co-winner) |
|---------|---------------|--------------|-----------------|------------------------------|
| Variant 1 (sonnet:analyzer) | 0.368 | 0.350 | **0.718** | 2 (C-003, C-006; plus N-001 outside the denominator) |
| Variant 2 (haiku:qa) | 0.488 | 0.267 | **0.754** | 5 (C-001, C-002, C-009, X-001, A-002) |
| Variant 3 (opus:refactorer) | 0.404 | 0.450 | **0.854** | 13 (all except C-009, and A-001, which was a shared QUALIFY) |

**Margin**: 0.100 (10.0 points) between Variant 3 and Variant 2, above the 5% threshold
**Tiebreaker applied**: No

## Selected Base: Variant 3 (reviewer-3 card, opus:refactorer)

### Selection Rationale
Highest combined score (0.854) with a 10-point margin. It is the only card that found the C-005 pointer break (confirmed by all three advocates), it already grades every finding in the Blocking / Medium / Note scheme the merged card needs, and it scored 5/5 on correctness. Its lower requirement-coverage metric is a breadth-of-mention effect; Variant 2's 14/14 mostly comes from its checked list and an audit-artifact note.

### Strengths to Preserve from Base
1. Finding 1 (C-005) with contract :43 / :46 and plan:28 / :38 evidence, graded Blocking (Decision).
2. Finding 2 (C-002) target lines plan:37, :47, :50, graded Blocking (Missing).
3. Notes 4, 5 (C-004, C-007) and the 10-item checked list.
4. Verdict line with counts per grade; the "No commands or tests were run" caveat.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 2 (card :10): the full list of four unpinned behaviours, replacing Variant 3's "ideally" wording.
2. From Variant 1 (card :12): Task 5 citations already stale before any edit (`:59` vs :61, `:45` vs :46); re-read, do not shift.
3. From Variant 1 Round 2 (debate): N-001, plan:38 freezes the private-index sub-bullet that plan:28 edits (Medium).
4. From Variant 2 (card :14), narrowed by debate: INF-008 citation slip, as a note on the audit artifact, not the plan.
5. From the invariant probe: INV-001 (plan:38 must also keep the private-index sub-bullet last), INV-002 (change "five" at plan:47, :50), INV-003 (quote new clauses verbatim in plan:30-32 and :37).
6. From A-001 debate: full unique clauses, since "Orca calls" (contract :5) and "is a hint" (:149) already occur.
