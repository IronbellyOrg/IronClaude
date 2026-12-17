sha256 of the file the reader was given: 4a946e3b37a89c1146168dd2e87f2179a90e25e91a1aac92ae2b1212ad1dad3a
reader prompt: ./artifacts/reader-prompts/links-read-2.md

**Disagreements between `refs/links.md` and the code**

Two defects. Neither is a wrong value, order, count or exit code.

**O-1 (omission, reads as the whole rule for the card signal)**
- Text: "a card names the other issue in `hard-depends-on`, `blocks`, `soft-related` or `overlap-candidates` (the field is split at commas and any white space, each piece is cut at its first colon and counts when what is left is a key, so a key written after a space, even inside a note, is an entry too ...)". The text describes the body cut and the comment cut with "so a key, path or identifier past the cut is not seen", but it gives no such cut for the card fields.
- Code: `lib/links.py:87-93` reads `card.get(f, "none")`. That value comes from `cards.parse_cards`, which runs every first line and every continuation line (lines starting with two spaces or `- `) through `render.untrusted_title(..., WORKER_TEXT_CAP)` (`lib/cards.py:27`, `:209`, `:215`). `untrusted_title` makes the line one line, strips markup and cuts it at 500 characters, ending in `...` (`lib/render.py:58-66`).
- What is wrong: a key sitting past character 500 of any one line of those four fields is never seen, so no `card` signal comes from it. This is a condition the code enforces and the text leaves out.
- The same cap applies to report fields. `parse_report` cuts each `adjustment` and `recommended-answer` line at 500 characters (`lib/links.py:220`, `:225`), and `GATE_DECIDES` runs on the cut text (`lib/links.py:285-286`). The sentence "A sentence in `adjustment` or `recommended-answer` that decides a gate is refused" does not say that a gate phrase past the cut is not seen.

**O-2 (omission, low impact: wording that reads as unconditional)**
- Text: "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`".
- Code: `iterplan.py:1265-1283`. The `workers.reset_wave(ctx.run, 4)` call at line 1283 is reached only when at least one candidate pair exists and the guard preflight has passed. The no-pair path returns at `:1265-1274` without touching worker rows. A preflight failure (`:1275-1277`) also leaves them alone.
- What is wrong: "whenever one exists" does not carry those two conditions. The later sentences say the no-pair path skips the preflight, but they do not say it leaves worker rows alone.
- `reset_wave` also removes the wave 4 start record and the pointer files (`workers.py:619-633`). The text mentions only the abandoned marking.

**Notes (N, wording only)**
- N-1: The Stops list names `E-ITER-RUN-LOCKED` as a stop "that belongs to this wave's own work". It is raised by `state.hold` for every verb (`iterplan.py:399`, `state.py:179-191`). The paragraph that follows says the shared codes are left out, and it names only `E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID`. This changes no condition a reader would act on.
- N-2: "A stub whose worker row is `started` or `filled` is refused" omits that the stub file must also exist (`state.py:652`). A worker row without its stub file cannot arise through `pairs`.

**What I compared and found equal**

*Step 1, `pairs`*
- `--root`, and `--new` giving exit 2 with status `not-built` (`iterplan.py:1224-1244`).
- Wave 3 must have ended, otherwise exit 1 (`:1246`).
- The config is read at the start (`:1245`).
- The keys of the run are the keys of `manifest.tsv`, and an issue never pairs with itself or with a key outside the run (`links.py:78-82`).
- The four card fields; the split at `[,\s]+`; the cut at the first colon; the full match against the key pattern; and either card being able to name the other (`links.py:87-93`).
- The text of an issue is its body plus its comments, not its title (`iterplan.py:1259-1261`, `cards.py:115-119`).
- `BODY_CHARS` is 20000 and `COMMENT_CHARS` is 2000 for all comments together (`cards.py:25-26`, `:73-75`, `:117`).
- A key is not seen after `\w` or `-`, and not before a digit. `#<number>` needs the same key prefix, is not seen after `\w`, `/` or `#`, and is not seen before a digit. Matching is case-sensitive (`links.py:99-102`).
- Title words: lower case, `[a-z0-9]+`, minimum length 4, not all digits, not a stop word, and at least `overlap_title_words` (3) shared (`links.py:56-61`, `:106`).
- Path signal: the `PATH` pattern, its lookbehind, extension length 1-6 and trailing `\b`; `./src/a.py` and `src/a.py` stay different (`links.py:28`).
- Identifier signal: the `IDENT` pattern with at least 5 characters, case-sensitive, whole quoted text (`links.py:29`).
- Slices:
  - Whole themes, with the slice size 24 (`links.py:115-136`, `thresholds.json`).
  - Wave 3 enforces the theme size limit, which equals `link_slice_size` (`themes.py:26`, `:224`).
  - A pair belongs to the slice holding its first key, ordered by prefix string and then number (`keys.py:44-49`).
  - A slice with no pair is dropped.
- The files `pairs` writes: `plan/pairs.tsv`, `plan/links/slices.tsv`, one `links-NN.md` stub and one prompt per slice, and the registered workers (`iterplan.py:1289-1364`).
- `E-ITER-OVERWRITE-REFUSED` with `--rebuild` backing up first (`state.py:650-659`).
- The refusal comes before any record is changed (`:1281` against `:1283`).
- The no-pair path:
  - records `no-pairs`;
  - writes an empty `plan/pairs.tsv`;
  - skips the preflight (`:1265-1274`).
- The preflight runs first, and its failure is `E-ITER-WORKER-STALLED` with exit 4 and no plan file written (`:1275-1277`, `workers.py:47-48`).
- The `@@` failure: exit 1, no code, at the first slice whose prompt holds the marker, after the plan files and stubs written so far and before any worker is registered (`:1330-1345`, `cards.py:147-153`).
- A links review round marks the wave 4 rows abandoned (`iterplan.py:1963-1964`), and `check_overwrite` then no longer refuses (`state.py:640-647`).

*Step 2, `worker`*
- `worker --wave 4 --end-check --root` is a valid call (`iterplan.py:790-852`).

*Step 3, `check links`*
- A report fails when the file is missing, still holds a fill marker, has no recorded stub, or has text outside the fill markers changed (`links.py:308-322`).
- The recorded stub is the wave 4 snapshot. After `prepare qa` it is the flipped report, because `reset_wave` and `start_wave` retake the snapshot (`iterplan.py:1963-1965`, `workers.py:253-267`, `cards.py:356-364`).
- The ISSUE and PAIR block comparisons. A PAIR mismatch skips the pair judging with `continue`; an ISSUE mismatch does not (`links.py:324-332`).
- Type check and the five required fields (`links.py:256-264`).
- The adjustment may name only the pair's two issues; an issue cannot need itself; type `none` allows only `none` or `confirmed` (`links.py:272-284`).
- Link types match `vocabulary.json` (`needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related`, `none`).
- The adjustment forms and the one-line rule:
  - Text on the first line followed by an indented continuation line fails the `fullmatch` (`links.py:229-251`).
  - Text that starts on an indented line after the colon passes, because `\s*(.+)` matches across the newline and `parse_report` appends continuations with `"\n"` (`:219-221`).
- Flip rules:
  - Nothing flips if any report has a problem (`iterplan.py:1396-1404`).
  - Each report flips only after `quiet_seconds` (90) (`state.py:760`).
  - A status line a worker set itself is reset (`cards.py:437-443`).
  - `waiting`, `why` and `file` are printed, with exit 1 (`iterplan.py:1410-1422`).
  - The deadline rule: file unchanged since registration and 20 minutes passed (`state.py:754-759`).
  - It counts only while the worker row is `started` or `filled` (`iterplan.py:1054-1068`).
- With no `slices.tsv` and no `no-pairs`, both `check links` and `apply links` fail with exit 1 and say to run `pairs` first (`:1389-1395`, `:1450-1456`).

*Step 4, `apply links`*
- It judges the reports the same way as `check links`. A problem is exit 1 and nothing is written. Every report must have `Status: complete` as its first line (`iterplan.py:1457-1476`).
- The five plan files, with `plan/questions.tsv` built from the cards' `open-questions` (`links.py:350-403`).
- With no pair, both verbs return ok and write nothing (`iterplan.py:1387-1388`, `:1443-1448`).
- `--dry-run` writes no plan file (`links.py:406-416`).
- Repeat-safe. Nothing in these verbs calls GitHub.

*Step 5 and the gate sentence*
- `prepare qa --target links --root` exists (`iterplan.py:1854-1864`), and the review wave number is 4 (`qa.py:26`).
- The gate sentence matches `GATE_DECIDES` in full:
  - the 11 verb prefixes, matched with `\w*` (so `settle`, `setup` and `clearly` count);
  - the 5 nouns as whole words;
  - the 10 participles;
  - a 40-character stretch with no `.` or `;`, case-insensitive;
  - both orders;
  - applied to `adjustment` and `recommended-answer` (`links.py:30-35`, `:285-289`).

*Ends when*
- `no-pairs` recorded with no `slices.tsv` (`state.py:812-816`).
- Otherwise, the newest `check links` and `apply links` receipts carrying wave 4 are both `ok`; a call carries its wave only on exit 0 or 1; a dry run is an `apply links` call (`iterplan.py:278-306`, `state.py:536-541`, `:817`).
- `repeat_safe` re-judges the reports and runs `apply links --dry-run` expecting no change (`links.py:419-429`).
- The ledger gate:
  - the last verdict is PASS;
  - no row is unresolved whose strictest category is `safety`, `data-loss`, `missing-requirement` or unreadable;
  - the candidate is the `links-*.md` reports plus `plan/link-dependencies.tsv`, unchanged since the round;
  - deferred Decision rows give accepted-at-cap (`review.py:259-326`, `qa.py:144-180`).
- The ledger name hashes the wave 4 config slice plus those of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` that exist (`qa.py:89-103`).

*Stops*
- `E-ITER-WORKER-STALLED` is exit 4 (`workers.py:48`).
- `E-ITER-REVIEW-CAP` is exit 5 (`qa.py:132-139`).
- `E-ITER-RUN-LOCKED` is exit 4 (`state.py:179-191`).
- `E-ITER-GH-READ` is exit 3 (`gh.py:311-315`), used by the `prepare qa` live reads (`qa.py:567-597`).
- `E-ITER-NO-REVIEW-ENGINE` is raised only in intake (`intake.py:287-321`, called at `:473`).
- The exit-1 cases (`TablesError` and `KeysError` have `exit_code = 1` and no `code`, so the line shows `E-ITER-USAGE`; `keys.py:16-22`, `tables.py:20-24`, `iterplan.py:309-317`).
- `E-ITER-USAGE` and `E-ITER-RUN-NOT-FOUND` are exit 2.
- The config is read once link slices exist, in `check links` and `apply links` (`:1396`, `:1457`).
- `refs/cards.md` has the sections `The worker loop` and `Stops`.

**Not verified**
- The gate names "G4 links and G5 synthesis review". The only gate labels in the code I read are in the `ledger_gate` docstring, "G5 and G10" (`review.py:324`). The mapping of G4 and G5 is in `SKILL.md`, which is outside the code I was given to read against.
- Which characters `untrusted_title` and `drop_controls` remove beyond what I read (`_MARKUP`, `_DROPPED_CATEGORIES`). I did not check whether they affect any key, path or identifier form named in the text.
- That `config.validate` raises only `E-ITER-CONFIG-INVALID`. I saw `E-ITER-CONFIG-MISSING` only in `config.py`'s load path.
- The contents of `templates/links-report.md`, `templates/prompts/prompt-links.md`, `data/vocabulary.json` `title_stopwords`, `config_slice` and `WAVE_INPUTS`, `themes.parse_themes`, and the `tables.py` schemas for the five plan files.
- Stale-wave and `--resume` behaviour of wave 4 (`stale_waves`, `next_wave`). The text says nothing about it, and I did not check whether it needs saying.
