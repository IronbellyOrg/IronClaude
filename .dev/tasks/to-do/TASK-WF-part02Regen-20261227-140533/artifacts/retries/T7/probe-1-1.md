dcd14cf6f17babf0aa738765b8308902036280f0
family=per-worktree-checks: a check the task names for each worktree that was not run on each.
search: grep -nE "sweep|guard" docs/developer-guide/dev-submodule-worktree-test.md
family=test-citation: tests cited by file and not by name.
search: grep -n "test_" docs/developer-guide/dev-submodule-worktree-test.md
family=answer-record: a recorded answer without the question.
search: grep -n "Question asked" .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/owner-answers.md
family=coordinator-record: the coordinator's results file.
search: grep -n "coordinator-run" docs/developer-guide/dev-submodule-worktree-test.md
