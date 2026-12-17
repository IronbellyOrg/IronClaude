# Wave 11: Apply to the board

`apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back; `ready-check` then asks, for each story whose `approved` row last ended `verified`, whether the watcher would start it. After a repeat of `apply --approved` that row reads `already-correct` and the story is left to a person, so run `ready-check` after the run that verified the rows.

Order, each verb with `--run <run dir>`:

1. `live`, then `plan-writes`: the newest live read must be later than the approval and `apply-plan.tsv` current, else `E-ITER-LIVE-STALE`.
2. `apply` with no flag is the dry run.
3. `apply --approved <approval id>`: writes the approved rows in plan order and reads each back. A strict review row that is still unresolved raises the review cap wait (`refs/review.md`).
4. `ready-check`: reads only; it lists the stories the watcher would skip and the stories left to a person.

Each row of `apply-journal.tsv` ends in one of these states once it is settled: `verified` (read back as planned), `already-correct` (already the planned value, no call), `left-alone` (the plan marked it as set to another value), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission), `skipped-closed` (the issue is closed) or `failed`. Tell the person which rows did not end well. A repeat of `apply --approved` needs no new `live`.
