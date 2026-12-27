# Revision 3 log

- old package: TASK-WF-part13Source-20261227-114912
- new package: TASK-WF-part13Source-20261227-120121
- old plan sha256: 3b8e70eb63e654d35a656bb9a42be521919092189a67f94f589093173f08b38a
- review report: .dev/reflect/external-part13Source-20261227-coordinator/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 0, "note": 0}
- changed sections: Constraints, Task 1, Task 2

## Fix map

```fixmap-v1
{"id":"F17","action":"applied","reason":"Changed the Task 1 limit-variable bullet (only status 10 allows, 2 refuses, all else is 'could not check', child flag set from ${1:-} above the exit trap, 10 issued only at line 1007), added the fake-timeout test bullet under Task 1 Tests, and corrected the evidence owner in Constraints."}
{"id":"F18","action":"applied","reason":"Changed the Task 2 comparison-case bullet to also run every string of length 1 to 4 with & | ( ) and newline added to the five characters."}
{"id":"F19","action":"applied","reason":"Changed the Task 2 ll_quoted_sep change bullet (LL_PIECE=512 set outside the function, above the cut-out text) and the comparison-case bullet (the test sets it before running the function)."}
{"id":"F20","action":"applied","reason":"Changed the Task 1 limit-variable bullet to LL_LIMIT_S=3 and stated that 3 replaces the source's 4 seconds; the under-5-seconds assertions are unchanged."}
```
