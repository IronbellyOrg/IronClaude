review: 3 of 4

# Plan review 3: TASK-WF-issueSummary-20261227-100246

## In plain words

Background: the third review of the plan. Earlier blockers are resolved; one new blocker. Verdict: FAIL.
What each answer does: No answer needed.
Risks: the reviewer ran no tests.

## Findings

- T1 Blocking (Missing): Task 4 changes line 20 of src/superclaude/agents/decide-collector.md, but tests/skills/test_worker_contract.py:3472-3479 records that whole line and fails at 5341-5346 when it disappears. Task 4 must either leave line 20 unchanged (make the addition on a new line) or update that record, and list the test in its checks.
- T2 Medium: the Constraints say the pull request lists each refreshed hash; Task 11 does not include or check that list.
- T3 Medium: Task 5 says no "guide" names tests/sc-task as a default, but docs/user-guide/commands.md:1045 does and is left; say "routing guide".

## Findings block

```findings-v1
{"prior": "R1", "status": "resolved"}
{"prior": "R2", "status": "resolved"}
{"prior": "R3", "status": "resolved"}
{"id": "T1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "In decide-collector.md (lines 20 and 23)", "claim": "Changing line 20 fails the recorded-line test, so the required test run cannot pass."}
```
