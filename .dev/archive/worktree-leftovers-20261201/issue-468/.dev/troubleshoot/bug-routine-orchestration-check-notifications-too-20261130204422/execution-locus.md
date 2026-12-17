# Execution locus (run 3, issue 468)

PRINT-SITE: the coordinator's terminal (the "You have N orchestration message(s)" prompt) and the coordinator's printed replies (DONE / NEXT tables), as seen in transcript f4243508-2d34-4861-b95b-8a2108d737b0.jsonl.
RUN-SITE: /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64 (prompt queued only when no waiter covers the type) @ the Orca main process (outside this repo); the printed tables come from the coordinator model following src/superclaude/output-styles/pragmatic.md:22 @ the coordinator Claude session.
SAME-ENV: no (the contract in this repo is prose read by the coordinator session; the producer of the prompt runs inside the Orca app).
OBSERVE-VIA: artifact-file (saved transcripts, capture logs peek-log.jsonl and wait-log.jsonl; no live re-run permitted from this worker).
re-run permitted: no (this worker may not message other sessions or run the coordinator's loops).

Rule consequence: every card carries `runs-in=Orca main process` (prompt) or `runs-in=coordinator Claude session` (printed table).
