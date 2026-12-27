# Revision 1 log

- old package: TASK-WF-part13Source-20261227-113357
- new package: TASK-WF-part13Source-20261227-114026
- old plan sha256: 41e08770daf46a621e785fd3e3e7ca9b61d40ecad22fa35ea1a55cea56f0b0f3
- review report: .dev/reflect/rereview-part13Source-20261227-2/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 1, "note": 2}
- changed sections: Task 1, Task 2

## Fix map

```fixmap-v1
{"id":"F7","action":"applied","reason":"Changed the Task 1 title, the deadline-case bullet (adds the repeated `git add ` input), the forced-deadline bullet (drops the sentence allowing a 100 byte command) and the `LL_LIMIT_S` change bullet (drops the 8192 condition and says it replaces the source's figure)."}
{"id":"F8","action":"applied","reason":"A new last bullet under Task 1 'Change' and under Task 2 'Change' copies the script over the plugin script before the test run."}
{"id":"F9","action":"applied","reason":"A new first bullet under Task 1 'Change' links `timeout` in the test helper `_bin`, and the `LL_LIMIT_S` bullet starts the child with `\"$BASH\"`."}
{"id":"F10","action":"applied","reason":"In the deadline-case bullet the five-segment case is now one 60,000 letter quoted add plus four `git add x`, with `timeout=120`."}
{"id":"F11","action":"applied","reason":"In the Task 2 'Long-path verdict cases' bullet the line 778 case is now `<path>/env git worktree add x`."}
```
