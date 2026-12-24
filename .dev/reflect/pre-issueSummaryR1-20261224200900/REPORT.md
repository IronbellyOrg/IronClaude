# Plan review: TASK-WF-issueSummaryR1-20261224-200650

## In plain words

Background: the second plan for issue 1699 was checked by two reviewers and a merge debate.
What each answer does: No answer needed.
Risks: one rule in Task 7 would break two existing tests.

## Verdict

FAIL. Tier 2. Merge convergence 0.82. Blocking 1 (B1), Medium 11, Note 2. Findings, evidence and fixes: adversarial/merged-verdict.yaml.

## Findings block

```findings-v1
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "a row that the slot's changes do not name takes the live baseline record", "refs": ["REQ-1699003"], "claim": "The rule as written breaks existing tests in test_changes.py."}
{"id": "B2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Else (first sight): one `worker-show --json --full`", "refs": [], "claim": "A Run that left the ledger and returns through a task change is dated by its old Dispatch; if the previous ledger was built with the new rule and lacks the Run, use the build time."}
{"id": "B3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Else the previous entry has a different `state`: the build time", "refs": [], "claim": "A previous entry without state or a readable last_active_at must count as first sight; test with an old-format ledger."}
{"id": "B4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A worker that is running (liveness `live` and outcome `in_progress`)", "refs": [], "claim": "For read order and the reserve, in_progress and not exited must count as running; dating keeps live."}
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "below which no further `worker-show` of a worker that is not running is started", "refs": [], "claim": "The reserve skip must record budget.budget_reason() and be tested."}
{"id": "R2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Store `state`, a fingerprint of its Task ids and statuses", "refs": [], "claim": "Name where liveness and outcome sit in concise rows (top level) and full rows (projection); a missing outcome is not running; test with the short capture."}
{"id": "R3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Fetch its worker rows (`_fetch_workers`) if the build has not fetched them already.", "refs": [], "claim": "A failure of these extra worker reads must be caught: keep the Run with its earlier date, else the build time."}
{"id": "R4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "objective `COORD-<main checkout folder name>`", "refs": [], "claim": "The rest of the program names the coordinator Run by the origin repository name; keep every COORD- Run from the cutoff so a different folder name loses none."}
{"id": "Q1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "For a Run that `decide` keeps and that got no `last_active_at` from Orca's times:", "refs": [], "claim": "A Run with an old readable Orca time is not checked for running workers; check those in the build too and update test_workers_not_fetched_for_runs_already_in."}
{"id": "Q2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "or a `TaskStop` call.", "refs": [], "claim": "Only a successful stop result, or an is-not-running error, ends a job; test a rejected stop."}
{"id": "P1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "read the skipped part line by line for the same start and end markers", "refs": [], "claim": "The skipped part must also be searched for wakeup, cron, fired scheduled task and worker-start markers."}
{"id": "P2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so the transcript and worktree reads keep time", "refs": [], "claim": "List calls and worktree reads can still use up the time before the transcripts; the reserve must hold against them or transcripts be read earlier, and the fake clock charge git calls."}
```
