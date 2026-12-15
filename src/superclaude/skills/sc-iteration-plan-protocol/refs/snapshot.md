# Wave 1: Snapshot and state of work

Three verbs, in this order, each with `--run <run dir>`:

1. `pull`: reads every configured repository (open issues, plus the pull requests that are open or were merged on or after the start date of the ending iteration, which is the iteration holding today; when none holds today it is the target iteration's start date, so a target that starts after today keeps only open pull requests) and all the Project's items, then counts again live: for every configured repository the open issues read are compared with a live GraphQL count (pull requests are not counted there), and all the board items read, pull request items included, with the Project's own total. On a mismatch `pull` reads everything once more by itself, and only when that second round also disagrees is it `E-ITER-SNAPSHOT-COUNT` (exit 1): run `pull` again. Only when the counts agree does it write `snapshot/<stamp>/` (four JSON files), then `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv` in the run folder, and last `snapshot/current`. `blocked-by.tsv` covers the in-scope repositories only, and a blocker list GitHub refuses to give is recorded as `unknown`, never as no blocker. A failed or partial pull leaves the earlier snapshot current.
2. `carryover`: from the current snapshot and `board.tsv`, writes `carryover.tsv`, one row per open issue of an in-scope repository whose board Iteration is the ending iteration (no rows when no iteration holds today). The comments are read live. The newest comment that holds the closeout marker with the verdict `not_done` and the full text ("What remains", "Why", "The issue stays open.") supplies the "What remains" list (bullets removed, joined with ` | `) and the "Why", and sets "needs status note" to no. An issue without that comment, or one whose marker names another verdict, gets no copy. The file also records `needs_route`: yes when a merged pull request names the issue.
3. `ongoing`: for every open issue of an in-scope repository, writes one row to `ongoing.tsv` and marks it picked up when any of three things shows: the issue has an assignee; a pull request of the snapshot closes or names it by exact number (`#12` or `owner/repo#12`, so 12 never matches 123), or has a head branch that holds the repository's branch pattern with the number; or a remote branch name holds the repository's branch pattern with the number put in, followed by `-` or the end of the name. Branch names are read only for a repository that has a `branch_issue_pattern` (the identity file first, then the team file). The `evidence` column says which showed.

Every issue key in these files is `<repository key>-<number>`, resolved only against its own repository. A key never resolves against another repository. The one exception is a blocker in a repository the team file does not list: `blocked-by.tsv` names it `<owner>/<name>#<number>`.

`pull --refresh` belongs to wave R and is not built in this version.

## Ends when

`keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and the latest `pull` receipt is `ok` with the two counts equal. There is no gate.

## Stops

`E-ITER-GH-READ` (a read failed three times, exit 3; a board item whose field values spill onto a second page also gives this code, with exit 1), `E-ITER-SNAPSHOT-COUNT` (exit 1, not a stop; `carryover` and `ongoing` also give it when there is no complete snapshot, `carryover` when the board read is incomplete, and `ongoing` when its row count differs from the open in-scope issues), `E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND` (the run has no `facts.json`: run intake first) and `E-ITER-OVERWRITE-REFUSED` (only when an earlier wave already stopped the run).

Every call of this wave is a read. A write call through the wrapper is refused, and the tests scan the calls.
