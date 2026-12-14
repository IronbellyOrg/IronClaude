# Wave 1: Snapshot and state of work

Three verbs, in this order, each with `--run <run dir>`:

1. `pull`: reads every configured repository (open issues, plus the pull requests that are open or were merged since the ending iteration began) and the Project's items, then counts again live. Only when the second count agrees does it write `snapshot/<stamp>/`, `keys.tsv`, `known.tsv`, `board.tsv`, `blocked-by.tsv` and, last, `snapshot/current`. A failed or partial pull leaves the earlier snapshot current. A count that disagrees is `E-ITER-SNAPSHOT-COUNT` (exit 1): run `pull` again.
2. `carryover`: from the current snapshot, finds the issues carried over from the ending iteration and writes `carryover.tsv`. For an issue whose comments hold a closeout not-done note, it copies the "What remains" list and the "Why" into the row and marks "needs status note: no". An issue without the note, or one whose marker names another verdict, gets no copy.
3. `ongoing`: finds work already picked up, by exact issue number in branch names and pull requests, and writes `ongoing.tsv`.

Every key in these files is `<repository key>-<number>`, resolved only against its own repository. A key never resolves against another repository.

`pull --refresh` belongs to wave R and is not built in this version.

## Ends when

`keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the latest `pull` receipt is `ok` with the two counts equal. There is no gate.

## Stops

`E-ITER-GH-READ` (a read failed three times, exit 3), `E-ITER-SNAPSHOT-COUNT` (exit 1, not a stop), `E-ITER-RUN-LOCKED`, `E-ITER-OVERWRITE-REFUSED`.

Every call of this wave is a read. A write call through the wrapper is refused, and the tests scan the calls.
