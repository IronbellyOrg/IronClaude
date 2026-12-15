# Wave 10: Live check and approval

This version reads GitHub, plans the writes and, after a yes, writes them with `apply --approved` (wave 11). An approval is the person's go: without it nothing is written to any board.

Order, each verb with `--run <run dir>`:

1. `live`: one fresh read-only look at GitHub. It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`. A difference from what the plan stands on is `E-ITER-LIVE-DRIFT` (exit 1): the message lists each difference. Rebuild from the wave the drift touches. `live --require-fresh` reads nothing and refuses with `E-ITER-LIVE-STALE` (exit 4) when the map or the rulings changed after the last live read.
2. `plan-writes`: writes `apply-plan.tsv`, one row per piece the release would set, from the newest live read. A row is a write (the observed value is empty, or for the Status `Backlog`), a re-read (already at the planned value) or a left-alone row (set to another value; it is never planned over and the brief lists it). Result: rows, writes, re-reads, left-alone, approved rows, deferred stories.
3. The plan review: `refs/review.md`, target `plan`.
4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses a stale live read or write plan (`E-ITER-LIVE-STALE`), an open blocking ledger row, or a plan review that has not passed (`E-ITER-REVIEW-STALE`, exit 4). A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash. It refuses a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`, exit 4): run `live` and `plan-writes` again, then `brief`.

The brief opens with the plan code, the models used and the reviewer-model choice. Its first sentence says what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.

## The approval line

`approved ap-<run id>-plan-<plan code>`, optionally followed by `without <kind>[,<kind>]`, `no-publish` and `accept-findings <target>:<ledger id>[,<target>:<ledger id>]`. It counts only from the approver's own chat message, their dashboard answer, or a coordinator's recorded relay that quotes it exactly (`--channel relay` with `--relayed-by`). Another person: `E-ITER-NOT-APPROVER`. A line for another run, a missing `approved`, or a relay without a name: `E-ITER-APPROVAL-REFUSED`. A line for an old plan code: `E-ITER-APPROVAL-STALE`; read the brief again.

## Ends when

`approvals.tsv` holds a row whose plan hash is the current one, or the changes the approver asked for are recorded as rulings and the waves they feed run again (gates G11 live check and G12 approval).
