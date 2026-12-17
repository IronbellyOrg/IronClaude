sha256 of the file the reader was given: 9435c43e91e20e9f836e095f01ce1096e0d72e1dd3a2e30580da44bc544cbc07
reader prompt: ./artifacts/reader-prompts/links-read-3.md

**Result: one A and one O. Neither changes how a run behaves.**

I read links.md against all the code you listed. I also read `scripts/lib/render.py` (`untrusted_title`), `data/vocabulary.json` and `scripts/lib/themes.py`. The last two were partial reads, by grep and by key.

## Disagreements (A and O)

**A-1. The gate numbers on the accepted-at-the-cap sentence.**
- **Text (Ends when, last sentence):** "A ledger that passes with deferred Decision rows counts as accepted at the cap (gates G4 links and G5 synthesis review)."
- **Code:** `review.py:324`, the docstring of `ledger_gate`, reads "G5 and G10: the current loop's ledger holds PASS ... A PASS that defers Decision rows holds the gate too, but is recorded as accepted at the cap". `ledger_gate` is the function `state.ends_4` (`state.py:826`) and `state.ends_9` (`state.py:847`) call. In the code, the links ledger gate is G5 and the plan ledger gate is G10. The text names G4 for links and G5 for "synthesis review", and it names no G10.
- **Evidence limit:** this is a docstring only. No executable code or data file in the listed set defines the G numbers.
- **Grade:** wrong label, no enforced condition changes.

**O-1. When `prepare qa --target links` marks the wave 4 rows abandoned (reads as the whole rule).**
- **Text (step 1 of the pairs bullet):** "a links review round (`prepare qa --target links`) marks the wave 4 worker rows abandoned, so after one `pairs` no longer refuses and overwrites the filled reports".
- **Code:** `iterplan.py:1963-1964` runs `workers.reset_wave` late in `_qa_round`. Before it, the call can stop at:
  - `check_cap`, `iterplan.py:1901`;
  - `candidate_parts`, which refuses when a report is not complete or `link-dependencies.tsv` is missing, `iterplan.py:1911`;
  - the preflight, `iterplan.py:1912-1914`;
  - `check_overwrite` on the review stub, `iterplan.py:1916`;
  - the live reads, which can end in `E-ITER-GH-READ`, `iterplan.py:1917`;
  - the prompt fill, which can fail with exit 1, `iterplan.py:1945-1957`.
  A round that stops at any of these leaves the link-report worker rows `started` or `filled`, so `pairs` still refuses.
- **Also:** `reset_wave` (`workers.py:626-627`) changes only rows in state `started` or `filled`. Rows already `replaced` or `abandoned` are left as they are. The text says "the wave 4 worker rows".

## Notes (N)

- **N-1.** "so after one `pairs` no longer refuses" can be read two ways. It can mean "after one review round, `pairs` no longer refuses", or "after one `pairs` call, later `pairs` calls no longer refuse". The second is also true: `pairs` marks wave 4 rows abandoned itself, `iterplan.py:1282-1283`. Wording only.
- **N-2.** Line 21 puts the `@@` marker failure after "the plan files and stubs written so far". The code does this after `workers.reset_wave(ctx.run, 4)` (`iterplan.py:1282-1283`) has already run when a wave 4 record exists. Step 1 already says that reset happens whenever such a record exists, so no condition is lost.

## What held

**pairs: opening and guards**
- **Wave 3 and `--new`.** It needs `ends_3` and otherwise returns exit 1, `iterplan.py:1246-1252`. `--new` returns exit 2 with status `not-built`, before the config is read, `iterplan.py:1237-1244`.
- **Key set.** Both issues must be keys of `manifest.tsv`, and an issue never pairs with itself (`iterplan.py:1254`, `links.py:80-82`).
- **No pairs.** With no pairs it records `no-pairs` once, writes an empty `pairs.tsv`, and skips the preflight (`iterplan.py:1265-1274`).
- **Order of guards.** The guard preflight comes first, then the refusal check, then the reset. A preflight failure is `E-ITER-WORKER-STALLED`, exit 4 (`workers.py:47-48`).
- **Refusal rule.** `check_overwrite` refuses only when the file exists and a worker row for it is `started` or `filled`, and `--rebuild` backs it up first (`state.py:640-659`).
- **Reset.** `reset_wave` marks `started` and `filled` rows abandoned, removes pointers, and drops the start record (`workers.py:619-633`).
- **Files written.** The five outputs the text lists are the ones written. The stop on an `@@` marker is exit 1, has no code, and comes before any worker is registered.

**pairs: candidate signals**
- **Card signal.** The four fields are split at commas and white space and cut at the first colon. The leftover must match `KEY` exactly. Each line is made neutral and cut at `WORKER_TEXT_CAP` = 500, `cards.py:195-216`, `render.py:58-66`. Either card can name the other.
- **Reference signal.**
  - It reads body plus comments only, not the title. The body is cut at 20000 and the comments at 2000 (`cards.py:25-26,73,117`).
  - Key lookbehind is `[\w-]`, with a lookahead for a digit. `#N` has lookbehind `[\w/#]` and the same lookahead. `#N` applies only when the prefix matches (`links.py:99-103`). The match is case-sensitive.
- **Title-word signal.** It uses lower-case `[a-z0-9]+` words, length at least 4, not all digits, not stop words. The count is the `overlap_title_words` threshold, which is 3.
- **Path signal.** It uses the `PATH` lookbehind and `\b` behaviour as described, with an extension of 1 to 6 characters. `./src/a.py` and `src/a.py` differ.
- **Identifier signal.** `IDENT` requires at least 5 characters, whole backtick text, case-sensitive.

**pairs: slices**
- Slices are whole themes of at most 24 issues (the size is enforced for themes in `themes.py:224-226`). A pair belongs to the slice of its smaller key by (prefix, number). Slices without a pair are dropped.

**check links**
- **Report failures, in order.** The checks run in this order: file missing, fill marker left, no recorded stub, text outside the markers changed (`links.py:306-322`). The recorded stub is the wave 4 snapshot backup (`cards.py:356-364`). A review round re-snapshots the filled, flipped report.
- **Block mismatches.** An ISSUE mismatch is reported but judging continues. A PAIR mismatch stops judging of that file's pairs (`links.py:325-332`).
- **Pair checks.**
  - The five fields must be non-empty.
  - The type must be a link type.
  - The adjustment may name only the pair's two issues.
  - An issue cannot need itself.
  - Type `none` allows only `none` or `confirmed`.
- **Adjustment forms and continuation lines.**
  - The five forms match `parse_adjustment`.
  - An indented continuation after first-line text fails (`.+` does not cross a newline).
  - Text that starts on an indented line after the colon passes (`\s*`).
- **Flip, wait and deadline.**
  - It flips only when no problem exists and each file has been quiet for `quiet_seconds` = 90.
  - A worker-set status line is reset and the call waits.
  - A wait or reset exits 1 with `waiting`, `why` and `file`.
  - The deadline of 20 minutes applies only when a `started` or `filled` row exists (`iterplan.py:1054-1068`, `state.py:747-762`).
- **No slices.** With no `slices.tsv` and no `no-pairs`, it fails with exit 1 and tells you to run `pairs` first.

**apply links**
- It judges the reports with the same function and exits 1 on any problem. It requires a first line of `Status: complete`.
- The five plan files are the ones written. `questions.tsv` is built from the cards' `open-questions`, not from the reports.
- With no pair it returns ok and writes nothing. `--dry-run` writes no plan file. `repeat_safe` runs the dry run.

**Link types and gate pattern**
- The link types match `vocabulary.json`.
- `GATE_DECIDES`:
  - The verb list and its prefix behaviour match, including settle, setup and clearly.
  - The noun list, the 40-character stretch with no `.` or `;`, whole-word nouns, and the second alternative with its participles all match.
  - `(?i)` applies to the whole pattern.
  - It runs on `adjustment` and `recommended-answer`, per line, after the 500-character cut.

**Ends when**
- **No-pairs branch.** `no-pairs` recorded with no `slices.tsv` ends the wave.
- **Receipts.** The newest `check links` and `apply links` receipts of wave 4 must both be ok. A wave is carried only at exit 0 or 1, and a dry run is a call (`iterplan.py:278,291`, `state.py:536-541,809-827`).
- **Reports and ledger.**
  - The reports must pass judging and the dry run must change nothing.
  - The ledger's last verdict must be PASS.
  - Unresolved safety, data-loss, missing-requirement and unreadable rows block, deferred ones included.
  - The reports and `link-dependencies.tsv` must be unchanged since that round (`review.py:276-326`).
  - The ledger name is a hash of the wave 4 config slice plus `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` where they exist (`qa.py:89-103`).
  - A PASS that defers Decision rows counts as `accepted-at-cap`.

**Stops and exit codes**
- **`prepare qa` and the worker verb.**
  - `E-ITER-GH-READ` is exit 3 from the live reads (`gh.py:311-315`).
  - `E-ITER-REVIEW-CAP` is exit 5.
  - `worker --wave 4 --end-check --root` exists.
- **Intake and shared codes.**
  - `E-ITER-NO-REVIEW-ENGINE` is raised only through `intake.gather` (`intake.py:473`).
  - `E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` are exit 2.
  - `TablesError` and `KeysError` show `E-ITER-USAGE` with exit 1.
  - The config is read at the start of `pairs` and only after the slices check in `check links` and `apply links`.

## Not verified

- Where the `E-ITER-REVIEW-CAP` wait is described in the review ref, the "worker loop" section of `refs/cards.md`, and the Stops section of `refs/cards.md`. I did not read those documents.
- Whether the review engine's `doc_sha256` equals the hash of the candidate file. `subject_current` compares against the ledger value, and the engine is outside the listed code.
- That `inputs/<KEY>.md` is the only writer of the body and comment data blocks. I read `input_file_text` but not its caller, and I did not read `tables.render`/`write`.
- The `links-report.md` and `prompt-links.md` templates, and the other `vocabulary.json` keys not named in the text.
- The G numbering beyond the single docstring at `review.py:324`.
