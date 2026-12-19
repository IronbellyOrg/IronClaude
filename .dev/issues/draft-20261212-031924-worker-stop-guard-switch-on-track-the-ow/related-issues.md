# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #716 | Related | Both concern workers stopping without reporting. C12 requests coordinator-side detection and recovery, not activation of the worker Stop hook or its enforce-mode exceptions. | "Worker Stop guard switch-on" | "The coordinator detects a worker that has exited, gone silent or stopped without `worker_done`" |
| #655 | Related | Closed; its broader orchestration design covers worker reporting and settlement, but does not request this Stop-hook switch-on or its enforce-mode allowance checks. Its shadow run concerns the issue poller, not the hook. | "confirm that settled and fenced workers are allowed in enforce mode." | "a valid `worker_done` settles the Task; each settled worker is reused, retained or released" |
| #918 | None | Closed; concerns sources for a watcher claim's level and stage, and visibility of uncertain launches. It does not cover Stop-hook activation or settled/fenced-worker allowances. | | |
| #992 | None | Concerns a shared review panel and its callers. Its default-engine changes and gates are separate from worker Stop-hook enforcement. | | |
| #1305 | Overlap | Closed; already requires settled/fenced allowances and tests, and names the 24-hour trial and owner-controlled flip. However, it explicitly excludes the flip from its scope. Tracking post-shipment activation and the live check adds work beyond this dormant-build issue; the suspected allowance defect remains unverified. | "confirm that settled and fenced workers are allowed in enforce mode." | "Person sessions, coordinators, subagents, settled or fenced workers, `stop_hook_active`, and any Orca error, timeout or missing CLI are allowed in `enforce`;" |
| #1309 | Duplicate | Closed as a duplicate of #1305; its body already requests log review, an owner decision before activation, a recorded log-only-then-enforce live run, and settled/consumer_fenced allowances. It does not specify a 24-hour trial, but that duration narrows the same rollout outcome. Closure does not prove those outcomes shipped. | "the flip of the guard from log to enforce mode and the live check afterwards, and confirm that settled and fenced workers are allowed in enforce mode." | "a live log-only-then-enforce run is recorded, and the kill switch (mode file `off`) restores no-op behaviour." |
| #717 | None | Concerns issue-watcher polling, launch guarantees and watcher rollout checks. Its 24-hour shadow run is not the worker Stop guard's log trial, and it does not request the enforce-mode allowance checks. | | |

## Recommendation

comment on #1309 instead, because its closed body already requests the rollout and allowance outcomes. State that #1305 covers the allowance requirements but explicitly excludes the enforce flip; the 24-hour post-shipment trial and suspected unverified gap clarify outstanding work rather than establish a different outcome from #1309.

## Dependencies

None

## Unjudged

None
