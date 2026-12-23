# Base Selection Report

Candidates (input order): Variant A = `variant-1-original` (reviewer 1, analyzer, haiku class, claude-gw-tier2); Variant B = `variant-2-original` (reviewer 2, qa, opus class, claude-gw-tier1a). Judge class: sonnet (claude-gw-tier1b), different from both debater classes. The two qualitative passes were run by two separate evaluator agents (pass 1 in input order, pass 2 in reverse order); the files are `scoring-pass-1.json` and `scoring-pass-2.json`.

## Quantitative Scoring (50% weight)

Computed by `quant.py` (deterministic, output `quant.json`). The "source requirements" for RC are the 12 Tier 1 findings F1..F12 that both reviewers were told to grade. Contradictions (IC) were counted by the orchestrator while reading both cards: none inside either card. SR counts backtick spans, `Task N` mentions and citation objects as concrete and the words in the vague list (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard) as vague. DC counts the finding-id references (R1-n, R2-n, Fn) that resolve to a defined id. SC counts top-level YAML keys.

| Metric | Weight | Variant A (variant-1-original) | Variant B (variant-2-original) |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 1.0 (12 of 12 Tier 1 findings answered) | 1.0 (12 of 12) |
| internal_consistency | 0.25 | 1.0 (0 contradictions in 23 claims) | 1.0 (0 contradictions in 24 claims) |
| specificity_ratio | 0.15 | 1.0 (97 concrete, 0 vague) | 1.0 (110 concrete, 0 vague) |
| dependency_completeness | 0.15 | 1.0 (23 of 23 references resolve) | 1.0 (29 of 29) |
| section_coverage | 0.15 | 0.875 (7 of max 8 top-level keys) | 1.0 (8 of 8) |
| **quant_score** | | **0.98125** | **1.0** |

