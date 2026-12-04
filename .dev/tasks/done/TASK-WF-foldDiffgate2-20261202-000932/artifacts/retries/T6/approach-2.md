c357fd80502f7d4650e7f39650dbde81b3f704e1
implementer claims (not evidence):
built: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh (copy of /tmp/impl877/t6_scope.sh): scratch demonstrations, tracked/untracked/hash halves with exit statuses, then git add .dev/tasks inside a redirected block;
chose a single script whose output is the log, so the log and the checks cannot drift;
believed met: T6.AC1 (t6-scope.log:1 and the three halves), T6.AC2 (demo 1), T6.AC3 (staged listing), T6.AC4 (t6-handoff.log);
known weakness the review found: the script stages the package while still writing the log, so the staged copy of t6-scope.log is shorter than the working copy.
