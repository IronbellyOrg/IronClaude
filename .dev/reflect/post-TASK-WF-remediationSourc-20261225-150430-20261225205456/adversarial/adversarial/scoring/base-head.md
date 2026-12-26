# Base Selection Report

Candidates in input order: variant-1 (reviewer 1, analyzer), variant-2 (reviewer 2, qa), variant-3 (reviewer 3, refactorer). `candidate-inputs.json` was written before any evaluation.

## Quantitative Scoring (50% weight)

The cards are audit reports, so "requirements" are the ten audit obligations: an own audit of each task T1 to T7 (7), a class for the unmapped hunk (1), a check of the owner's hard limit (1), a review of the saved verification logs (1). An obligation counts only when the card audited it itself (the advocates conceded in Round 2 which task verdicts were not audits).

| Metric | Weight | variant-1 | variant-2 | variant-3 |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 0.60 (T4, T5, T6, hunk, hard limit, logs: 6 of 10) | 0.40 (T1, T2, T3, logs: 4 of 10) | 0.40 (T7, hunk, hard limit, logs: 4 of 10) |
| internal_consistency | 0.25 | 0.95 (1 of about 20 claims: "success" beside "outside my slice") | 0.87 (2 of about 15: "Blocking (Missing)" beside "severity: MEDIUM"; "partial" for tasks with no verdict) | 1.00 (no claim contradicts another inside the card) |
| specificity_ratio | 0.15 | 0.90 | 0.85 | 0.95 |
| dependency_completeness | 0.15 | 1.00 (the `artifacts/` alias is defined; all finding IDs resolve) | 1.00 | 1.00 |
| section_coverage | 0.15 | 0.89 (8 of 9 section kinds) | 1.00 (9 of 9) | 0.78 (7 of 9) |

The weighted quantitative totals appear only in the validated block below. The ratios for specificity are estimates by the orchestrator from a read of each card, not a mechanical count.

