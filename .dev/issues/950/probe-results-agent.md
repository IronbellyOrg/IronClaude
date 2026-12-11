# Issue 950: hook probe results (2026-12-08)

One throwaway worker (task task_3405ee865d2b, dispatch ctx_9cd260133f4d, run run_194a4f5c4a71, worktree issue-950-probe), started by COORD-IronClaude. The guard ran in log mode. Raw watcher log: /tmp/ic950-probe/watch.log (temporary).

## What changed under ~/.claude

- Backup: /home/coder/.claude/settings.json.bak.20261208T185517Z
- Added: ~/.claude/hooks/worker-stop-guard.sh (755, sha256 463f1726f53ba06f4ddf2868a114ab7ad2865de4be4f3b1e581f005e3b29138f, equal to the repo copy) and one Stop entry `{"type":"command","command":"~/.claude/hooks/worker-stop-guard.sh","timeout":5}` after the Orca Stop hook. A sorted-JSON diff showed only that entry. No mode file.
- Not installed on purpose: estimate-agent-guard.sh, the session-init.sh SessionStart entry (the full installer would have added both).
- Undo: `cp -p ~/.claude/settings.json.bak.20261208T185517Z ~/.claude/settings.json; rm -f ~/.claude/hooks/worker-stop-guard.sh; rm -rf ~/.claude/state/worker-stop`. If settings changed after 18:55Z, use `jq 'del(.hooks.Stop[-1])'` instead of restoring the copy.

## Answers

| | Question | Answer (observed) |
|---|---|---|
| a | Does the row leave `dispatched` after worker_done? | Yes. pending 18:56:56, dispatched 18:57:01, completed by 18:57:14. `completedAt` equals `capabilityRevokedAt` equals 2026-12-08T18:57:10.786Z; worker state succeeded, stage settled. The worker's Stop row is 18:57:12Z, after completion, so it logged `row_not_open` and allowed. UNVERIFIED: whether worker_done itself or the coordinator's ack set `completed`. |
| b | What does a fenced worker's row show? | NOT OBSERVED. `worker-abandon` on the already settled dispatch returned alreadySettled=true, processAction=none and changed no dispatch field. Afterwards `worker-show` gave terminalState null while `worker-list` still gave reclaimable (the two disagree). A fenced and still running worker needs a second throwaway fenced while it runs. Note: `capabilityRevokedAt` is also set on a normal completion, so a set value alone does not mean fenced. |
| c | Does the hook subprocess reach orca? | Yes. 17 of 17 rows: orca_exit 0, orca_on_path yes. elapsed_ms min 236, median 294, max 2488 (the per-call limit is 2500). |

## Log summary (17 rows, 18:55:46Z to 19:04:10Z)

16 rows `no_row` (people and coordinators with an Orca terminal; correctly not workers), 1 row `row_not_open` (the probe worker, settled). 0 rows with identity yes, 0 would-block, 0 blocks. Every decision is allow; stdout stayed empty.

## What this does and does not settle (after probe 1 only; the positive case is answered in probe 2 below)

- Settled: the hook subprocess can call Orca; a worker that reported and then stops is read as settled; non-workers are not touched.
- Not settled: the positive case (a worker that stops while its row is still `dispatched`) and the fenced-while-running case. No identity-yes row exists yet, so the blocking path has no live evidence. Those two need a second throwaway worker each (or one that is fenced while running and one that ends its turn without worker_done).

## Probe 2: a worker that stops without worker_done, then is fenced while running (2026-12-08)

Started by the coordinator: task task_661c0109763f, dispatch ctx_2d955dfbb1e4, started 19:07:21Z. Its spec: run `sleep 80`, then end the turn WITHOUT worker_done. The coordinator fenced it with `worker-abandon` while its row was still `dispatched`. Raw watcher log: /tmp/ic950-probe/watch2.log (temporary).

Timeline (UTC, observed):

| Time | Event |
|---|---|
| 19:07:39 | Stop row 1 of session fc238cf7: identity yes, `open_dispatch`, task_id and dispatch_id logged, orca_exit 0, 349 ms, decision allow (log mode) |
| 19:07:41 | First watcher read of `worker-show`: dispatched, worker ready, stage input_accepted |
| 19:08:02 | After `worker-abandon`: dispatch `failed`, lastFailure `abandoned`, capabilityRevokedAt = completedAt = 19:08:02.490Z, worker state abandoned. `worker-list` row: dispatchStatus failed, workerState abandoned, terminalState retained (`worker-show` shows terminalState null) |
| 19:09:01 | Stop row 2 of the same session: identity unknown, `row_not_open`, orca_exit 0, 338 ms, decision allow |

Answers:

| | Result |
|---|---|
| Positive case | OBSERVED. A worker that stops while its row is `dispatched` is logged identity yes with both ids. Row 1 is a Stop 18 s after start, before the planned `sleep 80` ended. UNVERIFIED why it fired then (an early turn end, or a stop while the sleep ran in the background); the worker's transcript was not read. |
| Fenced (b) | The row after a fence is `failed` / `abandoned`, with the same capabilityRevokedAt = completedAt shape as a normal completion. The hook treats it as not open (`row_not_open`) and allows. A fenced worker is therefore indistinguishable from a settled one by the `worker-list` status alone; only `dispatchStatus` `failed` and `workerState` `abandoned` versus `completed` and `succeeded` tell them apart. Both allow, so no extra rule is needed for the fenced case in a worker-list based guard. |
| Log mode | The log has no would-block marker: every row is `decision: allow`. A blocking build must compute would-block itself (identity yes and no allow rule). |
| Caveat | The abandon came about 23 s after start, not the planned 35 s, and after row 1; the fence therefore did not meet a Stop on a still-open fenced row. The only still-open Stop observed is row 1, which was not fenced. |

Totals after probe 2: decisions.jsonl has 24 rows from 18:55:46Z to 19:10:08Z, every orca_exit 0, 2 rows `row_not_open`, 1 row `open_dispatch`, 21 rows `no_row`; 0 blocks.

### Probe 2: what the hook saw, fenced signal, would-block (added at the coordinator's request)

Exact rows (mode log, mode_source default, decision allow, blocks null in both):

| Time | task_id / dispatch_id | identity | identity_reason | signals settled, fenced, pending_ask, interrupt |
|---|---|---|---|---|
| 19:07:39Z | task_661c0109763f / ctx_2d955dfbb1e4 | yes | open_dispatch | all `unknown` |
| 19:09:01Z | null / null | unknown | row_not_open | all `unknown` |

- **Fenced signal:** none ever showed. The hook does not compute one: in all 26 log rows to 19:11Z `settled`, `fenced`, `pending_ask` and `interrupt` are `unknown` (script lines 352-353 write those literals). The fence is visible to the hook only as the row turning `failed`, which gives `row_not_open` and no ids.
- **Would the hook have blocked at 19:07:39Z in enforce mode?** The hook has no would-block logic. `decision` is the literal `"allow"` (script line 355), `blocks` is `null`, nothing is ever printed to stdout, and `enforce` is only parsed and logged (script header lines 2-9; `tests/hooks/test_worker_stop_guard.py::test_enforce_mode_never_blocks`). So the hook itself would have allowed at 19:07:39Z in every mode. Design opinion, not observed: under the design's rule B1 (identity yes, no worker_done, no allow rule matched) a finished block path would have blocked that Stop, which was a real mid-run turn end of an unfinished worker, the case the issue targets.
- **Both rows have no ids on the second Stop:** the guard logs task_id and dispatch_id only while the row is open, so a late Stop of an abandoned worker cannot be tied to its dispatch from the log row alone (the session_id matches: fc238cf7).
