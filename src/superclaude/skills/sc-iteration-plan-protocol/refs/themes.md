# Wave 3: Themes and dependencies

One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 3.

1. `prepare merge --root <checkout>`: refuses (exit 1) until wave 2 has ended. It runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`), writes the stub `plan/buckets.md` (its `## Features` section lists the configured feature ids and the fixed id `other`), the prompt `prompts/merge-*.md` and registers one worker. If a worker already started `plan/buckets.md` it refuses with `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` is given. Start it, then `worker --wave 3 --end-check --root <checkout>`.
2. `check buckets`: judges the filled file. It flips the first line to `Status: complete` only after the file has been quiet.

What `check buckets` requires:

- Every issue of the run's cards appears in exactly one theme, as a row `- <KEY> | <rank> | <note>` where the rank is a whole number of 1 or more and the note is not empty. A row naming a key that is not an issue of this run fails.
- Every theme carries one `feature` (a configured feature id or `other`) and one `feature_reason`. The worker's reasons are `listed` (the theme name is listed under that feature in the config), `meaning` (it fits the feature's meaning, with an `evidence` line) and `none` (only for `other`). A reason of `approver-choice` comes only from a `feature` ruling.
- A theme named in the config under one feature is never placed in another. A theme in `other` has the reason `none`.
- A theme of more than the slice size (`link_slice_size` of `data/thresholds.json`) is split into parts `<name>/1`, `<name>/2`, each of at most the slice size and each with the same feature and the same `feature_reason`; a part is matched to the config's listed themes by its name without the `/<n>`. A larger one is `E-ITER-THEME-TOO-LARGE` (exit 1, not a stop): split it and run `prepare merge --rebuild`.
- The `## Dependencies` section parses (every line that starts with `- ` must fit one of the two forms, and no field may contain `|`), every line names keys of this run and carries a non-empty evidence field, no story waits for itself, a `partial` line has a scope other than `-`, a `conditional` line has a condition other than `-`, and there is no cycle (`E-ITER-CYCLE`, exit 1, not a stop). The grammar is in `refs/dependencies.md`.

A failed check prints each problem with the line it found. Repair by `prepare merge --rebuild`, never by editing the stub.

## Ends when

`check buckets` exits 0 and `plan/buckets.md` reads `Status: complete` (gate G3, themes and dependencies).

## Stops

`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).
