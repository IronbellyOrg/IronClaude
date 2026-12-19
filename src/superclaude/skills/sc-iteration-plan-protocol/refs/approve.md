# Wave 10: Live check and approval

An approval is the person's go: without it nothing is written to any board. Order, each verb with `--run <run dir>`:

1. `live`: one fresh read-only look at GitHub. A difference from the earlier read is `E-ITER-LIVE-DRIFT`: rebuild from the wave the drift touches.
2. `plan-writes`: plans the board writes from the newest live read. A set value that the release may not write over is left alone, and the brief lists it.
3. The plan review: `refs/review.md`, target `plan`.
4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv`, bound to the plan hash. Give `--at` as an ISO time with `Z` or an offset.

The brief is built from `templates/build/approval-brief.md`; show it to the approver with the plan code.

## The approval line

`approved ap-<run id>-plan-<plan code>`, optionally followed by, in this order, `without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings <links|plan>:L<n>[,...]`. It counts only from the approver's own chat message (`--channel chat`) or a coordinator's recorded relay that quotes it exactly (`--channel relay` with `--relayed-by`). A line from another person, for an old plan code, or after the plan review went stale is refused: read the brief again.

If the approver asks for changes instead, record them as rulings and run the waves they feed again; a change of the plan makes an earlier approval stale.
