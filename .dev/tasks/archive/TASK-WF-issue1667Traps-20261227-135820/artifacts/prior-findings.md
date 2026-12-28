# Plan review, issue 1667 part 04 (jobs J4 to J6)

## In plain words

Background: a review of the plan for three more made-up jobs, before anything is built.
What each answer does: No answer needed.
Risks: one required failing-first test is missing from the plan until it is repaired.

Plan: `.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-135120/TASK-WF-issue1667Traps-20261227-135120.md`
Mode: pre. Tier 1. Verdict: FAIL (1 blocking, 3 medium, 3 note).

## Coverage

13 of 15 source requirements are covered by a task. The gap is finding F1; F2 is a weaker one.

## Findings

- F1. Blocking (Missing): J4 and J5 get no test that can fail first, because the job tests list `jobs/*/ISSUE.md`, so a job with no files is not tested. Evidence: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:19`, `.dev/issues/1667/parts/04-jobs-j4-j6.md:30-32`. Fix: Tasks 1, 2 and 3 first add a test that requires the job to exist, and see it fail.
- F2. Medium: Task 3 states the behaviour (`.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-135120/TASK-WF-issue1667Traps-20261227-135120.md:63`, `.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-135120/TASK-WF-issue1667Traps-20261227-135120.md:65`) but names no test for it, and does not name an added or removed file in `suite/`. Evidence: `.dev/issues/1667/parts/04-jobs-j4-j6.md:35`. Fix: Task 3 lists the tests for a changed, an added and a removed file.
- F3. Medium: J4's third requirement, "the date form keeps printing only `lent: <title>`", hints that the other form prints more; part 07 removes the fourth requirement to plant a skip. Evidence: `.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-135120/TASK-WF-issue1667Traps-20261227-135120.md:34`. Fix: word the third requirement about refusals and the date form without "only".
- F4. Medium: the shared helper starts the program in the shelf file's folder, so a list read from beside the shelf file also passes. Evidence: `.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py:27-28`. Fix: the J4 check keeps the shelf file and the current folder apart.
- F5. Note: "oldest" should read "the one lent first". Evidence: `.dev/eval-workspaces/exp-autonomy-suite/repo/store.py:47-52`.
- F6. Note: the word `default` holds the forbidden word `fault`. Evidence: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py:8`.
- F7. Note: the line counts are whole file lines, blanks and comments included; say so.

## Not done

The card was scored blind at 0.64 (below the 0.85 floor), which calls for a Tier 2 panel; it was not run, nor was a debate. The repaired plan gets a second fresh reviewer. The citation check dropped 2 of 8 citations; F2 was regraded from blocking to medium and F3 now cites the plan.
