# Wave 1.5 Branch C (semantic restrictions), returned by troubleshoot-analyst, persisted on receipt

degraded: true (Augment returned nothing relevant; Grep + Read)

Key rows (full list returned by the worker, verbatim quotes):

- src/superclaude/core/WORKER-CONTRACT.md:153 (ask-net mechanism) — "Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`, which is more often than the 10 minute delivery limit needs), and never a Monitor or a wait held in one session's memory."
- src/superclaude/core/WORKER-CONTRACT.md:155 (who creates it) — "`superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat."
- src/superclaude/core/WORKER-CONTRACT.md:157 (precheck) — "**The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing."
- src/superclaude/core/WORKER-CONTRACT.md:158 (lapse) — "when it reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`."
- src/superclaude/cli/asks/net.py:81 — "existing job that is disabled is reported (``enabled`` false), never switched on here."
- src/superclaude/cli/asks/relay.py:206 — "The precheck exit code: 0 to run the relay agent, 1 only when a complete scan found nothing."
- src/superclaude/cli/asks/relay.py:216 — "return 0  # fail open: an error is never \"nothing to relay\""
- .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md:236 — "A non-zero precheck exit, an error or a timeout skips the run (`skipped_precheck`, from `--help`), so the paid agent starts only when there is something to relay."
- .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md:259 — "**M2 acceptance fails** if stopping or deleting the job leaves no independently visible last-success and expiry evidence, or if a failed or partial scan refreshes the success time."

Gap: no clause says who may disable or remove the automation.
