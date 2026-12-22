39aba6cb075936e1284baa27f8c0672aad0c31dc
family ac7-full-suite-proof
defect form: the evidence log for the full-suite bullet ends in exit code 2 and failures, not in a pass or a clean-copy comparison.
search command: grep -n -E 'exit code|passed|failed' .dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t11-make-test.log
before-output:
1:make test exit code: 2
5:= 3 failed, 44594 passed, 91 skipped, 8 xfailed, 9 warnings in 3310.80s (0:55:10) =
9:============================== 3 passed in 2.65s ===============================
coupled sites: ledger line T11 evidence token for T11.AC7; decision record (Task 12) statement about the test run.
