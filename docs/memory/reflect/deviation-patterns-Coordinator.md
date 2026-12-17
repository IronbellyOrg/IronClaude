# sc:reflect deviation patterns (Coordinator)

## pre-TASK-WF-remediationSourc-20261210-203244-20261210203553
- date: 2026-12-10
- pattern: plan test instructions name an existing test helper without checking how it lays out data (padding written after the records, so a size-cut test loses the records under test)
- pattern: plan adds a key to a JSON shape but names only the schema test, missing other tests that compare the whole dict with ==
- pattern: plan constraint wording ("edit src/ only") contradicts the test files its own tasks add
- pattern: plan goal claims an end-to-end outcome (precheck exits 1) that depends on conditions outside the plan

## pre-TASK-WF-remediationSourc-20261210-214456-20261210214654
- date: 2026-12-10
- pattern: a "stays strict" guard keyed on a code path (joined rows) that production never reaches for the cases at risk; check the guard against live data, not only the code shape
- pattern: plan's acceptance test runs files that only mention the changed document in comments, not the tests that pin its wording
- pattern: a time-based rule ("long-idle") whose threshold is an unstated default (6 h sweep window)
