sha256 of the file the reader was given: 08dea3dcc88cc827d1b7eea415e77438ca3b06bace587ad09bf011bf7ea855c4
reader prompt: ./artifacts/reader-prompts/final-cards-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

Reader: no place where the text states something the code contradicts; two omissions and several wording points. It also read `render.py` (the neutral-line step), `vocabulary.json` and `qa.py` (`TARGET_WAVE`).

## Disagreements (A and O)

**O1 (COMPLETE-CLAIMING, low impact): the list of what the neutral line drops is shorter than what the code drops.**
- Text (step 3, `check cards`): "(whitespace collapsed, backticks and angle brackets turned to spaces, square brackets to round ones, control characters dropped)".
- Code: `render.py:36-43` drops six Unicode categories: Cc (control), Cf (format, bidi and zero-width), Cs (surrogates), Co (private use), Zl and Zp (line and paragraph separators). `render.py:58-66` (`untrusted_title`) does this, and `cards.py:209` and `cards.py:215` call it.
- Effect: the text names only "control characters", but zero-width, bidi, private-use and separator characters are also removed. A key or link containing one is judged with it removed.

**O2 (COMPLETE-CLAIMING): an exit-4 code that `prepare` can end with is in neither the Stops list nor the "Left out" list.**
- Text: "it is not every code the verbs of this wave can end with (the kinds left out follow it)". The "Left out" paragraph then names only `E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-CONFIG-INVALID` and the exit-1 cases. A reader takes that as the full set.
- Code: `gh.py:116-127` raises `E-ITER-REPO-REFUSED` (exit 4) when the joined `gh` arguments contain `://`, `--hostname`, `GH_HOST` or the substring "orca", in any letter case.
  - `prepare` builds its comment path from the configured repository name (`cards.py:63-67`).
  - `config.py:39` (`RE_REPO`) allows "orca" inside a repository or owner name.
  - `GhError` is in `KNOWN_ERRORS` (`iterplan.py:61-71`), so the call ends with exit 4 under that code.
- This comes up only for a team whose repository name contains "orca".

## Notes (N, wording only)

- N1: `--root` is shown on both commands but is not always used. The end-check branch ignores `a.root` (`iterplan.py:851-874`), and `--root` defaults to "." (`iterplan.py:815-818`, `iterplan.py:910-914`). It is accepted, so nothing breaks.
- N2: "the preflight of step 1" is ambiguous. Inside loop step 3, "step 1" can be read as the loop's own step 1, but the preflight text is in the `prepare` step 1 above.
- N3: "With no open in-scope issue it writes nothing". It writes no input, stub, prompt or manifest (`iterplan.py:935-936`). The driver still writes a record line and a receipt (`iterplan.py:288-306`).
- N4: "a replacement refused for its arguments (exit 2) changes nothing". The refusals come before any pointer, row or stub change (`workers.py:317-381`). The call still writes a record line and a receipt (`iterplan.py:288-306`), and `workers.py:355` creates the pointer folder if it is missing.
- N5: the project-copy rule is ambiguous when both other copies exist. Text: "not byte for byte the user-level copy or the shipped copy, whichever of the two exists". The code passes a project copy that equals either one (`workers.py:185-188`), so matching one is enough when both exist.
- N6: an empty manifest gives "run prepare first" only when it has a header and no rows. A zero-byte `manifest.tsv` raises `TablesError` (`tables.py:69-70`) instead, which shows as `E-ITER-USAGE` with exit 1. `cards.py:375-376` produces the "run prepare first" message. `prepare` never writes a zero-byte manifest.
- N7: "cut at `WORKER_TEXT_CAP`". A long line keeps `cap-3` characters, trimmed at the right, plus "..." (`render.py:66`). A line of exactly the cap is not cut.
- N8: the `@@` failure sentence is incomplete. Text: "after the inputs and stubs written so far". By then the failing batch's own input and stub are written, and the prompts of earlier batches too (`iterplan.py:966-1022`).
- N9: "no `facts.json`, at the start of the call for `check cards` and `worker`". For `worker`, the `--wave` and `--id`/`--prompt` usage checks run first (`iterplan.py:849-877`). Both give exit 2, so the outcome is the same.

## What held (shortened)

`prepare` step 1 (no snapshot, issue selection, comment read and cuts, files written, worker id rule, batching, no-issue case, step order, overwrite rule, reset, start-wave, every preflight cause, prompt template and 21 card fields); `check cards` step 3 (the five per-file checks and their order, `parse_cards` line rules, every card field rule, flip rules, deadline, output keys, repair paragraph); worker loop (wave numbers, end-check order and not-compared list, replacement rules, `replaced` row tests, `check qa` worker-id count); Ends when (`ends_2`); Stops and Left out (codes, exit codes, stop-marking, no GitHub call from `check cards` and the loop, the `@@` failure).

## Not verified

- `SKILL.md` worker rule, `refs/review.md` and gate G2, because the reader did not read them.
- `lib/snapshot.py` (what `load_current` can raise, and the `state` column of `keys.tsv`), and the contents of `known.tsv`.
- The prompt template and the guard script.
- The claim that "the driver does all the counting".

The reader did not open `.dev/` or `tests/`.
