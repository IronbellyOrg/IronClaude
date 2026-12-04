a96cce9af291570f3a656643545e88edca1d46af
## family required-check-not-passing (review r1-1)
defect form: the recorded run of an acceptance command ends with a failure, even though the cause is outside the repo files
command: grep -n -E 'FAILED|exit code [1-9]' .dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t*-test.log
before: only t17-test.log carries failures (the 2 ruff tests, lines 27-28); the logs of Tasks 1 to 16 carry none
after: see the T17 log section "fix pass" (the same command with ruff supplied for the run; exit code and counts recorded there)
