# T1 reflection card (UC-1, pre-execution), second review of the regenerated plan

Spec: `.dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/source.md` (the first plan's prompt, requirements R-1 to R-10, and "Revision 1": the findings of the first review that the plan must fix).
Tasklist: `.dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/TASK-WF-incrementC1Cv2-20261215-055028.md` (11 tasks, 4 phases). It replaces `TASK-WF-incrementC1CForT-20261215-043640` (archived), whose review is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` (4 blocking, 9 Medium, 6 Note).

## Coverage (Step 1B.0 two-pass extraction)

Pass 1 (labelled ids): R-1 to R-10 of source.md, each matched by exact token in the tasklist: R-1 Task 4; R-2 Tasks 1, 3, 5; R-3 Tasks 1, 2; R-4 Tasks 6, 7, 8; R-5 Task 10; R-6 Task 8; R-7 Tasks 8, 9; R-8, R-9, R-10 Task 11. `parsed_count = 10`, `coverage_pct = 1.0000`.

Pass 2 (inferred rows, each a verbatim quote of source.md, all in the Revision 1 section): INF-001 to INF-015 cover the fixes of M1 to M15 and M17. Containment (content-word ratio of at least 0.6 against one task): INF-001 Task 2 (0.83), INF-002 Task 3 (0.71), INF-003 Task 5 (0.64), INF-004 Task 8 (0.89), INF-005 Task 5 (1.00), INF-006 Task 4 (0.75), INF-007 Task 6 (0.75), INF-008 Task 5 (0.71), INF-009 Task 11 (0.60), INF-011 Task 5 (1.00), INF-012 Task 11 (1.00), INF-015 Task 1 (1.00); none: INF-010 (0.50), INF-013 (0.50), INF-014 (0.50). `coverage_pct_union = 0.8800` (22 of 25), `unmapped_requirements_union = [INF-010, INF-013, INF-014]`, `S_dev_density = 0.12`. `inferred_count (15) > parsed_count (10)`: `coverage_degraded: parsed-sparse`, so the Tier 1 stop is forbidden; `S_domains = 3` (code, tests, docs) also escalates (rule 4).

The three unmapped rows are phrased differently in the plan: INF-010 is the final acceptance of Task 11 (no added line that sets a maximum count or length); INF-013 is in Task 8 ("Task 11 lists it under deviations") and Task 11; INF-014 is in the Constraints open-question bullet ("the run does not halt"). [INFERRED] they are covered; the matcher compares with one task only.

## Prior findings to check (from the first review)

M1 to M4 (blocking) and M5 to M19 are in `.dev/reflect/pre-incrementC1CForT-20261215043934/adversarial/merged-review.md`; the plan's fixes are in `source.md` "Revision 1". Each should be resolved, still open or regressed in the new plan.

## Persona slices

### analyzer slice (deviation and risk)

- M1: Task 1 and Task 2 acceptance now name only the `E-CLK-STATE-INVALID` sentence and row (plan lines 51 and 62 to 64 of the new plan). M2: the `SECOND_FIELDS` pin and the repair of "second field missing" are Task 3, Task 4 (counts) depends on Task 3. M3: Task 10 uses `sha256sum` lists in `./artifacts/`, no git in the planning worktree. M4: Task 8 greps the row text `its outcome table, what the planning skill reads`.
- Risks to look for: the new Task 4 test "adding a valid code passes" and the data after Task 1; the two-block checker of Task 7 against the real `READ_CONTRACT`; whether Task 5's undo method (Edit tool with a hash before and after) can be followed; whether the hand-off (commit and push, Task 11) is stated where a builder will do it.

### qa slice (coverage and acceptance)

- Every task has acceptance criteria; the task order is 1, 2, 3 (dep 1), 4 (dep 3), 5 (dep 1), 6, 7 (dep 6), 8, 9, 10 (dep 8), 11. The final acceptance lists the protected paths and a grep for an added size limit.
- Check that each requirement R-1 to R-10 and each rule of the brief is covered by an acceptance criterion that can be run.

### refactorer slice (structure)

- Tasks 3 and 4 touch one file in order; Task 11 holds sync, checks, the result file and a builder hand-off that no task can run (stated in the plan).
