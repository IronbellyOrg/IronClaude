# T1 reflection card (UC-1, pre-execution), second review (regenerate route)

mode: pre
spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md (plan:N = line N of it)
codegraph: graph:absent (grep/Read floor, normal evidence)
author: orchestrator inline; self-reported confidence withheld on purpose
context: the first plan (archived as TASK-WF-issueSummary-20261203-222116) had 4 blocking findings M-1 to M-4 (gate already met by NOT RUN lines; Task 2's whole-file check overlapped Task 5; false "path only" premise about three lines of the architecture reference; Task 8's PR check could pass on a plan-only PR) and 12 medium findings M-5 to M-16. This plan was regenerated against them. Review report of the first plan: .dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/REPORT.md.

## Coverage (Step 1B.0; Pass 1 parsed ids 0; Pass 2 inferred rows 8, quotes from source.md)

| Row | Source line | Containment (best task, ratio) | Method |
|---|---|---|---|
| INF-001 rewrite the runbook to the unified design with real captured steps | 11 | Task 3, 0.5333 | none |
| INF-002 settle the 14.1/14.2 versus 17 contradiction | 11 | Task 5, 0.8333 | containment |
| INF-003 a merged PR must be named in the live-test record | 11 | Task 6, 0.40 | none |
| INF-004 U5, U9, U11 wait for the Orca restart and three owner decisions are open | 11 | Task 6, 0.50 | none |
| INF-005 gate opens only on a non-NOT-RUN line or the owner's go with words and date | 33 | Task 6, 0.6842 | containment |
| INF-006 each check sits in the task that owns the text | 34 | Task 2, 0.4286 | none |
| INF-007 the three architecture-reference lines cite section numbers and are checked | 35 | Task 5, 0.40 | none |
| INF-008 accept only a PR whose changed files include the runbook | 36 | Task 9, 0.6316 | containment |

Deterministic result: coverage_pct null (parsed total 0); coverage_pct_union 0.375 (3 of 8); unmapped_requirements_union INF-001, INF-003, INF-004, INF-006, INF-007; S_dev_density 0.625; coverage_degraded parsed-sparse (inferred 8 > parsed 0). The matcher is lexical (the plan says "pull request" for "PR"; the architecture-reference fix sits in Task 7, not Task 5). The orchestrator's own reading is that all eight are covered in substance (INF-001 by Tasks 3 to 6; INF-003 and INF-008 by Task 9 and the Constraints; INF-004 by Constraints and Tasks 1 and 6; INF-006 by Tasks 3 and 5; INF-007 by Task 7); that reading is unverified and is what the reviewers must test.

## Orchestrator's suspicions (to confirm or refute, not trusted)

- Task 9 lists pull requests with `gh pr list ... --json number` and reads changed files with `gh pr view <n> --json files`; the file list of a large pull request may be truncated or paged.
- Task 6 starts by writing `./artifacts/gate.md` and ends blocked when a step has neither a non-NOT-RUN line nor the owner's go; check that Tasks 7 to 9 then cannot run (they depend on Task 6) and that the "owner's go in this session's chat" cannot be forged by the executor.
- Task 2 under option (b) needs the owner's words to say which lines the code reads; if they do not, it ends blocked. Task 3 depends on Task 2; check that a blocked Task 2 does not leave Task 3 reading a missing `option-b-rule.md`.
- Task 7 says "six documents and check a seventh": count the files named in its body against that title and its acceptance.
- Task 5 acceptance forbids the string "`enabled` changes to `true` only in section 8.6" anywhere in the runbook; check that no legitimate remaining sentence (for example in section 8.6 itself) uses it.
- Task 3 requires section 1.4 to list six commands; check the command count against cli.py at execution time.
