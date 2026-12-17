# Base Selection

Assessor: the orchestrator (sonnet class, a class different from both debaters). Limitation: the dual pass was run by one assessor, so it checks consistency, not independence.

## Quantitative Scoring (50% weight)

Source requirements for this comparison: the seven consensus defect points C-001 to C-007 of the debate.

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|--------|--------|-----------|-----------|-------------|
| Requirement coverage (RC) | 0.30 | 0.29 | 0.86 | V1 lists C-001, C-002 (2 of 7); V2 lists C-003 to C-007 and confirms C-001 in its brief items (6 of 7) |
| Internal consistency (IC) | 0.25 | 1.00 | 0.93 | V2 has one contradiction: PASS verdict next to a confirmed unpassable check (X-001); about 15 claims |
| Specificity ratio (SR) | 0.15 | 0.95 | 0.95 | Both cite file:line and quotes throughout |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 | All internal references resolve |
| Section coverage (SC) | 0.15 | 0.83 | 1.00 | V1 has 5 sections, V2 has 6 (adds Coverage audit) |
| quant_score | | 0.754 | 0.933 | 0.087+0.250+0.143+0.150+0.125 and 0.258+0.233+0.143+0.150+0.150 |

## Qualitative Scoring (50% weight): additive binary rubric (30 criteria, CEV)

Criteria met per dimension (each MET needs a cited piece of evidence in the card):

| Dimension | Variant 1 | Variant 2 | Evidence for the difference |
|-----------|-----------|-----------|-----------------------------|
| Completeness (5) | 2 | 5 | V1 has no coverage audit, no C2 and no dependency finding; V2 audits coverage, edge cases, dependencies and out-of-scope files |
| Correctness (5) | 5 | 4 | V2's PASS contradicts its confirmed C1 (criterion "no internal contradictions" NOT MET) |
| Structure (5) | 4 | 4 | Both lack a navigation aid |
| Clarity (5) | 4 | 3 | V1 gives a fix direction per finding; V2 gives none; both use an undefined tag ("Decision", "consumer-unknown") |
| Risk coverage (5) | 1 | 2 | V1 gives a fix direction for two findings; V2 lists five risks with consequences and a failure mode (F3) but no mitigation |
| Invariant and edge-case coverage (5) | 3 | 4 | V1: shared-fixture state, empty-set check, guard; V2 adds the dev-copy state and count checks |
| Total | 19 | 22 | qual_score 0.633 and 0.733 |

### Edge Case Floor Check

Both variants score at least 1 of 5 on Invariant and Edge Case Coverage (3 and 4): both eligible as base.

## Position-Bias Mitigation

- Pass 1 (input order V1, V2) and Pass 2 (reverse order V2, V1) gave the same tallies in every dimension; disagreements found: 0; verdicts changed: 0.
- Limitation: the same assessor ran both passes.

## Combined Scoring

| Variant | 0.50 x quant | 0.50 x qual | Final |
|---------|--------------|-------------|-------|
| Variant 1 | 0.377 | 0.317 | 0.694 |
| Variant 2 | 0.467 | 0.367 | 0.833 |

Margin 13.9%, above the 5% tiebreaker trigger: no tiebreaker applied.

## Selected Base: Variant 2 (reviewer 2 card, qa lens, opus slot)

### Selection rationale
Higher coverage (0.86 vs 0.29 requirement coverage), a coverage audit, and five verified findings. Its verdict is wrong, which the debate settled.

### Strengths to preserve
- All five Variant 2 findings and the coverage audit with the 40-file mapping.
- The "Checked with no defect" list with line references.

### Strengths to incorporate from Variant 1
- F1 (Task 3 acceptance check) as a graded Blocking finding.
- F2 (Task 11 count wording), at the grade Medium settled in Round 2.
- The FAIL verdict and the refutations of C3 and C4.
