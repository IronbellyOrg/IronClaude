# Wave 3: Themes and dependencies

One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 3.

1. `prepare merge --root <checkout>`: writes the stub `plan/buckets.md` (its `## Features` section lists the configured feature ids and the fixed id `other`), the prompt `prompts/merge-*.md` and registers one worker. Start it, then `worker --wave 3 --end-check --root <checkout>`.
2. `check buckets`: judges the filled file. It flips the first line to `Status: complete` only after the file has been quiet.

What `check buckets` requires:

- Every issue appears in exactly one theme, as a row `- <KEY> | <rank> | <note>`.
- Every theme carries one `feature` (a configured feature id or `other`) and one `feature_reason`. The worker's reasons are `listed` (the theme name is listed under that feature in the config), `meaning` (it fits the feature's meaning, with an `evidence` line) and `none` (only for `other`). A reason of `approver-choice` comes only from a `feature` ruling.
- A theme named in the config under one feature is never placed in another. A theme in `other` has the reason `none`.
- A theme of more than the slice size (`link_slice_size` of `data/thresholds.json`) is split into parts `<name>/1`, `<name>/2`, each with the same feature. A larger one is `E-ITER-THEME-TOO-LARGE` (exit 1, not a stop): split it and run `prepare merge --rebuild`.
- The `## Dependencies` section parses and has no cycle (`E-ITER-CYCLE`, exit 1, not a stop). The grammar is in `refs/dependencies.md`.

A failed check prints each problem with the line it found. Repair by `prepare merge --rebuild`, never by editing the stub.

## Ends when

`check buckets` exits 0 and `plan/buckets.md` reads `Status: complete` (gate G3, themes and dependencies).

## Stops

`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`).
