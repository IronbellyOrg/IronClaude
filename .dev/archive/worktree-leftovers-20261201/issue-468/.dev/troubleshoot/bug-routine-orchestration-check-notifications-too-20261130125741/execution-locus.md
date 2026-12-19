# Execution locus card (issue 468, run 2; re-derived this run)

PRINT-SITE: the coordinator's chat/terminal input, as the line "You have N orchestration message(s). Run `orca orchestration check ...`" (issue 468 body; captured transcript turns in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/13857fc3-5361-469e-ac84-7b1752b69f87.jsonl, 139 turns).
RUN-SITE: pending-producers (the printing code is outside this repo; candidate in the Orca checkout, commit dc57b3d6e8: `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64-70`, executed in the Orca desktop runtime process) @ Orca runtime (Electron main process), not the coordinator shell.
SAME-ENV: no (the symptom prints in the coordinator's terminal; the writing code runs in the Orca runtime)
OBSERVE-VIA: artifact-file (saved coordinator transcripts and source reads; no live Orca Run is driven by this worker)
re-run permitted: unknown
runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)
