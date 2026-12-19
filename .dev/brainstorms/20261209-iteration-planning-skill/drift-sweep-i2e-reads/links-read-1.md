sha256 of the file the reader was given: dd017e2424798b55d9b5af16fa8d313a4cd1043913e36e6e60e32c39be8b9c38
reader prompt: ./artifacts/reader-prompts/links-read-1.md

I found one omission (O) and three wording notes (N). I found no statement that is plainly false. I read all of `links.py`, `thresholds.json` and the wave 4 section of `iterplan.py` (`_pairs`, `_check_links`, `_apply_links`, `_prepare_qa`, `_qa_round`). I read the relevant parts of `cards.py`, `state.py`, `workers.py`, `qa.py` and `review.py`, and the driver's run-opening code. `intake.py`, `gh.py`, `tables.py` and `keys.py` I only grepped or read in part.

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. `refs/links.md` is the text. Code references are `scripts/lib/<file>.py:<line>` or `scripts/iterplan.py:<line>`.

## Disagreements (A and O)

**O1. The colon text of a card entry is not ignored if it has spaces or commas.**
- Text (item 1): "the entries are split at commas and spaces, an entry is a key alone or followed by a colon and text, which is ignored".
- Code: `scripts/lib/links.py:90-93` splits each card field with `re.split(r"[,\s]+", ...)` first. It then cuts each piece at the first colon and keeps it only if it fully matches a key.
- What is wrong: only text attached to the colon with no space or comma is dropped. Take `ABC-2: waits for ABC-5`. The pieces are `ABC-2:`, `waits`, `for` and `ABC-5`. `ABC-5` is tested as its own entry and, if it is a key of the run, makes a `card` pair.
- The text's own split sentence implies this, but "text, which is ignored" reads as the whole rule.
- Related wording: the split is on any whitespace, including the newline that joins continuation lines of a card field, not only on spaces.
- Grade: Medium. Someone writing a key inside the free text after a colon would create a pair the text says cannot arise.

## Notes (N)

- **N1.** Text: "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`."
  - `scripts/iterplan.py:1280-1283` runs `check_overwrite` first. Without `--rebuild`, it refuses (`scripts/lib/state.py:652-658`) when a new slice stub already exists and its worker row is started or filled. That refusal comes before `reset_wave` at line 1283, so nothing is marked abandoned in that call.
  - The text states the refusal one sentence earlier, so no condition is hidden.
- **N2.** Text: "the smaller one, by key prefix in letter order and then by number".
  - `order_key` (`scripts/lib/links.py:47-49`) compares the prefix as a plain string. The key pattern allows digits in a prefix, such as `A1` or `AB2`, and those sort before letters.
- **N3.** Text: "(gates G4 links and G5 synthesis review)" in "Ends when".
  - I found no code that defines these names. See "Not verified" for the one place in code that names gates differently.

## What held (compared and found equal)

**Item 1, `pairs`**
- `--new` gives exit 2 with status `not-built` (`iterplan.py:1237-1244`).
- It needs wave 3 ended, else exit 1 (`:1246-1252`).
- It reads the config at its start (`:1245`).
- The written files are `plan/pairs.tsv`, `plan/links/slices.tsv`, one `links-NN.md` stub and one prompt per slice, and the workers are registered (`:1289-1364`).
- Candidate issues are the keys of `manifest.tsv`; an issue never pairs with itself, and a key outside the run makes no pair (`:1254`, `links.py:80-82`).
- Card signal:
  - The four fields are `hard-depends-on`, `blocks`, `soft-related` and `overlap-candidates` (`links.py:89`).
  - A card of either issue can name the other.
  - The text after the colon is dropped when it has no space or comma attached.
- Reference signal:
  - The text read is body plus comments, without the title (`iterplan.py:1259-1261`).
  - The body is cut at `BODY_CHARS` (20000) and all comments together at `COMMENT_CHARS` (2000) (`cards.py:25-26,73-74,117`).
  - `#<number>` counts only for the same prefix (`links.py:99-102`).
  - A key is not seen after a word character or hyphen. `#<number>` is not seen after a word character, `/` or `#`. Neither is seen before a digit, and capitals count.
- Title words:
  - The words are lower-cased `[a-z0-9]+` runs of at least 4 characters, not all digits, not stop words (`links.py:56-61`).
  - The count is `overlap_title_words` = 3.
  - The stop words come from `title_stopwords`.
- Path signal, as the `PATH` pattern reads (`links.py:28`):
  - It needs a directory part, and `./src/a.py` differs from `src/a.py`.
  - It is not seen after `/`, `.`, `-` or a word character.
  - The extension is 1 to 6 letters or digits, and no word character may follow it.
- Identifier signal:
  - A backtick-quoted `[A-Za-z_][A-Za-z0-9_]{4,}`, so at least 5 characters, with the whole quoted text as the identifier and capitals counted (`links.py:29`).
- Slices:
  - They are whole themes, cut when adding the next theme would pass 24, and a theme over 24 is a separate wave 3 error (`links.py:115-136`).
  - A pair goes to the slice of its first key, ordered by prefix and then number.
  - A slice with no pair is dropped and gets no worker.
- Overwrite:
  - A started or filled stub is refused with `E-ITER-OVERWRITE-REFUSED` (exit 4) unless `--rebuild`, which backs it up first (`state.py:650-659`).
  - A links review round marks wave 4 rows abandoned (`iterplan.py:1963-1964`, `workers.py:619-633`).
- No pairs:
  - `no-pairs` goes into `record.md`, `plan/pairs.tsv` is written empty, and the preflight is skipped (`iterplan.py:1265-1274`).
  - With a pair, the preflight runs first, and a failure is `E-ITER-WORKER-STALLED` with exit 4 before any plan file is written (`:1275-1277`, `workers.py:47-48`).

**Item 2**
- `worker --wave 4 --end-check --root` all exist as flags (`iterplan.py:790-830`).

**Item 3, `check links`**
- The failure reasons are: file missing, still a stub, no recorded stub, text outside the fill markers changed (`links.py:308-322`).
- The recorded stub is the wave 4 snapshot copy (`cards.py:356-364`). After a review round it is the re-snapshotted, flipped report (`iterplan.py:1963-1965`, `workers.py:235-275`).
- A mismatch of ISSUE blocks does not stop the judging of pairs, and a mismatch of PAIR blocks does (`links.py:325-332`).
- The five required fields are checked, and an unknown type fails.
- The adjustment may name only the pair's two issues, an issue cannot need itself, and type `none` allows only `none` or `confirmed` (`links.py:254-284`).
- The link types equal `vocabulary.json` (`needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related`, `none`).
- The adjustment forms are as listed (`links.py:229-251`).
- One-line adjustment:
  - An indented continuation after first-line text fails, because `.+` does not match a newline.
  - Text that starts on an indented line after the colon passes, because `\s*` matches the newline.
- Flipping:
  - A flip happens only when all reports pass, and each report flips only after `quiet_seconds` (90) unchanged (`state.py:747-762`, `cards.py:425-451`).
  - A status line a worker set itself is reset.
  - A waiting or reset call exits 1 with `waiting`, `why` and `file` (`iterplan.py:1410-1422`).
  - The deadline of `worker_deadline_minutes` (20) applies only when a started or filled worker row exists (`iterplan.py:1054-1068`).
- With no slices file and no `no-pairs`, both verbs exit 1 with the "run pairs first" message (`iterplan.py:1389-1395,1450-1456`).

**Item 4, `apply links`**
- It judges exactly as `check links` does, and any problem gives exit 1 with nothing written.
- It needs the first line `Status: complete` in every report.
- The five plan files are the right five. `questions.tsv` is built from the cards' `open-questions` (`links.py:350-403`).
- With no pair it returns ok and writes none (`iterplan.py:1443-1449`).
- `--dry-run` writes nothing and reports the changed files (`links.py:406-416`).
- Nothing in these files calls GitHub.

**Item 5**
- `prepare qa --target links --root` exists (`iterplan.py:1854-1870`), and links maps to wave 4 (`qa.py:26`).

**The gate-decision paragraph**
- The verbs and nouns, the "starts with" rule (so settle, setup and clearly count), and the 40-character stretch with no `.` or `;` all match `GATE_DECIDES` (`links.py:31-35`).
- The participle list is the same ten words as in the text, case is ignored, and the noun must be a whole word.
- It applies to `adjustment` and `recommended-answer` (`links.py:285-289`).

**Ends when**
- `no-pairs` with no slices file ends the wave (`state.py:812-816`).
- Otherwise the newest `check links` and `apply links` receipts that carry wave 4 must be ok, `repeat_safe` must hold, and the ledger gate must pass (`state.py:817-827`).
- Receipts carry a wave only at exit 0 or 1, and a dry run is an `apply links` call (`iterplan.py:291`, `state.py:536-541`).
- The loop hash covers the wave 4 config slice plus those of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` that exist (`qa.py:89-103`).
- The ledger passes when the last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or `unreadable` row is unresolved, and the candidate (reports plus `link-dependencies.tsv`) is unchanged (`review.py:276-326`).
- A PASS with deferred Decision rows counts as accepted at the cap.

**Stops**
- `E-ITER-REVIEW-CAP` is exit 5 (`qa.py:120-139`).
- `E-ITER-GH-READ` is exit 3 (`gh.py:311-315`).
- `E-ITER-RUN-LOCKED` is exit 4 (`state.py:179-192`).
- `E-ITER-NO-REVIEW-ENGINE` appears only in `intake.py`.
- `ConfigError` has exit 2. `TablesError` and `KeysError` carry no code, so the driver shows `E-ITER-USAGE` with exit 1 (`iterplan.py:310-314`).
- The `@@` failure is exit 1 with no code, raised before `start_wave` and `register_worker` (`iterplan.py:1344-1353`).

## Not verified

- **Gate names.** "gates G4 links and G5 synthesis review" has no definition in the code I was told to read. The one place in code that names gates is the docstring of `ledger_gate` (`scripts/lib/review.py:324`). It says the ledger gate serves "G5 and G10", where `ends_4` supplies the links case and `ends_9` the plan case. That does not match "G5 synthesis review". The docstring is not behaviour, so I did not grade it.
- **Text this review never reached.** I did not compare these claims with code:
  - the shared review engine
  - the contents of `refs/cards.md` ("The worker loop", "Stops")
  - the contents of `refs/review.md`
  - the report and prompt templates (`templates/links-report.md`, `templates/prompts/prompt-links.md`)
- **Files only partly read.** I did not read `config.py`, `themes.py` and `render.py` in full. I confirmed only the points above: `ConfigError` has exit 2, and `untrusted_title` keeps one line per call.
