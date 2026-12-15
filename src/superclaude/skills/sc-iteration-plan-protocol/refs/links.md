# Wave 4: Cross-issue analysis

Workers judge candidate pairs of issues, one worker per slice of at most the slice size (`data/thresholds.json`). A review of the result follows on the shared review engine. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 4.

1. `pairs --root <checkout>`: finds the candidate pairs, writes `plan/pairs.tsv`, `plan/links/slices.tsv`, one report stub `plan/links/links-NN.md` and one prompt per slice, and registers the workers. With no pair it records `no-pairs` in `record.md` and the wave needs no worker, review or ledger.
2. Start the workers, then `worker --wave 4 --end-check --root <checkout>`.
3. `check links`: judges each report (an ISSUE block per issue, a PAIR block per candidate pair; link types and adjustment forms from `data/vocabulary.json`). It flips each report to `Status: complete` after it has been quiet.
4. `apply links --dry-run` must change no file; then `apply links` turns the checked reports into plan files. Both are repeat-safe. Nothing reaches GitHub.
5. The review: `prepare qa --target links --root <checkout>` and the loop of `refs/review.md`, with the worker wave number 4.

The link types are `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related` and `none`. A gate-lifting sentence in a report ("this lifts the gate") is refused: a gate is only ever lifted by a ruling.

## Ends when

`no-pairs` is recorded; or `check links` and `apply links` passed, `apply links --dry-run` changes nothing and the links ledger holds PASS with no `deferred` row; or the review cap wait was answered and the ledger is "accepted at the cap", which is never PASS (gates G4 links and G5 synthesis review).

## Stops

`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-REVIEW-CAP` (the wait of `refs/review.md`), `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`.
