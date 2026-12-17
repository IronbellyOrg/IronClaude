sha256 of the file the reader was given: d8214ba5f0ce8d9e3a6bb0fa48f647ea906f179c733b121e1983c9298d4554b4
reader prompt: ./artifacts/reader-prompts/final-links-read-3.md

(The "what held" list is shortened; the notes and not-verified lists are verbatim.)

## Disagreements (A and O)

None. The reader read every sentence against the whole function it names and found no sentence that states a condition the code lacks, omits a condition the text presents as the whole rule, or misstates a value, order, count, exit code, wave, error code or file.

## Notes (N)

1. Text step 1 writes `pairs --root <checkout>`, and step 2 writes `worker --wave 4 --end-check --root <checkout>`. Neither shows `--run`. `iterplan.py:390-392` raises usage error E-ITER-USAGE (exit 2) for every verb that needs a run (all the verbs named here) when `--run` is missing. It reads as shorthand, but a reader typing the line as written gets exit 2.
2. Stops section: "`pairs` reads the config at its start". `iterplan.py:1237-1245` returns `pairs --new` (exit 2, `not-built`) before `ctx.config()` runs at line 1245. This is true only for `pairs` without `--new`.
3. "cut at `WORKER_TEXT_CAP`". `render.py:66` keeps the first `cap-3` characters and appends `...`, so the cut falls 3 characters earlier than the number suggests. The cap is 500, set at `cards.py:27`.

## What held (shortened)

Everything of step 1 (slice size, pair ownership, files written, registration, `--new`, all five signals with their patterns, overwrite refusal, the abandon rules, the `prepare qa --target links` order, the no-pair case including old slices against the empty `pairs.tsv`, the `@@` failure); step 3 (every failure reason, block rules, field rules, the one-indented-line adjustment rule confirmed in the code, flipping, deadline, "run pairs first"); step 4 (`apply links`, five files, dry run); the gate pattern; Ends when (`ends_4`, ledger name hash, `loop_state`, deferred rows); Stops and failed calls (exit codes, the engine check only at intake, `E-ITER-USAGE` with exit 1 for table and key errors).

## Not verified

- `refs/cards.md`, `refs/review.md` and the Stops section of `refs/cards.md` (the text points to them; not read).
- `data/qa-reads.json`: which live reads the links target makes, so "from the live reads of `prepare qa`" rests on `qa.run_reads` and `gh.read` only.
- `doc_sha256`, which the review engine writes; only `subject_current` comparing the candidate text hash against it was verified (`review.py:283`).
- The label "gate G5, the link synthesis review": the code docstring at `review.py:324` says only "G5 and G10".
- `config.validate` and which of its codes can occur in the wave 4 verbs.
- `themes.py` beyond the size-limit lines, and `snapshot.py`, `live.py` and `render.py` beyond the cap helpers.
