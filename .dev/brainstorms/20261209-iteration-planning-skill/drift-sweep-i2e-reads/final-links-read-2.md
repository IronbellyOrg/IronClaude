sha256 of the file the reader was given: 71ae0347b930f28fd82782e7806db67aec0b2037800d3dc54f6d0912848c501e
reader prompt: ./artifacts/reader-prompts/final-links-read-2.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

## Disagreements (A and O)

1. **O, complete-claiming.** Text line 5, last sentence: "a `pairs` call with no pair does not remove a `slices.tsv`, the report stubs or the wave 4 worker rows that an earlier call wrote, and `check links`, `apply links` and the end of the wave then judge those old slices as usual."
   - The same no-pair call also empties `plan/pairs.tsv` (`iterplan.py:1265-1268`). It leaves `slices.tsv` alone (`1378-1382`).
   - `check_slices` builds `want` from `pairs.tsv` (`links.py:297, 327`), so `want` is now empty.
   - Every slice kept at least one pair (`links.py:133`), so every old report still has PAIR blocks. The check at `links.py:328-331` then fails each one as "the PAIR blocks (...) are not the slice's pairs ()".
   - `check links` and `apply links` therefore exit 1. `repeat_safe` (`links.py:428-429`) is false, so `ends_4` (`state.py:821`) is false and wave 4 cannot end.
   - The sentence reads as the whole rule. It omits that the old slices all fail, because the judging runs against the emptied `pairs.tsv`.

2. **O, complete-claiming.** Text line 7: "an adjustment is one line (an indented continuation line after text on the first line makes it fail; text that starts on an indented line after the form's colon passes)".
   - Only one such indented line passes. Continuation lines are appended to the field joined with "\n" (`links.py:219-221`).
   - Every form is matched with `re.fullmatch` and `.+`, without DOTALL (`links.py:233, 237-238, 243-244, 248`). The `\s*` after the colon consumes the first newline, and `.+` then stops at the next one.
   - A form with the colon followed by two or more indented lines fails. The text reads as if any number of indented lines after the colon passes.

## Notes (N)

- Text line 5 says each card-field line is "cut at `WORKER_TEXT_CAP`", and line 11 says the same for link-report fields. `untrusted_title` keeps `cap-3` characters and appends "..." (`render.py:66`). The first 497 characters survive, not 500 (`cards.py:27`).
- Text line 11 says the gate pattern "reads each line of the field". `GATE_DECIDES.search` runs once on the whole field, with continuation lines joined by "\n" (`links.py:286`). `[^.;]{0,40}` also matches a line break, so a phrase split across two lines is still seen. The cut applies per line, as the text says.

## What held (shortened)

Thresholds and slice size; `pairs` refusals, files written, preflight order and exit codes; the five signals and their patterns; slices; `check links` failure reasons, block rules, field rules, flip rules; `apply links` and its five files, dry run, repeat safety; the gate refusal lists (11 verbs, 5 nouns, 10 past forms); Ends when (`ends_4`, the loop hash, strict categories, accepted at cap); Stops and exit codes (`E-ITER-NO-REVIEW-ENGINE` only in intake, `E-ITER-REVIEW-CAP` exit 5, `ConfigError` exit 2, table and key errors as `E-ITER-USAGE` with exit 1).

## Not verified

- The sections `The worker loop` and `Stops` in `refs/cards.md`, and `refs/review.md` (text, not code).
- The templates `links-report.md` and `prompt-links.md`, `data/qa-reads.json`, and `snapshot.py:189`.
- That `check buckets` guarantees every manifest key sits in exactly one theme (`links.py:132` would raise a `KeyError` otherwise).

The reader did not run anything: the regex behaviour in items 1 and 2 comes from reading the patterns.
