# Revision 1 log

- old package: TASK-WF-issueBody-20261216-203255
- new package: TASK-WF-issueBody-20261216-214655
- old plan sha256: 0db4339a17f056aed935131d8eef9631d48f862430d49ec5fe3122605440334e
- review report: .dev/reflect/pre-issueBody-20261216203643/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "reviewer-1:F2", "action": "applied", "reason": "Edited the Task 2 acceptance criterion 2 hunk (jq wrapper in repo.bin_dir failing only the call that binds subs, asserting the matching-rows refusal and exit 1, noting read_subs refuses non-JSON first) and the Task 3 last acceptance criterion hunk (wrapper failing only the final computation call, asserting the computing-the-statuses refusal and exit 1)."}
{"id": "reviewer-2:F1", "action": "applied", "reason": "Added one new final acceptance bullet in the Task 5 hunk naming make lint, uv run pytest -q, make sync-dev and make verify-sync, with failures compared against a clean origin/integration checkout."}
```
