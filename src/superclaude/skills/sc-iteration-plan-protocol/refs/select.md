# Wave 5: Selection

One verb, no worker: `select --run <run dir>`. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.

The facts come from the run's own files: the cards, the themes, the link tables, `ongoing.tsv`, the rulings, the config and `facts.json`. Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason.

- Reasons that put an issue in: `owner-added`, `carried-over`, `ready`, `after-dependency`, `answered-in-work`.
- Reasons that put it out: `closed`, `owner-excluded`, `moved`, `other-iteration`, `release-milestone`, `held-outside-team`, `umbrella`, `close-candidate`, `stale`, `hold`, `too-large`, `not-now`, `question-too-large`, `no-writer`, `behind-left-out`.
- The word lists are in `data/vocabulary.json` (`select_reasons_in`, `select_reasons_out`); the checker reads them, and this ref does not restate the rules.

What the verb guarantees:

- In plus out equals all: every issue of `keys.tsv` that is open and in scope has exactly one row.
- No closed issue is in, and a second pass changes nothing.
- An issue with no person who can own it (write access to its repository and the capabilities its card needs) is out with `no-writer`.
- An issue whose open prerequisite is out is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.

## Rulings that change it

The approver can record `include`, `exclude`, `move`, `umbrella-real-work`, `gate`, `dependency`, `card` and `answer` rulings with `ruling add`, each with the person's own words. `select` reads them on the next run. A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand (one of the two writes over a set value; the other is a ruled `assignee-remove`).

## Ends when

`select` exits 0 and `plan/selection.tsv` exists (gate G6, selection accounting). A failed accounting prints the keys that break it and exits 1.

## Stops

`E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote), `E-ITER-RUN-LOCKED`.
