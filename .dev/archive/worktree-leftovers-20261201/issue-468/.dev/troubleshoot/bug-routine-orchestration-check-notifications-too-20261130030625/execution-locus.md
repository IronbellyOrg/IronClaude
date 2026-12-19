# Execution locus card (issue 468)

PRINT-SITE: the coordinator's chat/terminal input, as the line "You have 1 orchestration message. Run `orca orchestration check --run <run-id>`" (issue 468 body; transcript hits in `.dev/experiments/346-validation/phase1/scratch/i339_txt.tsv:917,944`).
RUN-SITE: pending-producers (the printing code is outside this repo; candidate found in the Orca checkout: `IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:92-118` and `.../mailbox-pointer-eligibility.ts:37-61`, executed inside the Orca desktop runtime process) @ Orca runtime (Electron main process), not the coordinator shell.
SAME-ENV: no (the symptom prints in the coordinator's terminal; the code that writes it runs in the Orca runtime; the repo under diagnosis only holds the coordinator's instructions)
OBSERVE-VIA: artifact-file (only captured transcripts and source reads; a live reproduction would need a running Orca Run, and re-run permitted: no new probe is authorized by this worker)
re-run permitted: unknown
runs-in=Orca runtime (producer) / coordinator session (consumer of the pointer)
