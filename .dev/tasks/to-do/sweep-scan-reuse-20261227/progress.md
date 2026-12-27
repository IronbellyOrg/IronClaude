# Progress: sweep scan reuse

- Plan approved by the coordinator: sha256 feb88c81617e8f33b68593204003ca6acb518a4bbe18946a25189ceeda979f7a.
- Built the plan plus the coordinator's five additions (pane id check, strict terminal list, listing failure not saved, saved worker readings used when time is nearly out, old code version folders deleted).
- Change to the approved plan (coordinator yes, decide run 20261227T201657Z-scan-read-order): session logs are read before the worktree git status.
  Reason, measured 2026-12-27: as approved, 7 real runs stayed incomplete (about 625 logs unread; the last two took 98 s and 107 s); worker calls (51 s) and git status (38 s, load average 35 to 47) used the 90 s before any log was read.
  Trial of the change: run 3 complete in 59 s, run 4 complete in 52 s, 51 questions (14 before). In cold runs the worktree status is what is reported unread: 348 then 23 entries, 2 once caught up.
- "Failed or cut helper read" saves nothing: "cut" means stopped by the time budget. Reading the last 64 KB of a large helper log is the normal read and is saved.
