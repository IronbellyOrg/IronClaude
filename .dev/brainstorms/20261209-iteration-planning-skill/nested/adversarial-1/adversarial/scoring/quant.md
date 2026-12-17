# Quantitative scoring (50% weight), deterministic

| Metric | Weight | Variant A (V1 opus architect) | Variant B (V2 sonnet analyzer) | Variant C (V3 haiku backend) |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.0000 | 1.0000 | 1.0000 |
| internal_consistency | 0.25 | 0.9972 | 0.9842 | 0.9716 |
| specificity_ratio | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| dependency_completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| section_coverage | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| **quant_score** | | **0.9993** | **0.9960** | **0.9929** |

## Detail

- A: RC 85/85 topics matched (missing: none); IC 1 contradictions over 363 claim words: ['X-023 four waits against the wave 4 review-cap wait']; SR concrete 177 vs vague 0; DC resolved 13/13 section references; SC 13 H2 sections (max 13); 125968 bytes.
- B: RC 85/85 topics matched (missing: none); IC 5 contradictions over 316 claim words: ['X-001 relations before buckets', 'X-015 timed ladder without monitor tool', 'X-018 questions.tsv two writers', 'X-019 overrides.tsv two writers', 'X-020 result block last against DECISION NEEDED last']; SR concrete 293 vs vague 0; DC resolved 12/12 section references; SC 13 H2 sections (max 13); 122598 bytes.
- C: RC 85/85 topics matched (missing: none); IC 4 contradictions over 141 claim words: ['X-001 cross-issue before buckets', 'X-015 timed ladder without monitor tool', 'X-021 fixed time zone in a team-agnostic skill', 'X-022 bucket judgment with no template']; SR concrete 103 vs vague 0; DC resolved 4/4 section references; SC 13 H2 sections (max 13); 52710 bytes.
