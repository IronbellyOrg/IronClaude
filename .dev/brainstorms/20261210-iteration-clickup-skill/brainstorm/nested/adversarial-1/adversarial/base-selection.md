Status: complete

# Base Selection

## Quantitative Scoring (50% weight)

Deterministic script `scoring/quant.py` (run twice, identical output; `scoring/quant.md`, `scoring/quant.json`). RC is topic coverage of the owner's eight questions, fixed decisions and constraints (43 topics; the regexes are coarse, so RC saturates for the best-covering variants and the qualitative layer and the debate carry the discrimination). IC counts the rows of diff-analysis.md where a variant's own statement is contradicted by a file or by itself. SR is concrete over concrete plus vague statements. DC is the share of internal section references that resolve. SC is H2 sections over the maximum.

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.0000 | 0.9302 | 0.9767 |
| internal_consistency | 0.25 | 0.9844 | 0.9873 | 1.0000 |
| specificity_ratio | 0.15 | 1.0000 | 1.0000 | 0.9600 |
| dependency_completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| section_coverage | 0.15 | 1.0000 | 1.0000 | 0.9333 |
| **quant_score** | | **0.9961** | **0.9759** | **0.9770** |

## Qualitative Scoring (50% weight), Additive Binary Rubric

Thirty criteria in six dimensions, Claim-Evidence-Verdict for each of the 90 verdicts. The full CEV tables, with the evidence for every verdict, are in `scoring/scoring-pass-1.md` (order A, B, C) and `scoring/scoring-pass-2.md` (order C, B, A); the dimension subtotals and the final verdicts after the position-bias step are below.

| Dimension (5 criteria) | A | B | C |
|---|---|---|---|
| Completeness | 5 | 4 | 5 |
| Correctness | 3 | 2 | 3 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 3 |
| Risk Coverage | 4 | 4 | 4 |
| Invariant and Edge Case Coverage | 4 | 5 | 5 |
| **Total (of 30)** | **25** | **24** | **25** |

### Edge Case Floor Check

Rule: a variant below 1/5 on Invariant and Edge Case Coverage is ineligible as base.

| Variant | Edge-case score | Eligible |
|---|---|---|
| A | 4/5 | yes |
| B | 5/5 | yes |
| C | 5/5 | yes |

## Position-Bias Mitigation

Pass 1 evaluated in input order (A, B, C); pass 2 in reverse (C, B, A), by independent agents. Pass 1 totals: A=26, B=24, C=25. Pass 2 totals: A=24, B=26, C=26. Disagreements found: 5 of 90 criterion-variant pairs. Verdicts changed by re-evaluation (neither pass's verdict kept): 0.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |
|---|---|---|---|---|---|---|
| C1 | B | NOT MET | MET | no | NOT MET | Pass 1 is right: variant-brief section 5 and the owner's brief item 3 ask for an outcome for each story in the new plan and each story of the previous plan; variant 2 section 5 judges only the 14 ClickUp-tracked stories and leaves new-plan stories without an outcome (diff-analysis X-004) |
| E3 | A | MET | NOT MET | no | MET | Pass 1 is right on what E3 measures: variant 1 covers guard conditions widely (config refusal of unknown keys and token-shaped values in section 11, parent must be verified in section 4, the bare 552 guard in section 5, the per-step write allow-list in section 10); the one residual gap pass 2 names (fresh state root treated as no mapping) is the invariant gate finding INV-001 and is carried there and in the refactoring plan, not counted twice |
| E5 | A | MET | NOT MET | no | NOT MET | Pass 2 is right: variant 1 binds changes.json, whose closing comment must link a new task that exists only after step S6 (section 3 line 140, section 5 lines 269 and 281), while section 7 line 344 says nothing after the preview rewrites a bound file; and only a per-run run.lock exists (section 2 line 98) while journal.jsonl is shared by every run of an iteration (line 80), so two runs of one iteration are not covered |
| K3 | B | NOT MET | MET | no | NOT MET | Pass 1 is right: variant 2 names the stages Step (verb) 0 to 11 in section 3, yet the --nested flag in section 1 says waves 0 to 6 and section 9 says steps 0 to 7 only, and wave is on its own banned jargon list (section 3 line 121); one stage range carries two words and two numbers |
| K3 | C | NOT MET | MET | no | NOT MET | Pass 1 is right: variant 3 uses hand-made in section 6 and manual in the approval line approved manual (line 359), manual-approved (line 345) and named manual task permissions (line 148); the append-only record is operations.jsonl (line 112), the journal (14 uses) and the ledger (8 uses) |
| (85 other pairs) | | | | yes | agreed verdict | none needed |

## Combined Scoring

| | A | B | C |
|---|---|---|---|
| quant_score x 0.50 | 0.4980 | 0.4879 | 0.4885 |
| qual_score (met/30) x 0.50 | 0.4167 (25/30) | 0.4000 (24/30) | 0.4167 (25/30) |
| **variant_score** | **0.9147** | **0.8879** | **0.9052** |

Ranking: A > C > B. Margin between first and second: 0.95 points (inside the 5 percent tiebreaker band).
Tiebreaker applied: Yes (level 1, debate performance: A won 23 points, C won 22). Points won in the debate (round 2 tally, winner by majority): A 23, B 16, C 22, no variant 6, shared-assumption answers 6.

## Selected Base: Variant A (V1, opus:architect)

### Selection rationale

Variant A (V1, opus:architect) has the highest combined score (0.9147; the others: Variant B (V2, sonnet:analyzer) 0.8879, Variant C (V3, haiku:backend) 0.9052) and wins the tiebreaker (the margin to Variant C is inside the 5 percent band; level 1, debate performance: A won 23 points, C won 22). The debate gave its position the most points (23 of 73 won against 16 for B, 22 for C), but the debate was a mixture: the final design is a merge, not a copy of one variant.

### Strengths to preserve from the base

- The structure and sections of the base (Variant A (V1, opus:architect)) as the skeleton of the merged design (see `diff-analysis.md` structural rows S-001 to S-010 and the round 2 winners).

### Strengths to incorporate from non-base variants (from the round 2 per-point winners; each is a planned change in the refactoring plan)

- From Variant B (V2, sonnet:analyzer) (16 points): S-001, S-008, C-004, C-005, C-019, C-020, C-021, C-023, C-024, C-027, C-035, C-043, C-044, X-002, X-003, X-011
- From Variant C (V3, haiku:backend) (22 points): S-007, S-010, C-001, C-002, C-007, C-009, C-010, C-013, C-014, C-015, C-017, C-032, C-038, C-040, C-041, X-001, X-004, X-005, X-007, X-008, X-010, X-012
- Points where no variant is right or the point is not a contest (the merge must state a rule for each, see invariant INV-037): S-005, C-003, C-006, C-028, C-045, X-009
- Additions the invariant probe requires of the merge: see `invariant-probe.md` (INV-001, the one HIGH finding, is mandatory; the MEDIUM findings are to be taken where they change a rule).
