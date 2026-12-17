```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.90
citations_total: 23
citations_revalidated: 23
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
finding_counts: {blocking: 1, label_high: 0, medium: 0, note: 5}
```

# Reflect report (pre-execution): driver fixes round 2 plan

Spec: `.dev/tasks/to-do/TASK-WF-driverFixesRound-20261217-052722/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-driverFixesRound-20261217-052722/TASK-WF-driverFixesRound-20261217-052722.md`
Depth: quick (Tier 1, hard override of the tier rubric). Calibrated confidence 0.90 by the `confidence-calibrator` agent (blind: 1.0, 1.0, 0.5, 1.0, 1.0). The `evidence-validator` agent re-read 23 citations and dropped 1 (F-5, comment lines `iterplan.py:1780-1781`: right place, quoted wording not there); F-5 is cut back to the docstring at `iterplan.py:1733-1734`.

## Verdict

The plan covers B-1, M-1, M-2, M-3 and M-4 and its code, file and test citations are accurate, but it has one blocking gap (F-1).

## Findings

Finding counts: blocking 1, label_high 0, medium 0, note 5.

### F-1 Blocking (Missing): the `stale_reason` wording on rebuilds and the assertion for it are in no task

The source (`source.md:41`, M-4) asks that the `stale_reason` message and the `--require-fresh` help text use the same words about what clears a drift where they name the remedy, and requires (`source.md:43`) one assertion in `test_ongoing_live.py` that the message of an unanswered drift says that the rebuild must change the map and that a ruling must name a story of the drift, failing on the old text. Task 3 of the plan changes the message only to "add a ruling for a story of the drift" and its acceptance criteria and test cover only that half; Task 4 edits only `data/error-codes.json` and the two SKILL.md rows. `live.py:454-457` still says "rebuild the map or add a ruling", so a wrong implementation that leaves it unqualified passes every plan acceptance check. Correction: put the rebuild half of the message into a task with its assertion and say that `iterplan.py:1727` (whose text names no remedy) is not changed.

### F-2 Note

The plan Constraints omit "do not push" (`source.md:3`); nothing in the plan pushes.

### F-3 Note

The test recipes need a helper change: `_stories` (`tests/skills/iteration_plan/test_rulings.py:577-603`) takes only `needs`, defaults to `org-admin` and writes both stories into one `Status: complete` file; the size L case needs `needs` none and a size override, and Task 2 needs stub files and a second filled file.

### F-4 Note

The plan cites the code-set test at line 215; the `def` is at `tests/skills/test_iteration_plan_protocol.py:214`.

### F-5 Note

The `_live` docstring (`scripts/iterplan.py:1733-1734`) says "until the map is rebuilt or a ruling is added"; slightly stale after M-3, the source does not ask to change it.

### F-6 Note

`iterplan.py:2154`, `2303` and `scripts/lib/apply.py:71` test for the token `plan-writes` in the reason; the new message must not put it in backticks.

## What was checked

See `artifacts/tier1-card.md`.
