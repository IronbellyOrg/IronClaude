# T1 reflection card: TASK-WF-workflowSource2-20261220-171408 (UC-1, pre)

Spec: `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/source.md` (31 lines: the first source line plus a review section listing 12 blocking and 7 medium findings of the first plan). Tasklist: `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md` (12 tasks, 6 phases). The source points at `.dev/issues/1479/design.md` as the build target.

## Coverage

Pass 1 parsed 0 requirement ids (the `D-NNN` ids do not match `ID_REGEX`); Pass 2 inferred 38 quote-pinned rows (18 from `source.md:1`, 19 from the D-rows at `source.md:9-20` and `:24-30`, 1 from the file-list sentence at `source.md:5`). Containment matched 34 of 38 (`coverage_pct_union` 0.8947). Unmapped: INF-001 ("Build exactly the design ..."), INF-002 ("Build small ..."), INF-003 ("never follow sc-iteration-plan or sc-iteration-clickup"), INF-018 ("read gh issue 1479 ... with --comments"). INF-001, INF-002 and INF-018 are restated in the plan's `## Constraints` (plan lines 19-20), which containment does not match. `coverage_degraded: parsed-sparse`.

## Findings

- C-01 (acceptance). Task 5 changes `refs/run.md` line 12 ("its Tier A and B start in Wave 2 ... only its Tier C waits for `LIVE ready` (line 12)", plan line 87) and then says to delete pins of removed text "and only those" (plan line 87: lines 1320-1321, 1032-1035, 1086). `test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule` asserts the line-12 sentence "A `live` row waits for the ending line of the build of the head it runs on" (`tests/skills/test_release_testing_protocol.py:1048-1051`). If the executor rewords line 12, Task 5's own pytest acceptance fails and the plan forbids deleting that pin. The executor can keep the sentence and add the Tier A and B clause, but the plan does not say so. Grade: Medium.
- C-02 (coverage). INF-003 (never follow the iteration skills) appears nowhere in the plan (`grep -n iteration` on the plan finds no line). Nothing wrong is built. Grade: Note.
- C-03 (risk). G01 Step 8 starts Claude with a new HOME; D05 Step 8 says it may show first-run screens and ask to log in, and whether a login is needed is UNVERIFIED (`docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:171`). Task 12 (plan line 182) answers first-run screens with `send` but says nothing for a login prompt, which no session can answer without a person or a secret. Grade: Medium.
- C-04 (structural). Task 12 (plan line 181) moves the workspace to "the version before" the newest one, then back. The older version's build is not named, so "before" (by creation time or by commit) is left to the executor. Grade: Note.
- C-05 (blast radius). Task 1 names all 19 file-tests tests that hard-code the default rows, and Task 4 names both script-list tests; the first review's D-003 and D-018 look fixed. No defect found. Grade: none.

## Deviation summary

Every blocking finding of the first review (D-001 to D-006, D-011, D-012, D-014 to D-016, D-018) maps to a task and an acceptance check. C-01 is the one place where the plan's own text could make an acceptance check fail.

## Recommendations

- C-01: Task 5 keeps the sentence of `refs/run.md` line 12 word for word and adds the Tier A and B clause after it, or lists `tests/skills/test_release_testing_protocol.py:1048-1051` among the pins to delete.
- C-03: Task 12 says what a login prompt in G01 Step 8 means (the row posts FAIL with the screen, or the HOME gets the onboarding flag first).
- C-02: add the iteration-skill non-goal to Constraints.

self_confidence: 0.84
