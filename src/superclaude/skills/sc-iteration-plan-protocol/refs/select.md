# Wave 5: Selection

One verb, no worker: `select --run <run dir>`. It refuses (exit 1, `plan/selection.tsv` not written) unless wave 4 ended, and when an issue has no card. It puts every open in-scope issue (in fact every issue of `manifest.tsv` that `keys.tsv` knows; a closed one gets `closed`) in or out of the plan with one closed reason and writes `plan/selection.tsv`.

The facts come from the run's own files: the cards, the themes, `plan/link-dependencies.tsv`, `ongoing.tsv`, the rulings, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `parents.tsv`, `board.tsv`, `issues.tsv`, `blocked-by.tsv` and the pull requests of the current snapshot (their authors feed rule 7). Sixteen rules apply and the first match wins; rules 15 and 16 then run for each issue that is still in, in the text order of the key (`IC-10` comes before `IC-9`), 15 before 16, and the passes repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.

## The live overlay

Before any rule runs, the rules read their input through a live overlay. When `live/plan-facts.tsv` exists (written by `live`, wave 10), its Iteration value, open or closed state and milestone of an issue replace the snapshot's for that issue (the state for an issue of `keys.tsv`, the milestone for an issue that has a row in `issues.tsv`): an issue the live read shows off the board or with no Iteration has no board iteration, and a live `closed` makes rule 1 match. A selection rebuilt after drift therefore selects on what GitHub says now. The wave is marked stale only when the overlay changes one of those three values for an issue (a live read that agrees with the snapshot changes nothing). The overlay changes no other fact, but the state it sets also decides which sub-issues are open (rule 8) and which prerequisites are closed (rule 16), so a live close of one issue can change the outcome of another.

## The sixteen rules

Rules 1 to 14 look at one issue alone (rule 8 also reads the open sub-issues, by the overlaid states), in this order, and the first that matches ends them for that issue. Rules 15 and 16 run afterwards over the issues that are still in (an issue that is out keeps its reason), in the same text order of the key, and repeat until a pass changes nothing. "The latest ruling" in rules 2, 3 and 8 means the latest ruling still in force: a ruling named in the `supersedes` of a later row is ignored.

| # | Condition | Result |
|---|---|---|
| 1 | The issue is closed. | `closed` (out) |
| 2 | The latest ruling for the issue among exclude, move and include is an exclude or a move. | `owner-excluded` for an exclude, `moved` for a move (out) |
| 3 | That latest ruling is an include. It is read before rule 4 and ends rules 1 to 14 for the issue, so an include also lifts rules 4 to 14 (the older-iteration, milestone, held-outside-team, umbrella and card rules). | `owner-added` (in) |
| 4 | The board shows an iteration for the issue that is neither the ending iteration nor the target iteration. | `other-iteration` (out) |
| 5 | The board iteration is the ending iteration. | `carried-over` (in) |
| 6 | The issue has a milestone and shows no iteration on the board (it is off the board, or on it with the Iteration field empty). | `release-milestone` (out) |
| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team (any person of the config, active or not), and it names no active person. The evidence is the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of each matching branch name (a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
| 8 | The issue has open sub-issues and no umbrella-real-work ruling. | `umbrella` (out) |
| 9 | The card says iteration-fit close-candidate or still-relevant already-done; or iteration-fit stale or still-relevant stale. Both are proposals: nothing is closed. | `close-candidate` for the first, `stale` for the second (out) |
| 10 | The kind of the card's gate (the text before its first colon) is hold, or its iteration-fit is hold. | `hold` (out) |
| 11 | The card's architecture-change is large, or its iteration-fit is too-large. | `too-large` (out) |
| 12 | A question of the card has the answer not-now. | `not-now` (out) |
| 13 | The card's size is L or XL and a question of the card has the answer issue-owner-decides. | `question-too-large` (out) |
| 14 | None of the above matched: the issue goes in by the card's iteration-fit (ready, needs-dependency or needs-decision). | `ready`, `after-dependency` or `answered-in-work` (in) |
| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the access read live at intake, `people_access` in `facts.json`; an unknown live read leaves the config value) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
| 16 | The issue is in and one of its hard prerequisites is a row of the selection that is out and is not closed (a prerequisite that is no selection row, or is closed, never puts a story out). Exception: an issue that is in as owner-added or carried-over stays in, and its detail says it starts after the prerequisite (with several prerequisites, the last one in the text order of the key, so `IC-9` comes after `IC-10`). | `behind-left-out` (out) |

Every rule reads the card after two kinds of ruling are applied: a `card` ruling (its key is `<story>:<field>`) replaces that field of the card, and a `gate` ruling replaces the card's gate. So a `gate` ruling whose kind is hold gives rule 10 `hold`, a `card` ruling that sets architecture-change to large gives rule 11 `too-large`, and a `card` ruling can also change what rule 14 (`iteration-fit`), rule 15 (`needs`) and rule 16 (`hard-depends-on`) read.

The hard prerequisites of rule 16 are the open blocked-by links of `blocked-by.tsv`, the hard dependencies of the cards (`hard-depends-on`), of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings whose value is exactly one story key (any other value is recorded, marks this wave stale and has no effect).

What the verb guarantees:

- In plus out equals all: every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row (a closed one gets `closed`).
- No closed issue is in, and a second pass changes nothing.
- An issue that is still in after rules 1 to 14 and has no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer`; an issue already out keeps its reason.
- An issue that is still in, has a person who can own it and has a hard prerequisite that is a selection row that is out (and not closed) is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.

## Rulings that change it

`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words in double quotes as the source; exit 4 without them); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (recorded as the session with a cited source unless `--by` names a person of the config; when `--by` names the approver, the approver's quoted words are required too, exit 4 without them); and `dependency` (recorded as the session unless `--by` names a person of the config; no quote is checked). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and not this wave. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. A `move` ruling is recorded in this version and writes no Iteration value (that belongs to a later version).

## Ends when

`select` exits 0 and `plan/selection.tsv` exists (gate G6, selection accounting). A failed accounting exits 1 and prints the number of problems and the first one; all problems are in the `errors` list of the receipt for that call.

## Stops

`E-ITER-USAGE` (exit 2: no `--run`, or a bad argument), `E-ITER-RUN-LOCKED` (exit 4), `E-ITER-RUN-NOT-FOUND` (exit 2: the folder is not a run, or it has no `facts.json`, or its `config.lock.json` is missing or not readable) and `E-ITER-OVERWRITE-REFUSED` (only when an earlier wave already stopped the run). A ruling outside its list or without the approver's quote is refused by `ruling add` (`E-ITER-RULING-INVALID`), not by `select`.
