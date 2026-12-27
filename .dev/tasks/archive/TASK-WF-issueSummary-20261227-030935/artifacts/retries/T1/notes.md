f33d04d21b954fca12ec1cd5ee46be1446241f88
A1 r1-1 F1.1 minor tests/pr_submit/test_pr_submit_template.py:43 ac=T1.AC4 n,n,n,n the fixed-text test uses parentheses, which plain grep already reads literally, so it would still pass if -F were dropped from the script; the script itself is correct, -F at check-pr-body.sh:41
A1 r1-1 F1.2 note .dev/tasks/to-do/TASK-WF-issueSummary-20261227-030935/artifacts/t1-red.md:1 ac=T1.AC5 n,n,n,n the recorded command carries an extra -p no:cacheprovider that the brief command does not have; it changes neither the tests run nor the result
