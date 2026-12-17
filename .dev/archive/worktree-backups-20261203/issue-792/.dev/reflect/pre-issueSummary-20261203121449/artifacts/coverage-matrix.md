# Coverage matrix (UC-1, Pass 2 inferred rows; Pass 1 found 0 labeled IDs)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/TASK-WF-issueSummary-20261203-121235.md

| ID | source | Quote (spec) | Spec cite | Plan task(s) | Match |
|---|---|---|---|---|---|
| INF-001 | inferred | "Add validity checks to the sweep's existing contract reader and show invalid contracts in its existing report without stopping the sweep." | source.md:12 | T1, T2, T3 | covered |
| INF-002 | inferred | "Check presence of the seven owner-listed WC-4 keys" | source.md:12 | T1, T2 | covered |
| INF-003 | inferred | "the four worker_status words" | source.md:12 | T2 | covered |
| INF-004 | inferred | "a nonempty blocked_question when blocked" | source.md:12 | T2 | covered |
| INF-005 | inferred | "agreement with the WC-5 Orca outcome mapping" | source.md:12 | T2 | covered |
| INF-006 | inferred | "One table test must accept a good contract and flag every specified failure." | source.md:12 | T4 | covered |
| INF-007 | inferred | "Do not add a module, worker_done receiver, duplicate-finish/identity-quarantine checks, or PR/branch/regression fields." | source.md:12 | Constraints | covered |
| INF-008 | inferred | "Preserve the difference between an unread contract and a parsed invalid one." | source.md:14 | T1, T3 | covered |
| INF-009 | inferred | "The seven-key presence rule does not require every conditional value to be nonempty." | source.md:14 | T1, T2, T4 | covered |
| INF-010 | inferred | "account for that exception and unavailable outcome evidence rather than comparing the two words for equality." | source.md:14 | T2, T4 | covered |
| INF-011 | inferred | "Keep YAML, path, size, stable-read and project-scope safeguards." | source.md:18 | Constraints, T1 | covered |
| INF-012 | inferred | "Any small evidence addition must retain compatibility with existing record construction." | source.md:19 | T1 | covered |
| INF-013 | inferred | "evaluate outcome agreement in this existing flow" | source.md:20 | T2 | covered |
| INF-014 | inferred | "Make invalidity visible in existing output, distinct from the no-contract-read group added by #1036; no new owner-maintained file." | source.md:21 | T3 | covered |
| INF-015 | inferred | "Existing seams for the validity matrix, visible evidence and unchanged valid classifications." | source.md:23 | T1, T3, T4 | covered |
| INF-016 | inferred | "Contract preservation is separate; coordinate the read location when a worktree has gone without taking on preservation here." | source.md:24 | Constraints | covered |

coverage_pct (parsed-only): null (0 parsed rows)
coverage_pct_union: 16/16 = 1.00
unmapped_requirements_union: []
parsed_count: 0, inferred_count: 16 -> coverage_degraded: parsed-sparse (Step 1B.2b): T1 stop forbidden, route to Tier 2.
Line numbers above are from the `source.md` copy of issue-summary.md (same line numbers as the original; INF-011..INF-016 cite the cheatsheet table rows, re-read at Wave 5).
