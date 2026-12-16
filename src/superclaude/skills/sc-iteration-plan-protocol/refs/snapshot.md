# Wave 1: Snapshot and state of work

Three verbs, in this order, each with `--run <run dir>`:

1. `pull`: reads every configured repository and the Project and counts again live. Only when the counts agree does it write the snapshot and the key files. On a mismatch it reads once more by itself; a second mismatch is `E-ITER-SNAPSHOT-COUNT`: run `pull` again.
2. `carryover`: writes `carryover.tsv`, one row for each open in-scope issue that was on the board in the ending iteration, with what remains when its closeout note says `not_done`.
3. `ongoing`: writes `ongoing.tsv`, which says for each open in-scope issue whether work on it was picked up.

Every call of this wave only reads GitHub. `pull --refresh` is not built in this version. The stops of this wave are in the error table of `SKILL.md`.
