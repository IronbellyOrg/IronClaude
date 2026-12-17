sha256 of the file the reader was given: aa6085e1d858dbd85cedbc905617414ca9dfc237f0ff08f4a02952c7e42281cc
reader prompt: ./artifacts/reader-prompts/links-read-4.md

**Disagreements (A and O)**

I found none that I could verify. I read every sentence of `refs/links.md` against the whole function it names.

**Notes (N)**

1. N: every command line in the text (`pairs --root <checkout>`, `worker --wave 4 --end-check --root <checkout>`, `prepare qa --target links --root <checkout>`) leaves out `--run <run dir>`. The driver refuses any verb that needs a run without it (`iterplan.py:391-392`, usage error, exit 2). No condition the text states is wrong, so I rate it wording only. Items 2, 3 and 5 are the same case.
2. N: `worker --wave 4 --end-check --root <checkout>` accepts `--root` (`iterplan.py:814-818`), but `end_check` never uses it (`iterplan.py:852`). The text does not say what `--root` does for that verb, so nothing a reader would act on changes.

**What held, by sentence**

*Intro and step 1 (`pairs`)*
- **Slice size:** `link_slice_size` is 24 (`thresholds.json:5`). `make_slices` uses it (`links.py:23,121`). Themes over 24 are refused at `check buckets` (`themes.py:224`), so "at most the slice size" holds.
- **Wave 3 and `--new`:**
  - `pairs` needs wave 3 ended and otherwise returns exit 1 (`iterplan.py:1246-1252`).
  - `--new` returns status `not-built`, exit 2, with the "wave R" message (`iterplan.py:1237-1244`).
- **Files written:** `plan/pairs.tsv`, `plan/links/slices.tsv`, one stub `plan/links/links-NN.md` and one prompt per slice, and the workers are registered (`iterplan.py:1289-1364`).
- **Candidate pair rules** (`links.py:71-112`):
  - **Keys in the run:** keys come from `manifest.tsv`. A pair never joins an issue to itself, and a key outside the run makes no pair (`links.py:80-82`, `iterplan.py:1254`).
  - **Card fields:**
    - The four card fields are `hard-depends-on`, `blocks`, `soft-related` and `overlap-candidates`.
    - A field is split at commas and white space, and each piece is cut at its first colon.
    - A piece counts when what is left is a key, so a key after a space inside a note counts.
    - Either issue's card can name the other (`links.py:89-93`, `ordered` at line 82).
  - **Card line cut:** the first and every continuation line (two spaces or `- `) of a card field is made one neutral line and cut at `WORKER_TEXT_CAP` (`cards.py:208-215`, `render.py:58-66`).
  - **Text signals:**
    - The text is the body data block plus the comments data block, not the title (`iterplan.py:1259-1261`).
    - The body is cut at `BODY_CHARS` and the comments together at `COMMENT_CHARS` (`cards.py:117,73`).
    - A key is not seen after a word character or hyphen, nor before a digit.
    - `#n` is only for a same-prefix issue, is not seen after a word character, `/` or `#`, and not before a digit.
    - Capitals count (`links.py:99-103`).
  - **Title words:** at least `overlap_title_words` (3) shared words, each at least 4 characters, not all digits, not in `title_stopwords`. The title is lower-cased and split on `[a-z0-9]+` (`links.py:56-61,106`, `vocabulary.json`).
  - **Paths:** same `PATH` text. The lookbehind refuses a path after a word character, `/`, `.` or `-`. The extension is 1 to 6 letters or digits with `\b` after it, and `./src/a.py` differs from `src/a.py` (`links.py:28`).
  - **Identifiers:** the backtick-quoted `IDENT` is a letter or underscore first, 5 characters or more, and the two must match exactly with capitals counted (`links.py:29`).
- **Slices and pair ownership:**
  - A pair belongs to the slice holding its first key.
  - The first key is the smaller one by `(prefix, number)` (`links.py:47-53,131-132`).
  - A slice with no pair is dropped, so it gets no worker (`links.py:133`).
- **Overwrite refusal:**
  - A stub whose worker row is `started` or `filled` is refused with `E-ITER-OVERWRITE-REFUSED` (exit 4) unless `--rebuild` is given, which backs it up first.
  - A stub file that does not exist is not refused (`state.py:640-659`).
- **`prepare qa` abandoning wave 4 rows:**
  - The order in `_qa_round` is: round cap, complete reports and `link-dependencies.tsv`, preflight, stub overwrite check, live reads, prompt fill. After those it calls `reset_wave(run, 4)` (`iterplan.py:1896-1965`, `qa.py:120-180`).
  - `reset_wave` marks `started` and `filled` rows abandoned, drops the start record and pointers, and `pairs` then no longer refuses (`workers.py:619-633`).
- **`pairs` reset step:**
  - `pairs` calls `reset_wave(run, 4)` when any wave 4 row of any state exists, after the preflight and the refusal check.
  - It marks only `started` and `filled` rows abandoned and drops the start record and pointers.
  - It does this with or without `--rebuild`.
  - No-pair, preflight-stop and refusal-stop calls change no worker row (`iterplan.py:1265-1283`).
- **No pairs:** `pairs` records `no-pairs`, writes an empty `plan/pairs.tsv` and skips the preflight (`iterplan.py:1265-1274`). With pairs, the preflight comes first and its failure is `E-ITER-WORKER-STALLED`, exit 4, before any plan file is written (`iterplan.py:1275-1277`, `workers.py:47-48`).

*Steps 2 to 5*
- **Step 2:** `worker` accepts `--wave`, `--end-check` and `--root` (`iterplan.py:796-823`).
- **Step 3 checks (`check_slices`, `links.py:293-346`):**
  - Failure order and causes are: missing file, fill marker left (still a stub), no recorded stub, text outside the markers changed.
  - The recorded stub comes from `wave_snapshots["4"]` (`cards.py:356-364`).
  - After a review round starts, the snapshot holds the filled, flipped file. `matches_stub` then needs an exact match (`workers.py:446-449`), so a later edit fails.
  - An ISSUE-block mismatch does not skip the pairs; a PAIR-block mismatch does (`links.py:325-332`).
  - **Pair rules:**
    - All five fields are needed and must be non-empty.
    - The type must be a link type.
    - The adjustment may name only the pair's two issues.
    - An issue cannot need itself.
    - Type `none` allows only the adjustment `none` or `confirmed` (`links.py:254-290`).
  - **Adjustment as one line:** an indented continuation after first-line text breaks the `fullmatch`, so it fails. Text that starts on an indented line after the colon passes, because `\s*` matches the newline (`links.py:219-221,233-250`).
- **Flipping:**
  - Flipping needs every report to pass the judging (`iterplan.py:1396-1404`), and each report must have been unchanged for `quiet_seconds` (90).
  - A status line a worker set itself is reset (`cards.py:437-443`).
  - A waiting or reset call returns exit 1 with `waiting`, `why` and `file` (`iterplan.py:1410-1422`).
  - The deadline (`worker_deadline_minutes`, 20) holds only while the report's worker row is `started` or `filled` (`iterplan.py:1054-1068`, `state.py:747-762`).
- **Missing slices file:** with no `slices.tsv` and no `no-pairs`, both verbs fail with exit 1 and say to run `pairs` first (`iterplan.py:1389-1395,1450-1456`).
- **Step 4:**
  - `apply links` judges reports with the same `check_slices`, exits 1 on any problem without writing, and needs every first line to read `Status: complete`.
  - It writes five files: `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv`, `connected.tsv` and `questions.tsv`. The last comes from the cards' `open-questions` (`links.py:350-403`).
  - With no pairs, both verbs return ok and write none of the five (`iterplan.py:1387,1443`).
  - `--dry-run` writes nothing (`links.py:414`).
  - `repeat_safe` requires the dry run to change no file (`links.py:419-429`).
  - Nothing in `links.py` touches GitHub.
- **Step 5:** `prepare qa` has `--target` and `--root`. The links target's wave is 4 (`qa.py:26`, `iterplan.py:1854-1869`).
- **Link types:** the eight listed match `vocabulary.json:264-273`.
- **Gate rule:**
  - The 11 verbs (lift, clear, release, waive, grant, approve, remove, drop, set, decide, override) match as word prefixes, so settle, setup and clearly count.
  - The 5 nouns are whole words, matched case-insensitively.
  - There is no `.` or `;` within the stretch, and the 10 following participles match.
  - The check runs on the lines after the neutral-line cut (`links.py:30-35,285-289`, `links.py:220,225`).

*Ends when*
- **No pairs:** `ends_4` returns true when `no-pairs` is recorded and no `slices.tsv` exists (`state.py:812-816`).
- **Otherwise:**
  - The newest `check links` and `apply links` receipts that carry wave 4 must both be `ok`.
  - A call carries its wave only on exit 0 or 1 (`iterplan.py:291`), and `latest(run, verb, 4)` takes the newest (`state.py:536-541`).
  - A dry run is an `apply links` receipt.
  - `repeat_safe` re-judges the reports and re-runs the dry run (`state.py:821-824`).
  - Then `ledger_gate(run, "links")` must hold (`state.py:825-826`).
- **Ledger test:**
  - The last verdict is PASS.
  - No row whose strictest member is `safety`, `data-loss`, `missing-requirement` or unreadable is unresolved.
  - The candidate (all `plan/links/links-*.md` plus `plan/link-dependencies.tsv`) is unchanged since the round (`review.py:294-326`, `qa.py:144-180`).
  - PASS with deferred Decision rows gives `accepted-at-cap`, and the gate accepts it.
- **Ledger name:**
  - The ledger name hashes the wave 4 config slice plus whichever of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` exist (`qa.py:89-103`).
  - A change to any of them yields a new ledger name, so an earlier PASS is hidden.

*Stops*
- **Listed codes:**
  - `E-ITER-WORKER-STALLED` comes from the preflight (`workers.py:47`).
  - `E-ITER-OVERWRITE-REFUSED` comes from `check_overwrite` (`state.py:654`).
  - `E-ITER-REVIEW-CAP` is raised by `check_cap` with exit 5 (`qa.py:120-139`).
  - `E-ITER-RUN-LOCKED` is exit 4 (`state.py:179-192`).
  - `E-ITER-GH-READ` is exit 3 from `Gh.read` during the live reads of `prepare qa` (`gh.py:311-315`, `iterplan.py:1917`).
  - `E-ITER-NO-REVIEW-ENGINE` appears only in `intake.py` (the engine check at line 473).
- **Shared codes:**
  - `ConfigError` is not a `ValueError`, so `Ctx.config()` lets `E-ITER-CONFIG-INVALID` through with exit 2 (`config.py:90-102`, `iterplan.py:199-204`).
  - `E-ITER-RUN-NOT-FOUND` is exit 2.
  - `E-ITER-USAGE` is exit 2.
- **Config timing:** `pairs` reads the config at its start (`iterplan.py:1245`). `check links` and `apply links` read it only after the no-pairs and no-slices checks (`iterplan.py:1396,1457`).
- **Exit-1 failures that are not stops:**
  - `pairs` with wave 3 not ended.
  - `pairs` with an `@@` marker left in a prompt. It has no code and fails at the first such slice after the earlier files and stubs are written, before `start_wave` and `register_worker` (`iterplan.py:1330-1345`, `cards.py:147-153`).
  - `check links` and `apply links` with no slices and no `no-pairs`, with a failing report, and (`apply links` only) with an incomplete report.
  - `check links` while it waits.
  - `TablesError` and `KeysError` carry exit 1 and no code, so their line shows `E-ITER-USAGE` with exit 1 (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).

**Not verified**
- "gate G5, the link synthesis review": no script under `scripts/` names G5 or "link synthesis". Only `review.py:324` says "G5 and G10" without saying which is which. The text's G5 sits in `SKILL.md:94` and `refs/review.md`, which are documents, not code.
- The text also mentions the section `The worker loop` and the Stops section of `refs/cards.md`. I confirmed only that both headings exist (`cards.md:11,23`). I did not read what they say.
- I did not read `data/tsv-schemas.json`, the `links-report.md` and `prompt-links.md` templates, or `themes.parse_themes`. I did not read `gh.py` beyond `read()`, or `intake.py` beyond the engine check.
- I also did not check non-ASCII title lower-casing, for example whether a character that expands on `.lower()` could add an `i` word character. The text's "only the letters a to z and the digits count" rests on the `[a-z0-9]+` split after `.lower()`.

I ran nothing and did not open `.dev/` or `tests/`.
