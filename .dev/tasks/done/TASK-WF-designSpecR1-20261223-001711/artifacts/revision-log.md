# Revision 3 log

- old package: TASK-WF-designSpecR1-20261223-000842
- new package: TASK-WF-designSpecR1-20261223-001711
- old plan sha256: 1ca5fc39bbe9f2e61fa6aeb825ee0c793338a42dc2dcdaaf898df0fba4afcff8
- review report: .dev/reflect/rereview-TASK-WF-designSpecR1-20261223-000842/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 24, "note": 2}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "Task 9 stop rule now says the file is published over the budget with coverage `partial` and the test asserts the file size is above the budget, and the recorded-reason wording is gone."}
{"id": "R1:F2", "action": "applied", "reason": "Task 13 new snapshot test now also allows `worktree` inside the `reason` values of the Task 1 enum (`worktree-not-readable`)."}
{"id": "R1:F3", "action": "applied", "reason": "source.md section 3.2 has no worktree-level home, so `package-unbound` and `stage-unreadable` were added to the Task 1 `reason` enum and Tasks 4 and 6 each say they are carried there."}
{"id": "R2:F8", "action": "applied", "reason": "`unknown_worktree` now takes `worktree_key`, `label` and `reason`, Task 9 builds the entry for a None `progress` from the worktree path, and Tasks 4 and 6 are aligned with the new signature."}
{"id": "R2:F9", "action": "applied", "reason": "Task 11 now puts the 30 second rule in `build_view` next to `_sweep_skewed`, draws no band while the read is `skewed`, and has the collector keep the last accepted object across a cached read."}
{"id": "R2:F10", "action": "applied", "reason": "Task 11 acceptance gains a check for a future `generatedAt` with a fine `observedAt`, and a check that the retained object keeps its own age."}
{"id": "R2:F11", "action": "applied", "reason": "`PackageFacts` is now introduced in Task 3 where `measure_package` first returns it, and Task 4 points back to Task 3."}
{"id": "R2:F12", "action": "applied", "reason": "Task 15 acceptance gains one bullet that renders a hand-built sweep folder through the `Collector(sweep_dir=...)` seam, saves the screen under `./artifacts/` and compares the counts with the fixture."}
{"id": "R2:F13", "action": "applied", "reason": "Task 4 now says project `stageCounts` count by the stage word, not the index, with one acceptance check."}
{"id": "R2:F14", "action": "applied", "reason": "Task 5 now says `fit_budget` recomputes `revision` over the fitted document, with one check that a cut and an uncut document differ in `revision`."}
{"id": "R2:F15", "action": "applied", "reason": "the sweep code gives no later publication clock, so Task 9 states precisely that `generatedAt` is the sweep run's own `SweepContext.now` taken before collection, instead of the requirement's \"publication time\"."}
{"id": "R2:F17", "action": "applied", "reason": "Task 14 gains a rule and a check that a project with total 0 and active worktrees above 0 shows the active count, no bar and no percent, and divides nothing."}
{"id": "R2:F18", "action": "applied", "reason": "Task 15 now has `_compose` hand `_framed_ledger` a builder that takes the allowed band line count, so the `+k more` text is built after the row budget is known."}
```
