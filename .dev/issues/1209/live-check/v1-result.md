# Issue 1209, live check V-1 (recorded 2026-12-12 by the coordinator)

Steps from `.dev/tasks/done/TASK-WF-designSpecRev1-20261211-180859/artifacts/pr-notes.md`, section 2, run on the test Run `run_611d3880a358` (created for this check, objective "Issue 1209 live checks V-1 and V-2 (test Run, disposable workers only)").

## Step 1: `orca orchestration run-current --json`

`.result.run` fields: `id` (the Run id, here `run_611d3880a358`), `objective`, `coordinator_handle`, `consumer_generation`, `legacy`, `created_at`, `updated_at`. The field that holds the Run id is `.result.run.id`.

## Step 2: `orca orchestration worker-list --json`

`.result.scope.source` is `bound` and `.result.scope.run` is `run_611d3880a358`. The list had 0 rows before the first worker started, so only this Run's rows are listed. Top-level keys of `.result`: `counts`, `page`, `scope`, `workers`.

## Step 3: one disposable settled test Dispatch

Worker started with `worker-start --spec ... --worktree new-child --name 1209-v1 --agent claude`; it reported `worker_done` with no work.

Before the release (Dispatch `ctx_39dbda1d87db`, Task `task_8ef58a0ea538`):

| Field | Value |
|---|---|
| Task status | `completed` |
| `dispatchStatus` | `completed` |
| `workerState` | `succeeded` |
| `terminalState` | `reclaimable` |
| `resource.releaseState` | `not_requested` |
| `projection.nextAction.kind` | `release` |

`orca orchestration worker-release --dispatch ctx_39dbda1d87db --json`: exit code 0, `state: released`, `processAction: closed_agent_terminal`, `archive: {source: transcript, status: captured}`.

After the release:

| Field | Value |
|---|---|
| `terminalState` | `released` |
| Row still in the list | yes |
| Task status | `completed` |
| `dispatchStatus` | `completed` |
| `resource.releaseState` | `released` |

## Step 4

Not recorded yet, because V-2 has not run. It is to be recorded in the V-2 record: the `dispatch=` value of closeout's `TASK` line before closeout's own write.

## Side observation (issue 1305)

The worker Stop guard was in enforce mode during this run. Its row for the worker's stop at 2026-12-12T22:29:21Z is `decision: allow`, `identity_reason: row_not_open`: the guard did not block a worker whose Dispatch had already settled.
