# Base Selection: three specifications for issue 1099 (worktree and project progress bars)

## Metadata

- Candidates (input order): `opus:architect` (variant 1), `sonnet:analyzer` (variant 2), `haiku:backend` (variant 3).
- Source: `.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/seed-brief.md`.
- Inputs to this step: the three variants, `diff-analysis.md`, the Round 1 and Round 2 debate files, `invariant-probe.md`, `quant-scores.json`, `scoring-pass1.json`, `scoring-pass2.json`, `reconcile-output.json`, `scoring-record.json`, `candidate-inputs.json`.
- Debate result entering this step: convergence 1.0000 on 73 points after Round 2 (51 unanimous, 22 majority); every taxonomy level covered (L1 10 of 10, L2 27 of 27, L3 36 of 36).
- Invariant gate: Round 2.5 found 3 HIGH and 7 MEDIUM unaddressed items. They do not change the ranking below; they are carried into the refactor plan (`refactor-plan.md`).

## Quantitative Scoring (50% weight)

Computed by script (`/tmp/ic-1099-quant.py`, raw counts in `quant-scores.json` and `quant-scores.log`).

| Metric | Weight | opus:architect | sonnet:analyzer | haiku:backend |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.636364 | 0.727273 | 0.727273 |
| IC internal consistency | 0.25 | 0.993007 | 0.989071 | 0.981308 |
| SR specificity ratio | 0.15 | 1.000000 | 1.000000 | 1.000000 |
| DC dependency completeness | 0.15 | 1.000000 | 1.000000 | 1.000000 |
| SC section coverage | 0.15 | 1.000000 | 1.000000 | 1.000000 |
| quant_score | | 0.889161 | 0.915450 | 0.913509 |

Limits of this layer, stated so nobody reads more into it than it holds:

- RC: all three variants name all six requirement ids (ids-only RC is 1.0 for each). The gap comes from five criteria in the seed brief that have no ids and were matched by three-word phrases, so it measures wording overlap, not coverage.
- SR: no word from the vague list appears in any variant, so the formula gives 1.0 for all three; the alternative share of concrete statements (0.76, 0.73, 0.39) is in the JSON and is not used.
- DC: the haiku variant has no identifiable internal references, so its 1.0 is vacuous. SC: each variant has 10 H2 sections.

## Qualitative Scoring (50% weight) and Position-Bias Mitigation

The two evaluation passes ran as separate agents in opposite order (pass 1: opus, sonnet, haiku; pass 2: haiku, sonnet, opus). Both passes hold all 30 criterion ids for every candidate. The per-criterion tables, the six dimension subtotals, the /30 totals and the eligibility check are in the validated block below and are not repeated here.

| Candidate | Pass 1 MET | Pass 2 MET | Disagreements |
|---|---|---|---|
| opus:architect | 29 | 27 | 2 (RISK-1, RISK-2) |
| sonnet:analyzer | 26 | 26 | 2 (CLR-1, RISK-1) |
| haiku:backend | 26 | 27 | 3 (CORR-4, STR-2, CLR-1) |

Reconciliation of the 7 disagreements (a separate agent re-evaluated each pair with both passes' evidence, opened the variant text, and its verdict is final): opus RISK-1 MET, opus RISK-2 NOT MET, sonnet CLR-1 NOT MET, sonnet RISK-1 MET, haiku CORR-4 NOT MET, haiku STR-2 MET, haiku CLR-1 MET. Verdicts changed from at least one pass: 7 of 7 (by construction, a disagreement has one pass overruled). This mitigates position bias; it does not establish that the quoted evidence is factually right.

