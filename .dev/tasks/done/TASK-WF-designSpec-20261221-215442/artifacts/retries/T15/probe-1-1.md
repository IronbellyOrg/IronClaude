5f09a1e1ce5d8c7822c903d86aa24425be551604
family d1-row
- defect form: the D-1 row of the results table names no source ("Source: none yet") and was written without checking whether the host files exist
- search command: grep -n -E "D-1|Source: none yet" docs/developer-guide/sweep-engine-runbook.md
- before-output: the D-1 row at line 35 and the entry "Seed-input record (D-1)" near lines 140 to 154
- coupled sites: tests/engine/test_runbook.py line 316 (asserts "Not run" in the D-1 row) and the CUTOVER_GATES loop at lines 324 to 331
family d1-prose
- defect form: the D-1 entry says the first command prints observed_at and scope, and that the first seed compares the sweep rows with the baseline
- search command: grep -n -E "first command below|first seed of the watcher compares" docs/developer-guide/sweep-engine-runbook.md
- before-output: lines 142 and 144 of the runbook
- coupled sites: lines 146 to 152 of the runbook (the sequence and its placeholders)
family final-gate
- defect form: the final whole-change gate of the task (four-path pytest, make lint, make verify-sync) has no recorded run in the artifacts
- search command: grep -n -E "make lint|verify-sync|tests/sweep" .dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/t15-red-green.md
- before-output: only a ruff run of one test file and a run of tests/engine tests/docs tests/skills/test_worker_contract.py
- coupled sites: artifacts t15-run-wide.txt and t15-red-green.md lines 32 to 39
