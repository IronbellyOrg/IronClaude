# Base Selection

Variants: V1 (reviewer 1, analyzer, sonnet), V2 (reviewer 2, qa, haiku), V3 (reviewer 3, refactorer, opus). Source requirements for RC: the 10 finding topics of diff-analysis.md (C-001 to C-007, U-001, U-002, U-004).

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 | Computation |
|--------|--------|----|----|----|-------------|
| RC requirement coverage | 0.30 | 0.50 | 0.40 | 0.90 | topics covered / 10 (V1: C-001, 002, 003, 004, 007; V2: C-001, 002, 003, 006; V3: all but C-007) |
| IC internal consistency | 0.25 | 1.00 | 0.92 | 0.95 | V2's Drift labels and MEDIUM table contradict its Blocking headings (1 of ~12 claims); V3 cites the installed `SKILL.md:18` for `--commit-tasks`, true only in the repo copy |
| SR specificity | 0.15 | 0.95 | 0.90 | 0.95 | file:line evidence per finding |
| DC dependency completeness | 0.15 | 0.95 | 0.90 | 0.93 | V1 cites section 7.1 as `:631-642` (table ends at 643); V3's one cross-copy citation |
| SC section coverage | 0.15 | 0.75 | 1.00 | 0.50 | H2 sections: V1 3, V2 4, V3 2; max 4 |
| **quant_score** | | **0.80** | **0.77** | **0.86** | |

## Qualitative Scoring (50% weight) — Additive Binary Rubric (30 criteria, CEV)

Dimension subtotals (each MET needs a citation from the variant; no evidence defaults to NOT MET).

| Dimension (5 criteria each) | V1 | V2 | V3 | Evidence (strongest MET per variant) |
|---|---|---|---|---|
| Completeness | 3 | 3 | 4 | V3 covers the test searches and the narrower rule; V2 misses both; V1 misses the searches |
| Correctness | 4 | 3 | 4 | V2: severity table contradicts headings (NOT MET for criterion 4); V1 range `:642`; V3 cross-copy citation |
| Structure | 4 | 4 | 4 | all give a verdict, graded findings, evidence |
| Clarity | 4 | 4 | 4 | each finding names the correction |
| Risk Coverage | 4 | 2 | 5 | V3 names the failing action per finding; V2 gives no failure mode for F2/F4 |
| Invariant & Edge Case Coverage | 2 | 1 | 3 | V3: `.pyc`/`.json` non-test paths, glob-read tests; V1: UNVERIFIED qualifier; V2: none beyond the picker id |
| **Total / 30** | **21** | **17** | **24** | |
| **qual_score** | **0.70** | **0.57** | **0.80** | |

Position-bias mitigation (degraded): the orchestrator scored the dimension subtotals once in input order (V1, V2, V3) and re-read them once in reverse order (V3, V2, V1) while checking each MET against its citation; no independent evaluator ran a second pass and no per-criterion disagreement log was kept. The ranking margin (8 points) is larger than any single-criterion swing here (one criterion is 1/30 of qual_score, 1.7 points of the final score), so the base choice does not depend on this limitation.

Edge Case Floor Check: all three variants score at least 1/5 on Invariant & Edge Case Coverage, so all are eligible.

## Combined Scoring

| Variant | quant (0.5) | qual (0.5) | Final |
|---------|-------------|------------|-------|
| V1 | 0.40 | 0.35 | 0.75 |
| V2 | 0.385 | 0.285 | 0.67 |
| V3 | 0.43 | 0.40 | **0.83** |

Margin V3 over V1: 8 points (above the 5% tiebreaker band): no tiebreaker.

## Selected Base: Variant 3 (opus:refactorer)

- **Rationale:** widest coverage (9 of 10 topics), the only card with the test-search findings and the false `claude-gw-tier3` example, and the strongest evidence per finding.
- **Strengths to preserve:** F1 (picker id plus the false example), F2 (exact counts), F3 (enforces vs true today), F4 and F5 (test search defects), F8 and F9 notes, the "checked and found sound" section.
- **Strengths to incorporate from non-base variants:** V1 F5 (Task 5 qualifiers, Medium), V1 F3 and V3 F6 (Task 4 wording must list every value the test allows), V2 F2 (the count check must compare named agents, not totals), V1 F4 and V2 F3 (the commit gap is real, but the remedy differs: see refactor-plan.md).
- **Weaknesses of the base to fix:** F7 asks for a commit step (invalid: INV-001, INV-002); F4 and F5 confidence should rise (verified); F3 bundles two severities (Task 1 Blocking, Task 4 Medium).
