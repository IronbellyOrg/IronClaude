84562d967369bbb34c0a95604fe32808d7a7e7f0
family red-green-record
- defect form: a new test of the task with no recorded failing run (or a mutation run) in artifacts/t9-red-green.md, and a pass count stated in prose with no raw output row
- search command: grep -n -E "passed|failed|test_status_root_output_is_byte_identical" .dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/t9-red-green.md
- before-output: lines 33-49 record the red run for six tests and the planted-executable mutation; lines 57-58 state 73 passed and 595 passed in prose; no line records a failing run of test_status_root_output_is_byte_identical_to_the_task_8_output
- coupled sites: artifacts/t9-runs.txt lines 1-50 (raw output rows) and t9-red-green.md lines 33-49 and 57-58
