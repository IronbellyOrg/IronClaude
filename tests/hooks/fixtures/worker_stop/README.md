# worker_stop fixtures

Fixtures for the worker Stop guard (issue 950), `tests/hooks/test_worker_stop_guard_identity.py`.

## orca-worker-list.json

Origin: the SHAPE is CAPTURED from a real read-only call, `orca orchestration worker-list --limit 100 --json`, paged with `--cursor` until `result.page.hasMore` was false, on 2026-12-03 (8 pages, 769 rows). Every VALUE in the file is synthetic: ids are fixed fakes of the real shape, `projection` and `resource` are empty objects (the guard never reads them), and no path, name or free text from the real answer is kept.

Shape the guard reads: top level `ok` (boolean); `result.workers` (array, newest first per `worker-list --help`); each row has `agentTerminalHandle` (`term_` plus a UUID), `dispatchId` (`ctx_` plus 12 lowercase hex), `taskId` (`task_` plus 12 lowercase hex), `dispatchStatus`; `result.page` has `limit`, `total`, `hasMore` (boolean) and `nextCursor` (opaque string, passed back as `--cursor`).

Fixture rows: row 1 is open (`dispatched`, `ready`, `active`); row 2 is closed (`completed`, `succeeded`, `released`); row 3 is closed (`failed`, `failed`, `retained`).

## Observed status values (2026-12-03, 769 rows)

| dispatchStatus | workerState | terminalState | rows |
|---|---|---|---|
| dispatched | ready | active | 1 |
| completed | succeeded | released / reclaimable / retained | 451 / 73 / 131 |
| completed | unsupervised | retained | 4 |
| failed | failed | released / reclaimable / retained | 62 / 3 / 18 |
| failed | stopped | released / retained | 3 / 16 |
| failed | abandoned | released / retained | 1 / 6 |

Open dispatch: `dispatchStatus` equal to `dispatched` (OBSERVED: the one live row on the day of capture, and it was the first row of the first page, so it is also consistent with "newest first"). Closed: `completed` and `failed`. No other value was seen. A status that appears later and is not `dispatched` is treated as not open by the guard (UNVERIFIED which other states exist, for example a dispatch that has not started yet).

Other facts, all OBSERVED on the same day: 769 of 769 `taskId` values match `^task_[0-9a-f]{12}$` and 769 of 769 `dispatchId` values match `^ctx_[0-9a-f]{12}$`; every handle matches `^term_[0-9a-f-]{36}$`; 9 handles own more than one row, so the guard must let the newest row for a handle decide. The order claim "newest first" comes from `worker-list --help`; row timestamps were not available to confirm it independently (UNVERIFIED beyond the help text and the position of the open row).
