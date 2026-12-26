# Revision 3 log

- old package: TASK-WF-plan1873CRequest-20261226-071011
- new package: TASK-WF-plan1873CRequest-20261226-071349
- old plan sha256: a0afe736fefe233415d591abefecde0aed0b8e95c1285b69d5152759896d2d73
- review report: .dev/reflect/rereview-plan1873CRequest-20261226072500/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 1}
- changed sections: Constraints, Task 2, Task 4, Task 5
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all five medium findings in the plan copy. Nothing was run or rechecked. |
| NEXT | The repaired copy goes to the final review. |

The repaired copy is `/tmp/sc-workflow-revise.ovnb3jpg/TASK-WF-plan1873CRequest-20261226-071349/TASK-WF-plan1873CRequest-20261226-071349.md`. No other file was changed, and the number of skip reasons stays at fourteen.

| Finding | What changed | Bytes added | Bytes deleted |
|---|---|---|---|
| Inherited git variables are never tested (R2:F2) | Added a test with `GIT_DIFF_OPTS` set; the tests' own git commands drop `GIT_` variables | 173 | 0 |
| Two command behaviours are untested (R3:M4) | Added a test for `trim` with two `--drop` labels, one fixed printed line for `draw`, and a test for that line | 372 | 0 |
| The git settings tests would pass without the switch-off (R3:M5) | Changed the setting the test uses; pinned the line-counting call; named the call that lists other changed files | 532 | 34 |
| A diff that is not UTF-8 has no skip reason (R3:M6) | It now gets `diff-unreadable`, with a test row | 213 | 13 |
| "cause not found" is not declared as a departure (R3:M7) | Added it to the departures the coordinator approves or refuses | 303 | 0 |

Byte counts were counted by hand. Two things for the reviewer to know:
- The new settings test uses `core.bigFileThreshold` 1, which I believe makes git treat a file as binary. I did not run it; the planned test checks that first, so a wrong choice would fail visibly.
- The call that lists other changed files also has `-z` (paths printed without quoting), beyond the `--no-renames` the finding asked for, so those paths compare correctly.

## Fix map

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "Added a fourth settings test with an inherited GIT_DIFF_OPTS in Task 2's criteria, and the no-network constraint now says the tests' own git commands drop inherited GIT_ variables."}
{"id": "R3:M4", "action": "applied", "reason": "Task 4 now fixes the exact printed line of draw and adds a command test that matches it, and Task 5's command tests add a run with two --drop labels."}
{"id": "R3:M5", "action": "applied", "reason": "The second and third settings tests in Task 2 first show their file changes a plain git call, and the candidate rules now pin the numstat call and name the other-changed-files call with --no-renames."}
{"id": "R3:M6", "action": "applied", "reason": "The git-call decision now reads bytes and decodes strictly as UTF-8, the diff-unreadable reason covers a diff that does not decode, and its test entry has a second row."}
{"id": "R3:M7", "action": "applied", "reason": "Added a departure bullet for the words cause not found, with its reason, after the secret-scan measurement departure in the Constraints."}
```
