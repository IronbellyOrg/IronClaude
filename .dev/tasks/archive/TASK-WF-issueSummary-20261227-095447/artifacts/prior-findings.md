review: revision after the observed result

## Blocking
- F1 Blocking (Decision): the plan must use the observed reply shape. Observed read-only at 09:53Z and relayed by the coordinator (message msg_f1100988aa0a): `worker-list ... --limit 1 --full` is accepted; its reply has `result.page` = {limit, total, hasMore, nextCursor} and each row has `projection.outcome`. Without `--full` the reply has no `page` and rows carry a top-level `outcome`. Fix: in Task 7 replace the sentences about reading the short reply with: add the read-only `--full` flag to `WORKER_LIST_TEMPLATE` in src/superclaude/cli/observe/adapter.py, adjust the fixed 5-item template checks there to match, update the pinned command tests in tests/observe/, and leave src/superclaude/cli/observe/parse.py unchanged.

## Notes
- N1: remove the review labels "B1" and "(F1)" from the plan text.

## Findings block
```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"reply without a","refs":["REQ-1173002"],"claim":"The plan must use the observed reply shape."}
```
