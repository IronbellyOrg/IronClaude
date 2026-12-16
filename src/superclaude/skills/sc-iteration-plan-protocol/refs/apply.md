# Wave 11: Apply to the board

`apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back; `ready-check` then asks, for each story whose `approved` row ended `verified`, whether the watcher would start it. Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and never over a value that is already set. The exceptions are the Iteration that a `move` ruling names and a login that an `assignee-remove` ruling names; a Status of `Backlog` counts as not set. `Approved` is written only by the guarded function, only from the writer's account and last for its story.

Order, each verb with `--run <run dir>`:

1. `live`, then `plan-writes`: the newest live read must be later than the approval and `apply-plan.tsv` current, else `E-ITER-LIVE-STALE`.
2. `apply` with no flag is the dry run: it writes `apply-dry.md` and nothing to GitHub or to the journal.
3. `apply --approved <approval id>`: writes the approved rows in plan order and reads each back. A row of a kind that the approval line dropped with `without`, or that the config switched off, is not run.
4. `ready-check`: reads only, and writes `ready-check.md` with the stories the watcher would skip and the stories left to a person.

Each row of `apply-journal.tsv` ends in one of these states once it is settled: `verified` (read back as planned), `already-correct` (already the planned value, no call), `left-alone` (the plan marked it as set to another value), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission), `skipped-closed` (the issue is closed) or `failed`. Tell the person which rows did not end well. A repeat of `apply --approved` needs no new `live`.
