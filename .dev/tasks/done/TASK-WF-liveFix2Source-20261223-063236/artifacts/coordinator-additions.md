# Coordinator addition to the approval (received 2026-12-23T06:42Z, during the run)

Quoted: "one addition to the 1599 approval: four Medium findings of the re-review are open (F-04, F-05, F-06 and INV-002). Fix each inside the task it belongs to, that is authorized without a new plan review; one you cannot fix goes into the limits list of the pull request with its effect. The two that can cause extra wakes come first."

The plan text is not edited. Each finding is added to its task's brief:

- F-04 (stale settled flag, extra wake): Task 6. Refresh the stored flag on an unchanged row.
- INV-002 (worktree removal wakes on progress alone, extra wake): Task 6. A cleaned row's progress change sends no wake.
- F-05 (kept-copy conflict exemption belongs in classify, not classify_all): Task 4.
- F-06 (a first seed stores a silent worker without announcing it): Task 6. If it cannot be fixed, Task 8 lists it with its effect.
