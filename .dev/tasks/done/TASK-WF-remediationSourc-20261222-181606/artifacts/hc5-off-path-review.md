# HC5 off-path review record (issue 1620)

This file answers the plan's pipeline hardening check HC5 (`## Pipeline Hardening` block of the plan: `pipeline_hardening_verdict: blocked`, `waiver_status: none`). It never changes that verdict: a blocked closure is not re-greened here.

off_path_review_decision: required
waiver_status: none

## Why an off-path review is required

The change controls a halt and restart decision (S8, L4 and the exit check of WC-6 decide between restarting a worker and reporting to the person), and it adds a display note to a classifier whose output other layers read (the change watcher's `UNREAD_NOTES` handling, issue 1443). Both match the rule of `pipeline-hardening-closure.md` (HC5): a change that controls HALT, WARN or CONTINUE, and a sibling layer with its own contract. No waiver is given or needed.

## Who performs it

- Each of the nine per-task reviews of this run is a fresh read-only reviewer that did not write the change and was not given the implementer's report.
- The managed FINAL review at the archive gate is a fresh independent reviewer of the whole package and its delivery files.

## Record

- Per-task reviews 1 to 8: no blocking finding; the only recorded findings are the notes in `./artifacts/retries/T3/notes.md` and `./artifacts/retries/T8/notes.md`.
- Task 9 review and the FINAL review: recorded in the ledger `./progress.md` (the `T9:` complete line and the `FINAL:` line); the FINAL result is added below after the archive gate ran.

## FINAL review result

The fresh archive-gate FINAL review returned pass on the state digest c3e46488e8b813a950e298465ff13aa4528d242972dc6b87fbe912964382b805, with no blocking finding. It agreed with decision required and no waiver. It left these off-path risks, none of them blocking, for follow-up:

- No test covers that the change watcher holds a contradicted exit (class could not determine) for its 10 minute delay instead of waking at once as a proved stall.
- The refused-report notice is tested only as far as the inbox source keeping the message; no test covers its announcement by the change watcher, and the coordinator side is contract text only.
- A governed worker reads WC-22 only through the contract: the launch prompt and the worker brief are unchanged on purpose.
- The sweep note counts every timestamped record after the close (queue-operation records included), so a nudge typed after the close can flag a row whose agent wrote nothing; this is documented in the classify.py comment and pinned by a test.
- docs/developer-guide/sweep-engine-runbook.md describes the exited note and does not mention the new one; it is outside the plan's file list.
- Sign (b) of the exit check assumes the coordinator's read-only process listing is allowed by its launch-level guard; this was not verified.

The plan's recorded Pipeline Hardening verdict stays blocked with waiver none.
