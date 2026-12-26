# Revision 3 log

- old package: TASK-WF-plan01SessionRea-20261226-144837
- new package: TASK-WF-plan01SessionRea-20261226-145800
- old plan sha256: 574bbf1230475e357ffc451ac15aa93491329ecbbc759217075bc371c68235c6
- review report: .dev/reflect/rereview-plan01SessionRea-20261226144837/review-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 22, "note": 0}
- changed sections: Constraints, Task 2, Task 4, Task 6, Task 7, Task 8, Task 9, Task 10
- route: medium

## Fix map

All twelve Medium findings are repaired in the candidate plan by adding text only. Nothing was deleted and no other file was edited:

`/tmp/sc-workflow-revise.ppl1jjs1/TASK-WF-plan01SessionRea-20261226-145800/TASK-WF-plan01SessionRea-20261226-145800.md`

| Finding | What it was about | Bytes added | Bytes deleted |
|---|---|---|---|
| R1:G1 | an option before `run` hides a model client start | 74 | 0 |
| R2:N7 | the row builder was never told to fail on a missing sub-agent log | 216 | 0 |
| R2:N8 | a task id built from a shell variable is not found | 134 | 0 |
| R2:N9 | two rules disagreed about a refused edit | 113 | 0 |
| R2:N10 | a "fix review findings" helper counts as a review | 96 | 0 |
| R2:N11 | a late client start by a counted sub-agent was missed | 211 | 0 |
| R2:N12 | a task that starts and ends in one reply had no stated outcome | 320 | 0 |
| R2:N13 | the tool that saves command output can cut the middle lines | 199 | 0 |
| R2:N14 | the log survey lacked a count its stop rule needs | 122 | 0 |
| R2:N15 | the file path rule is not proven by the quoted measurement | 262 | 0 |
| R3:F2 | a read error in a left-out session was only counted | 109 | 0 |
| R3:F3 | the test could pass without the session selection rule | 103 | 0 |

The total is 1959 bytes added, counted by hand from the inserted text.

- **Known limits:** G1, N8 and N10 are now listed as known limits for the README (the smaller repair), so the reader's behaviour does not change for them.
- **Not checked:** I ran no commands or tests and have not graded the result.

## Fix map

```fixmap-v1
{"id": "R1:G1", "action": "applied", "reason": "The README known-limits list in Task 10 now says a `superclaude` command with an option before `run` is not detected."}
{"id": "R2:N7", "action": "applied", "reason": "Task 8 now says `rows` raises `MissingHelper` for a named helper id with no file, and has an acceptance check for it."}
{"id": "R2:N8", "action": "applied", "reason": "The README known-limits list in Task 10 now says a record line whose task id comes from a shell variable is not found and rejects its package."}
{"id": "R2:N9", "action": "applied", "reason": "The removed-line rule in Task 6 now says refused `Edit` and `Write` calls are dropped first, and its acceptance check excepts a refused `Edit`."}
{"id": "R2:N10", "action": "applied", "reason": "The review-pattern limit in Task 10 now says a fix helper described as \"fix review findings\" is also counted as a review."}
{"id": "R2:N11", "action": "applied", "reason": "Task 9 now checks every call of a helper placed whole in a task or in `outside` for client starts, and tests a start after the last record line."}
{"id": "R2:N12", "action": "applied", "reason": "Task 7 now states that an empty span is not an error, and Task 8 has a check for the resulting zero task row."}
{"id": "R2:N13", "action": "applied", "reason": "A new Constraints bullet says to read cut output from the raw copy, and the two \"holds only\" checks in Tasks 2 and 10 now allow the `@@` lines."}
{"id": "R2:N14", "action": "applied", "reason": "The Task 2 survey now returns the joint count of non-synthetic records with all required fields, which its test covers as one of the counts named above."}
{"id": "R2:N15", "action": "applied", "reason": "Task 4 now says the measurement does not prove the paths resolve, and Task 10 says to check the path rule first when a package is rejected."}
{"id": "R3:F2", "action": "applied", "reason": "Task 10 now prints the error name and file name of a left-out session with a read error, and its test checks this."}
{"id": "R3:F3", "action": "applied", "reason": "The Task 10 test now adds a second mention-only session with no unknown record, which must also be left out with the totals unchanged."}
```
