# The full test run (`make test`) of issue 1671, part 02

`make test` was not run. The checks of the pull request serve instead, by the coordinator's answer.

Coordinator, message msg_dba541805178 (2026-12-27, about 01:48 UTC), point 2, word for word:

> 2. The Task 5 decision on the full test run: the checks of the pull request serve instead of `make test`, and this message is the answer to quote in ./artifacts/t5-make-test.md. Reason: the default test run does not collect the experiment folder (pyproject.toml line 103, testpaths = ["tests"]) and the plan changes nothing outside the folder and .dev/tasks, so a full run would test nothing of this change. This holds only while the scope check of Task 5 passes. If any changed or new path lies outside the folder or .dev/tasks, stop and ask me before anything else.

The scope check is in ./artifacts/t5-counts.md.
