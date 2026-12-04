# T1 reflection card (UC-1, pre-execution)

mode: pre
spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md
codegraph: graph:absent (Grep/Read floor, normal evidence)
author: orchestrator inline (requirements-analyst fallback); self-reported confidence withheld on purpose

## Coverage (Step 1B.0 two-pass; Pass 1 parsed IDs = 0, Pass 2 inferred rows = 4)

| Row | Source | Quote (source.md:11) | Containment (best task, ratio) | Method |
|---|---|---|---|---|
| INF-001 | inferred | "Rewrite the owner runbook `docs/designs/issue-watcher-setup.md` so it describes the unified design as it actually runs, with the real captured steps, after the live test is finished." | Task 2, 0.5333 | none |
| INF-002 | inferred | "The rewrite must settle the contradiction between the manual gate in sections 14.1 and 14.2 and the automatic path in section 17" | Task 5, 0.8333 | containment |
| INF-003 | inferred | "a merged PR must be named in the live-test record." | Task 6, 0.4 | none |
| INF-004 | inferred | "U5, U9 and U11 still wait for the Orca restart, and three owner decisions are open." | Task 1, 0.4 | none |

Deterministic result: coverage_pct = null (parsed total 0), coverage_pct_union = 0.25 (1 of 4), unmapped_requirements_union = INF-001, INF-003, INF-004, S_dev_density = 0.75, coverage_degraded = parsed-sparse (inferred 4 > parsed 0). The containment rule is lexical: the plan says "pull request" where the source says "PR", puts U5/U9/U11 in the Constraints section (not inside a task), and uses "Update ... captured live-test results" for "describes the unified design ... real captured steps". Orchestrator's own reading is that all four rows are covered in substance (INF-001 by Tasks 2, 3, 5, 6; INF-003 by Task 8; INF-004 by the Constraints gates and Tasks 1 and 6); that reading is unverified and is what the reviewers must test.

## Orchestrator's own suspicions (to be confirmed or refuted, not trusted)

- Task 2 says "Keep section numbers stable" is a Constraint, yet Task 2 moves section 17 ahead of section 2; the two may conflict.
- Task 7 title says "five documents" while its body names seven files (two are check-only).
- Task 9 (pin test) is not asked for by the source; is it scope creep or a justified check for new logic?
- Task 4 is conditional on owner decision 2; a skipped task still has acceptance criteria.
- Tasks 6 to 9 are gated on the live test (U5, U9, U11); Task 7 and Task 8 depend on Task 6 only through a chain, check the Depends on lines are consistent with the "Constraints" gate text.
- The plan's Constraints name "line 838" and other line numbers from the accuracy check; they were re-read on 2026-12-03 and match the runbook on disk.
