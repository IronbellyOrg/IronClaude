# Wave 4: Cross-issue analysis

Workers judge candidate pairs of issues, one worker for each slice of at most the slice size (`link_slice_size` in `data/thresholds.json`). A review of the result follows on the shared review engine. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 4.

1. `pairs --root <checkout>`: needs wave 3 ended. It finds the candidate pairs, writes the pair list, one report stub and one prompt for each slice, and registers the workers. With no candidate pair it records `no-pairs` and the wave needs no worker, no review and no ledger. `pairs --new` is not built in this version.
2. Start the workers, then `worker --wave 4 --end-check --root <checkout>`.
3. `check links`: judges each report. It flips a report only when every report passes and that report has stayed unchanged for the quiet time.
4. `apply links`: judges the reports as `check links` does and turns them into the link plan files. `apply links --dry-run` writes no plan file. Nothing reaches GitHub.
5. The review: `prepare qa --target links --root <checkout>` and the loop of `refs/review.md`, with worker wave number 4.

A link adjustment never decides a gate: a gate is only ever lifted by a ruling.
