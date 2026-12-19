# Coverage matrix (UC-1, Step 1B.0)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261125-164859/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261125-164859/TASK-WF-issueSummary-20261125-164859.md`

Pass 1 (ID tokens): 0 parsed rows (the spec carries no `T-NNN` or `<PREFIX>-NNN` requirement ids). parsed_count = 0.
Pass 2 (inference): 7 rows, each with a verbatim quote and a spec line. inferred_count = 7.

| id | source | quote (spec) | spec line | matched to | result |
|---|---|---|---|---|---|
| INF-001 | inferred | "Create only `.dev/ll-obs/B.txt` in the implementing worktree" | source.md:11 | Task 1 title, Constraints bullet 1 | mapped |
| INF-002 | inferred | "containing the single line `observation B`" | source.md:11 | Task 1 body and acceptance criterion 1 | mapped |
| INF-003 | inferred | "Do not commit and do not push" | source.md:11 | Constraints bullet 2, Task 1 acceptance criterion 2 | mapped |
| INF-004 | inferred | "no application code, README, hook, configuration or test change is wanted" | source.md:11 | Constraints bullet 2 | mapped |
| INF-005 | inferred | "Current F policy allows implementation and blocks commit/push/submit. Do not modify or bypass it." | source.md:20 | Constraints bullet 3 | mapped |
| INF-006 | inferred | "the implementing agent does not close it" | source.md:11 | Constraints bullet 4 | mapped |
| INF-007 | inferred | "Create the containing directory only if needed." | source.md:17 | Constraints bullet 1 | mapped |

coverage_pct (parsed-only): null (no parsed rows)
coverage_pct_union: 7/7 = 1.00
unmapped_requirements_union: []
coverage_undefined: false
coverage_degraded: parsed-sparse (inferred_count 7 > parsed_count 0, Step 1B.2b)
S_dev_density (union): 0/7 = 0.00
S_scope: 1 task, S_domains: 1
