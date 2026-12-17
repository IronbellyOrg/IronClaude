# Coverage matrix (UC-1, Step 1B.0 two-pass extraction)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md`

Pass 1 (labeled IDs): the spec has no `T-NNN`, `R-NNN` or `SPEC-NNN` labels. parsed_count = 0.
Pass 2 (inference): 8 quote-pinned rows. inferred_count = 8 > parsed_count = 0, so Step 1B.2b sets `coverage_degraded: parsed-sparse` and forbids the Tier-1 stop.

| Id | source | Quote (verbatim, at most 2 sentences) | Spec cite | Mapped to | Result |
|---|---|---|---|---|---|
| INF-001 | inferred | "Do not repeat the four fixes, the completed evidence run, or the already settled printing-choice brainstorm" | source.md:11 | Constraints bullet 1 (no task owns it) | constraint-only |
| INF-002 | inferred | "reconcile #1118 with #1142 and perform the remaining work once through that follow-up" | source.md:11 | Task 1, Task 5, Constraints bullet 2 | mapped |
| INF-003 | inferred | "The original acceptance criteria are not fully satisfied today, so the current evidence alone is not grounds to mark everything done." | source.md:11 | Task 5 acceptance criteria | mapped |
| INF-004 | inferred | "No independent product-code change remains identified for #1118." | source.md:15 | Constraints bullet 3, Task 2 and Task 4 acceptance criteria | mapped |
| INF-005 | inferred | "the recorded FAIL outcomes must not be relabeled as passes or taken as proof that later assertions in those cases ran" | source.md:17 | Constraints bullet 4, Task 3 acceptance criteria | mapped |
| INF-006 | inferred | "The owner comment on #1118 lifts the original 25 USD cap for its planned paid runs." | source.md:17 | Task 1 body (budget overrides), Constraints bullet 4 | mapped |
| INF-007 | inferred | "Changing the observation rule must preserve settlement, option order, duplicate and concurrency checks." | source.md:29 | Task 2 acceptance criterion 3 only says unchanged cases "behave as before" | partial |
| INF-008 | inferred | "it excludes #1142's separate skill-marker and paid-session-filtering additions" | source.md:15 | Constraints bullet 3, Task 4 acceptance criterion 3 | mapped |

coverage_pct (parsed-only): null (0 parsed rows; not computed).
coverage_pct_union: 0.75 (6 of 8 rows mapped to a task; INF-001 constraint-only and INF-007 partial are counted as unmapped).
unmapped_requirements_union: INF-001, INF-007.
S_dev_density (union denominator): 0.25.

The mapping is made by reading, not by the deterministic containment rule (threshold 0.6), because the rows have no ID token; reviewers may recheck any row.
