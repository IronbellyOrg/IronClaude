# Coverage matrix (UC-1, Step 1B.0 two-pass; deterministic containment threshold 0.6)

parsed_count 0, inferred_count 6, matched 3, total 6. coverage_pct null (parsed-only), coverage_pct_union 0.5, S_dev_density 0.5 (3 unmapped of 6), coverage_degraded parsed-sparse.

| id | source | quote (verbatim) | citation | match_method | matched | ratio |
|---|---|---|---|---|---|---|
| INF-001 | inferred | edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row | source.md:1 | containment | Task 1 | 0.8889 |
| INF-002 | inferred | one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes | source.md:1 | containment | Task 2 | 0.9231 |
| INF-003 | inferred | add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py | source.md:1 | containment | Task 3 | 0.8333 |
| INF-004 | inferred | WC-7 and the launch guard stay unchanged. | source.md:1 | none | none | 0.4 |
| INF-005 | inferred | Follow .dev/issues/950/worker-design/design-addendum-answer4.md sections 3, 6.3, 6.4 and 7. | source.md:1 | none | none | 0.0 |
| INF-006 | inferred | Plan only: no code edit, no commit, no push. | source.md:1 | none | none | 0.2 |
