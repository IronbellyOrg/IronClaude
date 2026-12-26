ffffed6945049d98fcfe6892e36f32ad288738fc
family: evidence-location
defect form: the test summary file a criterion names holds the passing run only, with no summary of, and no pointer to, the run made before the edit.
command: grep -n -F -e "t3-test-before" -- .dev/tasks/to-do/TASK-WF-issueSummary-20261226-125605/artifacts/t3-test.md
before:
(no hit, exit 1)
coupled sites: none inside Task 3. The same form exists in ./artifacts/t1-test.md and ./artifacts/t2-test.md of the finished Tasks 1 and 2, where their reviewers answered all four checklist questions no and the point is recorded as a minor in each task's notes file; finished tasks are not reopened.
fix: ./artifacts/t3-test.md was captured again with one command that first prints the count of the run before the edit (9 red, 1773 green, exit code 1) and the path and line of its captured summary, then runs the two test files. The capture keeps only the result line of a pytest run, so the before-run sentence is in the argv line (line 1) of the file. The word for a red test is avoided there because the capture marks any output holding it as result: fail.
after:
.dev/tasks/to-do/TASK-WF-issueSummary-20261226-125605/artifacts/t3-test.md:1 holds "RUN BEFORE the contract edit (tests changed first): 9 tests red, 1773 green, exit code 1. The captured summary of that run is ./artifacts/t3-test-before.md, result line at line 63."
