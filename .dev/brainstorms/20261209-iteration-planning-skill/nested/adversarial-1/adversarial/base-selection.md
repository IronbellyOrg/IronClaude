Status: complete

# Base Selection

## Quantitative Scoring (50% weight)

Deterministic script `scoring/quant.py` (run twice, identical output; `scoring/quant.md`, `scoring/quant.json`). RC is topic coverage of the seed brief's success criteria, constraints, 12 open questions, 34 gaps and 13 contradictions. All three variants match every topic, so RC saturates at 1.0 and does not separate them (the topic regexes are coarse; the qualitative layer and the debate carry the discrimination). IC counts the contradictions listed in diff-analysis.md (X-001, X-015, X-018 to X-023) against claim words. SR is 1.0 for all three (no hedged wording found). DC and SC are 1.0 (every internal section reference resolves; every variant has 13 sections).

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.0000 | 1.0000 | 1.0000 |
| internal_consistency | 0.25 | 0.9972 | 0.9842 | 0.9716 |
| specificity_ratio | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| dependency_completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| section_coverage | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| **quant_score** | | **0.9993** | **0.9960** | **0.9929** |

## Qualitative Scoring (50% weight), Additive Binary Rubric

Thirty criteria in six dimensions, Claim-Evidence-Verdict for each of the 90 verdicts. The full CEV tables, with the evidence for every verdict, are in `scoring/scoring-pass-1.md` (order A, B, C) and `scoring/scoring-pass-2.md` (order C, B, A); the dimension subtotals and the final verdicts after the position-bias step are below.

| Dimension (5 criteria) | A | B | C |
|---|---|---|---|
| Completeness | 5 | 4 | 4 |
| Correctness | 3 | 2 | 2 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 2 |
| Risk Coverage | 4 | 4 | 4 |
| Invariant and Edge Case Coverage | 5 | 5 | 5 |
| **Total (of 30)** | **26** | **24** | **22** |

### Edge Case Floor Check

Rule: a variant below 1/5 on Invariant and Edge Case Coverage is ineligible as base.

| Variant | Edge-case score | Eligible |
|---|---|---|
| A | 5/5 | yes |
| B | 5/5 | yes |
| C | 5/5 | yes |

## Position-Bias Mitigation

Pass 1 evaluated in input order (A, B, C); pass 2 in reverse (C, B, A), by independent agents. Pass 1 totals: A=27, B=23, C=22. Pass 2 totals: A=26, B=25, C=23. Disagreements found: 4 of 90 criterion-variant pairs. Verdicts changed by re-evaluation (neither pass's verdict kept): 0.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |
|---|---|---|---|---|---|---|
| C1 | B | NOT MET | MET | no | NOT MET | Pass 1 is right: grep of variant 2 finds no statement that it follows IronClaude skill rules R1 to R24, which the seed constraint requires the design to state; pass 2 only shows single-rule citations |
| K1 | A | MET | NOT MET | no | NOT MET | Pass 2 is right: variant 1 s12 item 4 says the worktrees row ends 'For a person or a coordinator, never a worker'; HOW-WE-WORK.md line 305 ends 'For a person, never a worker' (checked) |
| L1 | B | NOT MET | MET | no | MET | Pass 2 is right on the whole: variant 2 uses no hedged wording and gives exact lines for gates and counts; the open phrase 'config problems that need a ruling' is one loose item, not a pattern |
| L2 | C | NOT MET | MET | no | NOT MET | Pass 1 is right: the field table is concrete, but the wave 'Ends when' cells and the test groups name no file, check or fixture, and the seed requires a checkable design |
| (86 other pairs) | | | | yes | agreed verdict | none needed |

## Combined Scoring

| | A | B | C |
|---|---|---|---|
| quant_score x 0.50 | 0.4997 | 0.4980 | 0.4965 |
| qual_score (met/30) x 0.50 | 0.4333 (26/30) | 0.4000 (24/30) | 0.3667 (22/30) |
| **variant_score** | **0.9330** | **0.8980** | **0.8631** |

Ranking: A > B > C. Margin between first and second: 3.50 points (inside the 5 percent tiebreaker band).
Tiebreaker applied: Yes (level 1, debate performance: A won 71 points, B won 41). Points won in the debate (round 2 tally, winner by majority): A 71, B 41, C 10, no variant 10, shared-assumption answers 5.

## Selected Base: Variant A (V1, opus:architect)

### Selection rationale

Variant A leads the combined score (0.9330 against 0.8980 for B and 0.8631 for C) and wins the tiebreaker on debate performance (71 of 137 points against 41 for B). Its structure is the only one the advocates of B and C accept as dependency-safe (themes before cross-issue analysis, X-001; one writer per run-folder file, X-018 and U-004; every wave's 'Ends when' a named check, C-050). It is the only variant that settles M26 by design (rule 12) and the one with the most gaps designed in; both other advocates conceded the skeleton and asked to take their additions into it.

### Strengths to preserve from the base

- Wave order and one-writer-per-file discipline; every 'Ends when' a named check; closed reason vocabularies; run-folder state outside every checkout; two files for the team (config) and the run (rulings).
- Config with no literal team, login, organization, repository or branch name; branch roles from the identity file; the 4 waits, 22-check `check map`, apply with read-before-write.

### Strengths to incorporate from non-base variants (from the round 2 per-point winners; each is a planned change in the refactoring plan)

- From Variant B (41 points): S-002, S-003, S-004, S-007, S-009, S-010, S-011, S-012, C-013, C-017, C-026, C-027, C-030, C-034, C-042, C-045, C-049, C-052, C-056, C-059, C-061, C-062, C-063, C-072, C-073, C-076, C-078, C-080, C-081, C-082, C-086, C-093, C-095, C-096, C-097, X-002, X-003, X-005, X-011, X-014, X-023
- From Variant C (10 points): C-012, C-023, C-040, C-046, C-053, C-054, C-069, C-070, X-004, X-009
- Points where no variant is right or the point is not a contest: C-009, C-064, C-066, C-083, C-084, C-085, C-087, C-089, C-091, C-094
- Additions the invariant probe requires of the merge (HIGH and MEDIUM UNADDRESSED findings): see `invariant-probe.md`, section 'Recommended additions to the merge'.
