# Base Selection Report

## Quantitative Scoring (50% weight)

Computed from the variant texts only, by the rules of `refs/scoring-protocol.md` as given in the skill. Requirement source: the ids R-1 to R-10 of `source.md`. A requirement counts as covered when the variant names its R-id, its brief finding id (F-1 to F-6, N-1, N-2), or the task that carries it with an assessment.

| Metric | Weight | Variant 1 (analyzer, sonnet class) | Variant 2 (qa, haiku class) |
|--------|--------|------------------------------------|-----------------------------|
| requirement_coverage | 0.30 | 0.80 (8 of 10: R-1, R-2, R-3, R-4, R-5, R-6, R-7, R-9; no word on R-8, F-6 recorded only, or R-10, the result file's contents) | 1.00 (10 of 10: the task table maps every task to its finding ids, and the adherence summary says "All ten numbered requirements have corresponding planned work") |
| internal_consistency | 0.25 | 1.00 (18 scorable claims, 0 contradictions) | 0.96 (24 scorable claims, 1 contradiction: F1 is "Drift" in the table and the adherence summary but `unpassable-check` in the block; X-003) |
| specificity_ratio | 0.15 | 0.95 (19 concrete, 1 vague: "Everything else I checked holds up") | 0.79 (19 concrete, 5 vague: three task rows say a check "can verify the changes" without naming it, "The required work is present", "All existing edit targets ... were located and read") |
| dependency_completeness | 0.15 | 1.00 (5 of 5: table rows F1 to F5 match the block) | 1.00 (3 of 3: F1, F2 match the block; "See the blocking finding below" resolves) |
| section_coverage | 0.15 | 0.40 (2 H2 sections of a maximum 5) | 1.00 (5 H2 sections) |
| **quant_score** | | **0.843** (0.240 + 0.250 + 0.143 + 0.150 + 0.060) | **0.958** (0.300 + 0.240 + 0.119 + 0.150 + 0.150) |

## Qualitative Scoring (50% weight): Additive Binary Rubric
{{RF_PLACEHOLDER:qualitative}}

## Position-Bias Mitigation
{{RF_PLACEHOLDER:position bias}}

## Combined Scoring
{{RF_PLACEHOLDER:combined}}

## Selected Base
{{RF_PLACEHOLDER:selected base}}
