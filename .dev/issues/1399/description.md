# Description given to /sc:issue --create

After a workspace restart the standing coordinator is not resumed and coordinator sessions multiply.

Seen 2026-12-15 on the ironflow-gd workspace (owner's screenshot): a proper coordinator session COORD-ironflow-gd was running before the restart; it was not resumed, a new session COORD-ironflow-gd-2 was started instead, and then a new Claude session (labels Coordinator-run-superclaude...) appeared in the Coordinator worktree every 5 minutes.

Also seen on the IronClaude workspace 2026-12-13/14: restart at 20:25 UTC, coordinator-ensure launched a fresh coordinator at 20:40, then old coordinator tabs were resumed hours later (22:41, 01:53, 16:39) and the Coordinator worktree reached 22 connected Claude sessions; coordinator-ensure only logs "WARN n connected Claude sessions ... close the extras by hand".

Two producers found so far:
1. /usr/local/bin/coordinator-ensure step 3 (cron every 5 minutes, Coder template templates/VSCode-AIDev02/image/bin/coordinator-ensure) starts a fresh session with `orca agent launch` after 600 s without a connected Claude terminal, without resuming the saved COORD session (Coder issue 531). When Orca pauses automatic work after an unclean host death (daemon log `automatic-work-paused`, reason `unclean_host_death`), the old tab is not back within the grace.
2. The Orca automation `ironclaude-ask-net` (prompt "Run: superclaude asks relay --send", rrule */5, workspaceMode existing in the Coordinator worktree, reuseSession false) starts a brand-new Claude session in the Coordinator worktree on every run, and those sessions are counted as connected coordinator sessions by coordinator-ensure's live_sessions().

Owner's desired behaviour, verbatim (2026-12-15):
"The desired behavior upon restart is that the previous COORD session is resumed, NO new sessons are created if a COORD session already exists, if no previous session exists then one is created
There is a hard limit in place on how many sessions can be automatically created by this automation, that limit is 1 and then that session must be re-used, but that is only if there is no previous COORD sesion
In addition, the coordinator session must take ownership over ALL worktrees
All worktrees must be under the run that that coordinator owns.
Everything must be consolidated upon restart, if it wasn't consolidated already"

Related: Coder 516 (standing coordinator), Coder 531 (resume instead of fresh start), Coder 552 (duplicate sessions, naming), IronClaude 925 (COORD naming in ccsession-orca), IronClaude 1210 (Sweep Engine replaces the ask net).

Evidence: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/ (tier1-observation.md, producers.md, wave1_6-branch-A.md, wave1_6-branch-B.md, doc-context.md).

Owner's added instruction, verbatim (2026-12-15, same chat):
"Make all of these issue sub-issues of this new umbrella issue.  We need to fix them all in the same branch and close them all.
The acceptance criteria is that I, in this workspace, with all of the worktrees and sessions that I have, can restart this workspace and have THIS session be resumed, owning all worktrees and everythign consolidated under it's run"
("these" = Coder 531, Coder 552 and Coder 516. "THIS session" = the IronClaude coordinator session in /home/coder/workspaces/worktrees/IronClaude/Coordinator, ccsession label Coordinator-1213-204041-06d1, Claude session 2471fb62-497b-40bb-8f15-efa296348b43.)
Note: coordinator-ensure lives in the Coder repo (templates/VSCode-AIDev02/image/bin/coordinator-ensure), while the ask-net automation and the coordinator rules live in IronClaude, so "one branch" needs either the ensure logic moved into IronClaude (a superclaude verb the Coder script calls) or a paired Coder change.
