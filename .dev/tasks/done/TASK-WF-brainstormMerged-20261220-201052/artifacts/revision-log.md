# Revision 2 log

- old package: TASK-WF-brainstormMerged-20261220-200620
- new package: TASK-WF-brainstormMerged-20261220-201052
- old plan sha256: 2cc6bc48da9c42f962b0725da4fbe5026e6a657ff354870c1b478f30325ee6c0
- review report: .dev/reflect/pre-brainstormMerged-20261220190430/rereview-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 9, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:N1", "action": "applied", "reason": "The clone-check ledger is now made or copied outside the disposable environment, and the text says `sweep ledger` calls Orca."}
{"id": "R2:M1", "action": "applied", "reason": "A Task 5 bullet now runs `engine tick --module sweep --root <no .git folder>` and expects `degraded` with `scope_unknown`."}
{"id": "R2:M2", "action": "applied", "reason": "`ExcludeUnreadable` now gives status `exclude_unreadable` in Task 4, with a Task 5 status, stderr line, exit 1 and a test."}
{"id": "R2:M3", "action": "applied", "reason": "A Task 4 bullet runs a real `run_workspace` with an exclude file and checks `run_tick` is not called for the excluded clone."}
{"id": "R2:M4", "action": "applied", "reason": "The quiet-log rule and its test now key on a `run_tick` result of `ran` instead of a scan start."}
{"id": "R2:M9", "action": "applied", "reason": "The Task 5 `--workspace` tests set `ORCA_CLI_COMMAND` to a missing file and `HOME` to a temporary folder, so no real Orca or real exclude file is touched."}
{"id": "R2:M10", "action": "applied", "reason": "The ordering rule now places a `None` `last_complete_scan_at` first with absent records, so `None` is never compared with text, and the ordering test covers it."}
{"id": "R2:M11", "action": "applied", "reason": "The Orca setting is now a missing-file `ORCA_CLI_COMMAND`, and the text says `--module sweep` keeps `asks` and `coord_watch` from running."}
{"id": "R2:M12", "action": "applied", "reason": "Constraint line 24 now says one worker deadline of at most 105 s covers all three modules, so a sweep that always hits the cap cuts the other two every cycle."}
```
