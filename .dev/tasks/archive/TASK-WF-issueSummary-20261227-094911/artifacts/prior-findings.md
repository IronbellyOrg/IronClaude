review: 3 of 4

B1: resolved.

## Blocking
- F1 Blocking (Decision): Task 7's `blocked` state reads the observer row's Orca outcome, which the observer fills only from the full `worker-list` reply. src/superclaude/cli/observe/adapter.py:29 omits `--full`, src/superclaude/cli/observe/parse.py:375-377 rejects a reply without `page`, and src/superclaude/cli/sweep/ledger.py:309 records that the concise reply of Orca 1.4.295 has no `page`. Fix in the plan: add `--full` to `WORKER_LIST_TEMPLATE` (a read-only flag the sweep already passes), and update the adapter's pinned command test.

## Notes
- N1: the label "; B1" is left in Task 7.

## Findings block
```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"Orca outcome on the observer row itself","refs":["REQ-1173002"],"claim":"Live failed or stopped workers never show as blocked because the observer cannot read the concise Orca reply."}
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","anchor":"not the sweep's `result`; B1","refs":[],"claim":"A review label remains in the plan text."}
{"prior":"B1","status":"resolved"}
```
