# Shadow phase notes (issue 917, plan 2, Task 28)

## Issue 531, the Shadow Run Module

Investigated on 2026-12-17 (source section 4.5): issue 531 is a feature request and nothing of it is built; it varies the variables of one pipeline behind a random gate and keeps results in a central database, while this phase needs two fixed pipelines on every ask, the person's answer and its time, and storage with the worker's own work. Decision: do not wait for it. The results lines are plain JSON with their own version field, so a later Shadow Run module can import them.

## Draft comments for issues 989, 1298 and 531

The three drafts are in `.dev/issues/917/issue-comments-989-1298.md`. They are marked not to be posted: they describe the plan of 2026-12-17 and name commands that were never built. This task posts nothing.

## The trial ships switched off (2026-12-23)

The coordinator ruled it off (q-095bec): the multi-step run does not finish, so one run of each pair would always be empty. The steps below apply once the follow-up issue (`follow-up-decide-deeper-runs-issue.md`) is done and the trial is switched on.

## Host steps that start the one-week run

1. The sweep engine is running, so asks are found (issue 1399).
2. The coordinator is running, with the shadow step of `sc-coordinator-protocol/refs/watch.md` installed.

This plan builds the recorders, not the week.

## Exit of the phase

SH-3 stands as written: seven days and 30 asks with a human answer.

## The six parts of SH-4 and the task that builds each

Items 1 and 2 (the results file, and no question or option text in it): Task 25. Item 3 (always staged, and the worktree kept until the file is on GitHub): Task 27. Item 4 (the closeout path for an issue closed without a pull request): not built here; it is issue 1718 (filed by the coordinator, 2026-12-23); needed only after the trial ends on 2027-01-06. Item 5 (the weekly tally): Task 26. Item 6 (the shipped on/off setting): Task 28.

## Stated limit

A fact ask with fewer than two options gets no run: `build` refuses it, and its row is written with empty runs and the reason.
