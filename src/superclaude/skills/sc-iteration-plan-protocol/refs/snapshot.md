# Wave 1: Snapshot and state of work

Three verbs, in this order, each with `--run <run dir>`:

1. `pull`: reads GitHub and writes the snapshot. When its counts disagree it reads once more by itself; a second mismatch is `E-ITER-SNAPSHOT-COUNT`: run `pull` again.
2. `carryover`: the carry-over of the ending iteration, with what remains when a closeout note says `not_done`.
3. `ongoing`: for each open in-scope issue, whether work on it was picked up.

When the issues change during the run, `pull --refresh` takes a new snapshot instead of a first one; see `refs/refresh.md`.
