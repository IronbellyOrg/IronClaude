## Owner decisions on the design for #698

The owner answered "Yes to all" in chat on 2026-11-29 to the four decisions assumed by the design (`.dev/issues/698/design.md`, section 1):

1. Release protection: check a live approval row inside `release()` (option b) and describe the launch-level guard as a seatbelt, not a control (option d). **Yes.**
2. Approvers: approvers file only; the assignee clause is removed. **Yes.**
3. The pipeline subtracts `approval_excluded_ids` from the approvers, as the watcher does (2a). **Yes.**
4. "Assigned at the time of approval" (2b) is recorded as a later option only, not built now. **Yes.**

Nothing is implemented yet. The next step is a plan and then implementation, started by the owner.

<!-- sc:issue:owner-decisions -->
