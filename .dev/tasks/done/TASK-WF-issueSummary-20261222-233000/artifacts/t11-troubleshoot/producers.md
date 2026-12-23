observation-kind: trace
producer-count=1

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|----|------|-----------|----------------|-----------------------------|----------------------|------------------|-----------|
| P1 | .dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fail/check_total.py:5 | `assert total([1, 2, 3]) == 6, "total of 1, 2 and 3 should be 6"` | none (raises AssertionError at this line) | after | yes | yes (exit code 1, stderr traceback) | yes |

grep hit count: 1 (the message string appears once); row count: 1.
