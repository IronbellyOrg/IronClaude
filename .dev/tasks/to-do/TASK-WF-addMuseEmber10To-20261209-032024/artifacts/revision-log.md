# Revision 2 log

- old package: TASK-WF-addMuseEmber10To-20261209-010525
- new package: TASK-WF-addMuseEmber10To-20261209-032024
- old plan sha256: e4960a3c2ae2f9bf87f542852548876808985a3963032a637b57ea5a5f62fc47
- review report: /home/coder/workspaces/worktrees/IronClaude/model-tiers-v5-ember-tier4/.dev/reflect/pre-TASK-WF-addMuseEmber10To-20261209-010525-20261209010911/merged-findings.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 10, "note": 16}

## Fix map

## Fix map

Owner-authorized scope (Clay, 2026-12-09): F-01 (Blocking) and the Medium findings F-02 to F-11 of the re-review; Note findings F-12 and above were left alone. One edit went one finding beyond the list: the collect-only flag in Task 7's acceptance was also changed to -qq (finding F-02 cites it).

```fixmap-v1
{"id": "F-01", "action": "applied", "reason": "Task 28's rebase and version-cascade branch is replaced by a stop rule (BLOCKED worktree comment, same text in pr-link.txt, no rebase, push or PR), and the acceptance allows either a pushed branch with a PR or a BLOCKED comment with nothing pushed."}
{"id": "F-02", "action": "applied", "reason": "Every collect-only command in Tasks 1, 7, 13 and 25 now uses -qq, and Task 1 acceptance requires every id line of collect-before.txt to contain \"::\"."}
{"id": "F-03", "action": "applied", "reason": "Task 1 states the JUnit classname to collected id mapping and adds a synthetic non-identity acceptance test under /tmp."}
{"id": "F-04", "action": "applied", "reason": "Tasks 13 and 25 append a RERUN line per isolated rerun to the compare file, and the acceptance reads the final regression list after the reruns."}
{"id": "F-05", "action": "applied", "reason": "Task 22 checks 2b rows with no head-page row only for Not known yet cells, Task 19 Status wording and no v5 value."}
{"id": "F-06", "action": "applied", "reason": "Task 20 says a 2b model's section 3 row takes the 2b cells in place of any n/a, so the checker treats them as equal."}
{"id": "F-07", "action": "applied", "reason": "Task 9 acceptance exempts the existing 2026-11-30 kept from the paragraph."}
{"id": "F-08", "action": "applied", "reason": "No third commit remains; Task 28 acceptance requires exactly the two commits at push time and expects later monitor fix commits."}
{"id": "F-09", "action": "applied", "reason": "Task 28 passes the body without shell expansion and checks gh pr view body equals pr-body.md."}
{"id": "F-10", "action": "applied", "reason": "Task 22 accepts in 2b a model named in part-a-stop.md."}
{"id": "F-11", "action": "applied", "reason": "Task 12 uses the pgrep pattern with the bracket trick so the calling shell does not match itself."}
```
