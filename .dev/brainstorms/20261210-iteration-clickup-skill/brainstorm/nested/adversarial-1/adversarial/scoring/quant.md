# Quantitative scoring (50% weight), deterministic

| Metric | Weight | Variant A (V1 opus architect) | Variant B (V2 sonnet analyzer) | Variant C (V3 haiku backend) |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.0000 | 0.9302 | 0.9767 |
| internal_consistency | 0.25 | 0.9844 | 0.9873 | 1.0000 |
| specificity_ratio | 0.15 | 1.0000 | 1.0000 | 0.9600 |
| dependency_completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| section_coverage | 0.15 | 1.0000 | 1.0000 | 0.9333 |
| **quant_score** | | **0.9961** | **0.9759** | **0.9770** |

## Detail

- A: RC 43/43 topics matched (missing: none); IC 4 contradictions over 256 claim words: ['X-008 stale reading of the planning design', 'X-010 nested call paragraph matches neither current line', 'X-011 22 carried versus 6 in stories.json', 'X-012 imports one cross-skill file and refuses another']; SR concrete 142 vs vague 0; DC resolved 12/12 section references; SC 15 H2 sections (max 15); 89371 bytes.
- B: RC 40/43 topics matched (missing: ["decision: push needs the owner's explicit approval", 'constraint: planning skill writes nothing to ClickUp', 'constraint: installed paths not src/superclaude']); IC 3 contradictions over 236 claim words: ['X-004 reviews only tracked stories, against the brief', 'X-007 429 retry rule inconsistent inside the variant', 'X-008 stale reading of the planning design']; SR concrete 95 vs vague 0; DC resolved 13/13 section references; SC 15 H2 sections (max 15); 87097 bytes.
- C: RC 42/43 topics matched (missing: ['constraint: planning skill writes nothing to ClickUp']); IC 0 contradictions over 197 claim words: []; SR concrete 24 vs vague 1; DC resolved 4/4 section references; SC 14 H2 sections (max 15); 67796 bytes.
