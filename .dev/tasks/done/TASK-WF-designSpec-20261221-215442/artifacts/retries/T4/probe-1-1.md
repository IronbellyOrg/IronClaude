d9151316786560b11d3cbb6d7636f9e31bedca86
family red-green-record
- defect form: a pass or fail count stated in `artifacts/t4-red-green.md` that no saved log shows (the saved Run B log ends with 1 failed, 24 passed while the record says 25 passed)
- search command: grep -n -E "passed|failed" .dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/t4-red-green.md
- before-output: lines 17, 21, 27-31, 37-39 of the record state counts; line 21 is the one that no saved log supports
- coupled sites: lines 17 (Run A, log /tmp/t4-rg/run-a.txt) and 27-31 (mutation runs, log /tmp/t4-rg/run-mut.txt) cite saved logs; lines 37-39 (suite runs) cite no saved log file
