# Coverage map (UC-1, Step 1B.0)

Pass 1 (ID_REGEX `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b` over source.md): 0 matches. parsed_count = 0.

Pass 2 (inferred rows, each with a verbatim quote and citation):

| id | quote | citation | matched task |
|---|---|---|---|
| INF-001 | "Add a --verbose flag to the superclaude doctor CLI command that prints each health check name before its result" | source.md:1 | Task 1 (content-word containment above 0.6) |
| INF-002 | "with one test" | source.md:1 | Task 2 (the task text contains "one test") |

inferred_count = 2 > parsed_count = 0, so `coverage_degraded: parsed-sparse`.
coverage_pct (parsed only) = null (0 parsed rows). coverage_pct_union = 1.0. unmapped_requirements_union = []. S_dev_density = 0.
