# Coverage matrix (UC-1, Pass 2 only; deterministic containment rule)

Source has zero labeled requirement IDs (Pass 1 parsed_count=0); all rows are inferred. Items matched against: Constraints, Task 1, Task 2 (constraints included because the plan places requirements there).

| id | source | quote (verbatim, source.md line 1) | citation | matched item | ratio |
|---|---|---|---|---|---|
| INF-001 | inferred | Resolve the in-progress origin/master merge on ironbelly/issue-1223 in this checkout only. | source.md:1 | none | 0.2857 |
| INF-002 | inferred | Replace direct sync PR 1223 later with an ordinary feature PR into integration, never merge either PR. | source.md:1 | Constraints | 0.75 |
| INF-003 | inferred | Inspect actual git index stages and three-way histories before resolving. | source.md:1 | Task 1 | 0.875 |
| INF-004 | inferred | Preserve integration's eligibility, commit-boundary disclosure, standing-order reviewed-plan implementation route and every later integration change; preserve production-only exact-scope chat/dashboard confirmation definition, timing and non-approval of coordinator words. | source.md:1 | Task 1 | 0.619 |
| INF-005 | inferred | Combine compatible clauses, never take an entire side. | source.md:1 | none | 0.1667 |
| INF-006 | inferred | Inspect auto-merges in HOW-WE-WORK source/plugin, implement SKILL source/plugin, ledger source/plugin, architecture reference and tests; only edit where necessary to preserve both intended behaviors. | source.md:1 | none | 0.3333 |
| INF-007 | inferred | Imported production historical task/review evidence stays unchanged. | source.md:1 | none | 0.5714 |
| INF-008 | inferred | Minimal regression checks in existing tests for both combined clauses. | source.md:1 | none | 0.5714 |
| INF-009 | inferred | Validate targeted confirmation/worker/implement/lifecycle tests, make sync-dev then make verify-sync, full release-local checks make test, make lint, make verify-deps, make lint-architecture, uv build. | source.md:1 | Task 2 | 0.6875 |
| INF-010 | inferred | Do not run shared installs/update.sh, live deployment, tag or release checks; record them as not run/inapplicable. | source.md:1 | none | 0.5 |
| INF-011 | inferred | Keep evidence under package artifacts, stage .dev/tasks, never stage generated .claude files. | source.md:1 | none | 0.5556 |
| INF-012 | inferred | No rebase, force push, protected-branch push, coordinator worktree access, Orca calls or run binding, speculative cleanup. | source.md:1 | Constraints | 0.6154 |
| INF-013 | inferred | Owner authorizes executing this scoped merge-resolution plan after its review passes. | source.md:1 | none | 0.25 |
| INF-014 | inferred | Commit/push/PR are separately authorized top-level operations after implementation and independent review, not plan task mutations. | source.md:1 | none | 0.3636 |
| INF-015 | inferred | The top-level job commits the merge with required attribution, pushes only ironbelly/issue-1223 and opens the replacement ordinary PR through /sc:pr-submit --monitor 3, then stops without merging or closing 1223. | source.md:1 | none | 0.5455 |

parsed_count: 0
inferred_count: 15
coverage_pct: null (parsed_total 0)
coverage_pct_union: 0.3333
unmapped_requirements_union: ['INF-001', 'INF-005', 'INF-006', 'INF-007', 'INF-008', 'INF-010', 'INF-011', 'INF-013', 'INF-014', 'INF-015']
coverage_degraded: parsed-sparse (inferred_count > parsed_count; Tier-1 stop forbidden, Tier 2 forced)

Note: S_dev_density = unmapped_union/total_union (UC-1 numerator also adds missing implementations, none applicable).
