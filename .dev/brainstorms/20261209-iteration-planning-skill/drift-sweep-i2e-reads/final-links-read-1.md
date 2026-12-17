sha256 of the file the reader was given: aa6085e1d858dbd85cedbc905617414ca9dfc237f0ff08f4a02952c7e42281cc
reader prompt: ./artifacts/reader-prompts/final-links-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified lists are verbatim.)

## Disagreements (A and O)

**O-1 (COMPLETE-CLAIMING): "no pair" is stated as a bare condition, but the code needs "no `plan/links/slices.tsv`" as well.**
- Text, in the `pairs` bullet: "With no pair it records `no-pairs` in `record.md`, writes an empty `plan/pairs.tsv`, skips the guard preflight, and the wave needs no worker, review or ledger".
- Text, in the `apply links` bullet: "With no pair, `check links` and `apply links` return ok and write none of the five files".
- Code, no-pair branch of `_pairs`, `iterplan.py:1265-1274`: it writes `pairs.tsv` and appends `no-pairs`, and nothing removes an earlier `plan/links/slices.tsv`, report stubs or wave 4 worker rows. It also never calls `reset_wave`.
- Code, `iterplan.py:1378-1382` (`_no_pairs`): the early ok return needs the `no-pairs` line and no `slices.tsv`. `state.py:812-816` (`ends_4`) has the same pair of conditions.
- What is wrong: if `pairs` once produced slices and a later run finds no pair, the old `slices.tsv` stays. `check links` then judges the old slices (`links.py:293-346`) instead of returning ok. The wave still needs its reports, its review and its ledger.
- The "Ends when" paragraph and the Stops paragraph do state the `slices.tsv` condition. The two "With no pair" sentences read as the whole rule and leave it out.

No A-type disagreement. Every value, count, order, exit code, file name and list checked against the code was correct.

## Notes (N)

- N-1: cut length of worker lines. The text says lines are "cut at `WORKER_TEXT_CAP`". The helper `render.untrusted_title` (`render.py:58-66`) cuts at `cap - 3` characters and adds "...". So a key sitting at characters 498 to 500 of an over-long line is also not seen. This applies to the card fields (`cards.py:209,215`) and to the report fields (`links.py:220,225`).
- N-2: the 40-character bound in the gate pattern. The text says "a short stretch". The code allows up to 40 characters with no full stop or semicolon (`links.py:33-34`). The text names `GATE_DECIDES` as the exact pattern.
- N-3: "an empty `plan/pairs.tsv`". It holds the header row and no data rows (`tables.write`, `tables.py:101-119`).
- N-4: what the `@@` failure leaves behind. The Stops paragraph says the `@@` failure happens "before any worker is registered", which is true (`iterplan.py:1330-1345`). It does not say that `reset_wave` has already run by then (`iterplan.py:1282-1283`) when wave 4 rows existed. That call marks them abandoned and drops the wave 4 start record. The item 1 sentence about calls that change no worker record lists only the no-pair, preflight and refusal cases, so nothing false is claimed.

## What held (shortened)

Thresholds and vocabulary (`link_slice_size`, `overlap_title_words`, `quiet_seconds`, `worker_deadline_minutes`, the eight link types, `title_stopwords`); the `pairs` flow, files written, preflight order, `@@` failure; overwrite and abandon behaviour including `reset_wave` and the links review round order; every candidate-pair signal and its look-around rules; slices; every `check links` rule and flip behaviour; `apply links` and its five files and dry run; the gate refusal pattern lists; Ends when (`ends_4`, `loop_state`, the loop hash, deferred rows at the cap); Stops and exit codes.

## Not verified

- Whether `refs/cards.md` has a section named `The worker loop` and a Stops section with the causes of the shared codes. Whether `refs/review.md` describes the wait. The reader opened no `refs` file besides `links.md`.
- The label "gate G5, the link synthesis review": `ledger_gate`'s docstring says only "G5 and G10" (`review.py:324`) and does not say which is which.
- The contents of `title_stopwords`, and whether `snapshot.read_blocked_by` raises `E-ITER-GH-READ` or returns unknown on a failed read (`snapshot.py` and the templates were not in the list).
- The theme parsing in `themes.parse_themes` (only the size limit was read), and that every manifest key sits in some theme.
- `config.validate` in full (only `ConfigError`'s shape was read).
