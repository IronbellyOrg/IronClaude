# Wave 4: Cross-issue analysis

Workers judge candidate pairs of issues, one worker per slice of at most the slice size (`data/thresholds.json`). A review of the result follows on the shared review engine. The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 4.

1. `pairs --root <checkout>`: needs wave 3 ended (exit 1 otherwise). It finds the candidate pairs, writes `plan/pairs.tsv`, `plan/links/slices.tsv`, one report stub `plan/links/links-NN.md` and one prompt per slice, and registers the workers. A pair is a candidate when a card names it, one issue refers to the other, they share at least the number of meaningful title words (four letters or more, not stop words) that `overlap_title_words` of `data/thresholds.json` sets, or they name the same file path or the same identifier. A slice is whole themes of at most the slice size, and a slice with no pair gets no worker. A stub a worker started is refused unless `--rebuild` is given, which backs it up first. With no pair it records `no-pairs` in `record.md` and the wave needs no worker, review or ledger.
2. Start the workers, then `worker --wave 4 --end-check --root <checkout>`.
3. `check links`: judges each report (an ISSUE block per issue of the slice, a PAIR block per candidate pair of the slice). A pair needs all five fields (`Issues`, `type`, `evidence`, `adjustment`, `recommended-answer`), its adjustment may name only the pair's two issues, an issue cannot need itself, and a pair of type `none` carries only the adjustment `none` or `confirmed`. The link types come from `data/vocabulary.json`; the adjustment forms are fixed in `lib/links.py`: `none`, `confirmed: <text>`, `add-dependency <A> needs <B> hard|partial: <text>`, `add-overlap <A> <B> merge-scope|link-only: <text>` and `same-owner <A> <B>: <text>`. It flips reports only when every report passes, and each report only after it has been unchanged for `quiet_seconds`; a status line a worker set itself is reset.
4. `apply links` needs every report to read `Status: complete`. It turns the checked reports into `plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/connected.tsv` and `plan/questions.tsv` (the last is built from the cards' open questions, not from the reports). `apply links --dry-run` writes nothing; once the real apply has run, the dry run must report no changed file. Both are repeat-safe. Nothing reaches GitHub.
5. The review: `prepare qa --target links --root <checkout>` and the loop of `refs/review.md`, with the worker wave number 4.

The link types are `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related` and `none`. A sentence in `adjustment` or `recommended-answer` that lifts, clears, grants, sets or decides a gate, hold, permission, spend or removal is refused: a gate is only ever lifted by a ruling.

## Ends when

Wave 4 ends when `no-pairs` is recorded and there is no `plan/links/slices.tsv`; otherwise when `check links` and `apply links` passed, `apply links --dry-run` changes nothing, and the links review ledger passes: its last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, and the link reports and `link-dependencies.tsv` are unchanged since that round. A ledger that passes with deferred Decision rows counts as accepted at the cap (gates G4 links and G5 synthesis review).

## Stops

`E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-REVIEW-CAP` (the wait of `refs/review.md`), `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`.
