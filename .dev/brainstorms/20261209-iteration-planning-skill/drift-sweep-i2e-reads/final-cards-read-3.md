sha256 of the file the reader was given: 9f3082ee2fee93577b793dc557fdeacba1b3ceaea092ade97f71fdffd50e0060
reader prompt: ./artifacts/reader-prompts/final-cards-read-3.md

(The "what held" list is shortened; the notes and not-verified lists are verbatim.)

## Disagreements (A and O)

None. The reader read every sentence of `cards.md` against the whole function it names and found no sentence that states a condition the code lacks, omits a condition the code enforces, or misstates a value, order, count, exit code, wave, error code or file.

## Notes (N)

1. Text: "With no open in-scope issue it writes nothing and ends there". Code: `iterplan.py:935-936` returns ok with `batches=0, issues=0`. The call still writes a `record.md` line and a receipt carrying wave 2, with status ok (`iterplan.py:281-306`, `_finish`). The text is true of the wave's own files (inputs, stubs, prompts, `manifest.tsv`).
2. Text: "`E-ITER-USAGE` (exit 2, every verb: ... no `--run`" and "`E-ITER-RUN-NOT-FOUND` (exit 2: for every verb no run folder". Code: only verbs with `needs_run=True` demand `--run` (`iterplan.py:390-393`). `intake` and `status` register with `needs_run=False` (`iterplan.py:643`, `iterplan.py:2551`). Every verb of wave 2 does need `--run`, so no wave 2 reader is misled.
3. Text: "`E-ITER-REPO-REFUSED` (exit 4), which `lib/gh.py` raises for a `gh` call whose text holds the letters `orca` in any case, `--hostname` or `GH_HOST`". Code: `gh.py:110-127` also refuses `://` and the placeholders; neither can occur in a comment-read path built from a configured repository name (`RE_REPO`, `config.py:39`, allows no `:` or `{`). So the sentence is accurate for `prepare`.
4. Text: "(a missing or empty manifest is a problem: run `prepare` first)". Code: `cards.py:372-376` gives that message for a missing manifest or one with only a header row. A zero-byte `manifest.tsv` would raise `TablesError` at `tables.py:69-70`; `prepare` always writes the header, so the driver cannot produce one.

## What held (shortened)

Every sentence of `prepare` step 1 (snapshot refusal, issue selection, comment reads and cuts, worker id rule, batching, step order, overwrite check, reset, start of the wave, comment-read failure, every preflight cause, prompt template and 21 fields, rebuild); `check cards` step 3 (per-file order, the neutral line incl. the dropped Unicode categories, `check_card` field rules, flip rules, deadline, outputs, `--take-over`); the worker loop (wave numbers, end-check order and not-compared list, replacement rules, `replaced`-row stalls, the `check qa` third test); Ends when; Stops and Left out including the new `E-ITER-REPO-REFUSED` sentence.

## Not verified

- `refs/review.md`, the `SKILL.md` worker rule and the "gate G2" name.
- The contents of `templates/prompts/prompt-card.md` and `templates/card-file.md` (only the paths and placeholder names).
- The guard script itself; `snapshot.py` and what the snapshot puts into `keys.tsv` and `known.tsv`.
- The `deadline` branch in practice (the code matches the text).
