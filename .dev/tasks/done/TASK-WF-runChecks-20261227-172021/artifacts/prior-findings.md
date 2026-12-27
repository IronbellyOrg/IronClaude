review: 1 of 4

Coordinator's review of TASK-WF-runChecks-20261227-171222 (message msg_9a9b106864f8, 2026-12-27), written down by the worker session. Verdict: FAIL, not approved.
finding_counts: blocking 4, label_high 0, medium 0, note 0

F1 Blocking (Missing): plan line 92 and criteria 95-98 require only the three-hooks sentence in the result file. Fix: results-3-4.md states all nine narrowed readings, each with its figures: (2) check 3 draws from 373 of 524 merged pull requests, and pull requests that only add files are excluded although a new skipped test in one could be flagged, so reading 2 is worded that way; (4) other blocking hooks changed since 2026-10-28 are untested, for example file-edit freshness, question format, worker stop and recommend; (6) 20 of 27 hook cases get 300 seconds instead of 60, a coordinator ruling and not the owner's; (8) many true places in one change can dilute the false alarm percentage.
F2 Blocking (Missing): plan line 75: the first check may spend the whole remaining budget and leave the second unable to start. Fix: hold back the other check's minimum from the ceiling passed to the first.
F3 Blocking (Decision): read does not require a result row for every scored case. Fix: read stops, with no call, unless every scored case of the check has a row for the frozen round.
F4 Blocking (Missing): the plan does not say how a check ends when no rerun is allowed or affordable; part 06 requires PASS or FAIL. Fix: a check still incomplete then ends FAIL, labelled "not shown", with the shortfall.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "and for check 4 the sentence that it compares only three hooks", "claim": "The result file would not state the narrowed readings it rests on."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "calls `readers.read` with the remaining ceiling", "claim": "The first check can starve the second, which then gets no verdict."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "verifies the freeze, builds the items, prints the number of locations", "claim": "Readers could be paid for a run with missing cases."}
{"id": "F4", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "A check that ends `incomplete` is reported and waits for the coordinator's word on one rerun.", "claim": "A check can end with neither PASS nor FAIL."}
```
