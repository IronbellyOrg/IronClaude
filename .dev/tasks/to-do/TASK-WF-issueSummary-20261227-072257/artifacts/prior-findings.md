Coordinator review of plan-sha256 604b9235: FAIL, three blocking faults (brief of task_9ec7f543eb5a). One more surgical fix ordered, owner approvals decided by run 20261227T072245Z-1968-fifth-fix.

- C1 Blocking: owning a log folder reads all its logs on every access; the check refuses the own project or times out and allows.
- C2 Blocking: worker-start --worktree new-top-level or active, and --repo id: or name:, are refused as unknown.
- C3 Blocking: worker-start --terminal or --retry-of without --worktree is judged by the caller's folder.
- Also: list the Monitor tool as a known gap.
