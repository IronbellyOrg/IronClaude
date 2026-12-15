# Wave 5: Selection

One verb, no worker: `select --run <run dir>`. It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.

The facts come from the run's own files: the cards, `plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the pull requests of the current snapshot, the rulings still in force, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings; a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key such as `ABC-12`, so one of another form is ignored without a message (`ruling add` accepts any non-empty value). Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.

## The sixteen rules

Rules 1 to 14 look at one issue alone, in this order. Rules 15 and 16 run afterwards over the issues that are still in, and repeat until a pass changes nothing.

| # | Condition | Result |
|---|---|---|
| 1 | The issue is closed. | `closed` (out) |
| 2 | The latest ruling for the issue among exclude, move and include is an exclude or a move. | `owner-excluded` for an exclude, `moved` for a move (out) |
| 3 | That latest ruling is an include. It is read before rule 4 and returns at once, so an include skips rules 4 to 14 (other iteration, carried over, milestone, held outside the team, umbrella, close-candidate, stale, hold, too-large, not-now, question-too-large and the fit rule 14); only rule 15 can still put it out (rule 16 leaves an owner-added issue in). | `owner-added` (in) |
| 4 | The board shows an iteration for the issue that is neither the ending iteration nor the target iteration. | `other-iteration` (out) |
| 5 | The board iteration is the ending iteration. | `carried-over` (in) |
| 6 | The issue has a milestone and shows no iteration on the board (it is off the board, or on it with the Iteration field empty). | `release-milestone` (out) |
| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team, and it names no active person. The evidence is the issue's assignees, the authors of the pull requests that `ongoing.tsv` lists as closing or naming it (read from the pull requests of the current snapshot, so with no current snapshot there are none), and the text before the first slash of each matching branch name (a branch with no slash adds no login, and a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
| 8 | The issue has open sub-issues and no umbrella-real-work ruling. | `umbrella` (out) |
| 9 | The card says iteration-fit close-candidate or still-relevant already-done; or iteration-fit stale or still-relevant stale. Both are proposals: nothing is closed. | `close-candidate` for the first, `stale` for the second (out) |
| 10 | The card's gate is a hold, or its iteration-fit is hold. | `hold` (out) |
| 11 | The card's architecture-change is large, or its iteration-fit is too-large. | `too-large` (out) |
| 12 | A question of the card (a line of `open-questions` with exactly three parts separated by a vertical bar) has the answer not-now. | `not-now` (out) |
| 13 | The card's size is L or XL and a question of the card has the answer issue-owner-decides. | `question-too-large` (out) |
| 14 | None of the above matched: the issue goes in by the card's iteration-fit (ready, needs-dependency or needs-decision). | `ready`, `after-dependency` or `answered-in-work` (in) |
| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the live read; a live read that is unknown or missing leaves the config value, and a repository that is not in the person's access map counts as none) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
| 16 | The issue is in and one of its hard prerequisites is a row of the selection that is out and is not closed (a prerequisite that is no selection row, or is closed, never puts a story out). Exception: an issue that is in as owner-added or carried-over stays in, and its detail says it starts after the prerequisite (with several such prerequisites its detail names the last of them in sorted order, which is plain string order, so `X-10` comes before `X-9`). | `behind-left-out` (out) |

What the verb guarantees:

- In plus out equals all: every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row (a closed one gets `closed`).
- No closed issue is in, every row carries a reason from the closed list of its side (in or out), and a second pass changes nothing; a row that breaks one of these fails the accounting.
- An issue that is still in and has no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer`. Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason.
- An issue that is still in and whose hard prerequisite is a selection row that is out (and not closed) is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.

## Rulings that change it

`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board). It is one of the two writes over a set value, the other being a ruled `assignee-remove` login; the Status is also written when it holds `Backlog`, which the code counts as not set.

## Ends when

`select` exits 0 and `plan/selection.tsv` exists (gate G6, selection accounting). A failed accounting exits 1 and prints the number of problems and the first one; all problems are in the `errors` list of the receipt for that call.

## Stops

`E-ITER-RUN-LOCKED`. `E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `select` checks no file it writes. `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote) is raised by `ruling add`, not by `select`. A missing or unreadable `config.lock.json`, a run folder that does not exist and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`.
