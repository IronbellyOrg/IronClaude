sha256 of the file the reader was given: 58efde957203ac7c752d2fdafbd5e48dd331886bcbd9a330ad70c55cbb1b4c07
reader prompt: ./artifacts/reader-prompts/cards-read-7.md

I found one omission and no places where the text states something the code does not do. The comparison covered all of `cards.md` (lines 1 to 27) against the code you listed. I also read `qa.py`, `render.py` and `vocabulary.json` for the few facts the text rests on.

## Disagreements (A and O)

**O-1 (COMPLETE-CLAIMING): the card checks run on cleaned and cut text, and the text does not say so.**
- Text, step 3 (line 7): "For each card: the four machine lines … must be present and every card field must be present and not empty … the closed-list fields … must hold words of `data/vocabulary.json`; `hard-depends-on`, `blocks` and `soft-related` must be `none` or a comma list of keys …"
- The list reads as the whole rule for a card.
- Code: `cards.py:195-216` (`parse_cards`) passes every field's first line and every continuation line through `render.untrusted_title(..., WORKER_TEXT_CAP)`. `WORKER_TEXT_CAP` is 500 (`cards.py:27`).
- `render.py:58-66` and `render.py:44-46` show what that call does:
  - It collapses all whitespace to single spaces.
  - It turns backticks, `<` and `>` into spaces.
  - It turns `[` and `]` into `(` and `)`.
  - It cuts the line at 500 characters, keeping 497 plus `...`.
- `check_card` (`cards.py:249-353`) judges only this cleaned value.
- So a card line over 500 characters is cut before any check. A long key list or a long `needs` list then ends in a broken last item and fails. A long `open-questions` line is cut inside its answer and its link, so it fails the three-part or link test.
- The text names no length limit, and `WORKER_TEXT_CAP` is not mentioned anywhere in `cards.md`.

## Notes (N)

- **N-1.** Line 5: "without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1" is a failed call, not a refusal. `_no_snapshot` (`iterplan.py:656-665`) returns status `failed`, exit 1, with the code in the key-value pairs. The "Stops" paragraph already lists it as a non-stop exit 1.
- **N-2.** Line 5: "With no open in-scope issue it writes nothing". No run file is written (`iterplan.py:935-936`), but the call still writes a record line and a receipt through `_finish` (`iterplan.py:281-306`).
- **N-3.** Line 27: "no `facts.json`, at the start of the call for `check cards` and `worker`". For `worker`, the usage checks (`--wave`, `--id`, `--prompt`) run first (`iterplan.py:849-876`). `facts.json` is read when the arguments of `end_check` or `start_wave` are evaluated.
- **N-4.** Line 16: the text lists "a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too". The code checks the guard log first. A worker with no log line is never compared against its stub (`workers.py:541-575`). This is an order difference only.
- **N-5.** Line 7: `overlap-candidates` is read as `<key>:<type>`, and the type after the colon is not stripped (`cards.py:294-299`). `gate` is stripped (`cards.py:303-311`). The text shows `<key>:<type>` with no space, so it is not wrong. Someone copying the `kind: text` style of `gate` would fail the overlap check.

## What held (compared and equal)

**Opening and the `prepare` verb**
- Line 3: the worker loop is shared by waves 2, 3, 4 and 9 (`workers.py:23`). `start_wave` is called with 2, 3 and 4 (`iterplan.py:1029, 1166, 1353`), and a reviewer uses `qa.TARGET_WAVE` = links 4, plan 9 (`qa.py:26`).
- Line 5, input and snapshot rules:
  - The snapshot and `keys.tsv` requirement, and open rows of in-scope repositories (`iterplan.py:926-934`).
  - Comments are read with every page (`--paginate --slurp`, `cards.py:62-75`) and three tries then `E-ITER-GH-READ` exit 3 (`gh.py:24, 311-315`).
  - `BODY_CHARS` and `COMMENT_CHARS` cut as described: the body has no note, and the comments get a note after the cut and are not sorted (`cards.py:25-26, 73-75, 117`).
  - Each `inputs/<key>.md` is written as that issue's comments are read (`iterplan.py:971-982`).
- Line 5, batching and worker ids:
  - Grouping by repository key sorted, then issue number, then chunks of `card_batch_size` (14); `batch-NN` is two digits (`cards.py:34-44`).
  - Worker id `card-NN` or `card-NN-r<k>`, with `k` the count of ids that ever held the stub, in any state (`iterplan.py:998-999`, `workers.py:636-642`).
- Line 5, order of work and failure cases:
  - The no-issue exit comes before the preflight (`iterplan.py:935-938`).
  - Order: preflight, overwrite check per stub, reset of wave 2 records when any row exists, inputs/stubs/prompts per batch, `manifest.tsv`, `start_wave`, then registration (`iterplan.py:938-1040`).
  - `reset_wave` effects match the text: started/filled become abandoned, pointers and the start record are dropped, no row is deleted (`workers.py:619-633`).
  - Overwrite refusal: only `started` or `filled` rows trigger `E-ITER-OVERWRITE-REFUSED` exit 4; `--rebuild` backs up first (`state.py:640-659`). This gives "a second plain `prepare` is refused" and "abandoned or replaced is overwritten without `--rebuild`".
  - `start_wave`: preflight again, install-hash comparison only if a baseline exists, stop marking, recording the new hashes, and the snapshot with backups (`workers.py:235-275`, `state.py:662-705`).
  - The partial-write description after a failed comment read, and the `@@` marker failure (exit 1, no code, no worker registered; `cards.py:147-153`, `iterplan.py:1001-1020`).
  - The `E-ITER-GH-READ` failure keeps an earlier `manifest.tsv`.
- Line 5, preflight causes (`workers.py:131-213`): every cause in the text matches the code, and I found none missing.
  - `HOME` unset or empty, the guard not an executable file, and the four tools missing from `PATH`.
  - `realpath -m` not accepted, unrunnable, or timing out (10 seconds).
  - A project copy differing from both the user copy and the shipped copy, including when neither exists.
  - A plugin copy only, or no installed copy.
  - An unreadable copy.
  - The `declares_guard` rules (`workers.py:79-114`): `---` wrapping, tools exactly Read, Grep, Glob and Edit, no extra or repeated keys, `hooks` present, and the hooks block equal line by line.
- Line 5, "21 card fields" is correct: `card_fields` has 21 entries. The allowed words, areas and capability tags come from the vocabulary and the team file (`iterplan.py:1002-1017`, `cards.py:125-144`).

**`check cards` (line 7)**
- The five file checks and their order (exists, no marker, stub recorded, text outside markers equal with only the first-line flip allowed, card set equal), and "gets no card check" (`cards.py:396-419`).
- Missing or empty manifest gives "run prepare first" (`cards.py:375-376`).
- A card with a missing or empty field gets no further check (`cards.py:254-263`).
- The repository check, and the eight closed-list fields exactly (`cards.py:264-287`).
- The `hard-depends-on`, `blocks` and `soft-related` rule, including `keys.tsv` or `known.tsv` and "not its own key" (`cards.py:223-234, 387-391`).
- The `overlap-candidates` rule, including that its own key is not refused (`cards.py:290-302`).
- The `gate` rule (`cards.py:303-311`); the `area` and `needs` rules (`cards.py:312-321`).
- The `open-questions` rules (`cards.py:322-352`):
  - Three non-empty parts and an optional leading dash.
  - The kind from the vocabulary.
  - The exact `answered` link pattern (`cards.py:237-246`).
  - The gate-kind answers `issue-owner-decides` and `not-now`, or an `answered` link.
  - "Does not check that a linked comment exists."
- Flip and wait behaviour:
  - Flipping happens only when no problem was found in any file, and per file after `quiet_seconds` (90) (`iterplan.py:1071-1100`, `state.py:747-762`).
  - A "waiting" result has exit 1 and prints `waiting`, `why` and `file`.
  - The deadline rule uses the last `started` or `filled` row, and no such row means no deadline (`iterplan.py:1054-1068`).
  - A fill marker fails as "still a stub".
  - A worker-set or edited `Status: complete` is put back to `Status: incomplete`, and `why` says "a worker flipped the status itself" (`cards.py:425-451`).
  - Every waiting file is in `errors`.
- Line 9:
  - `problems` and `first`, with errors in the receipt.
  - `--rebuild` backs up each started stub.
  - `--take-over` moves the lock and puts back every `started` stub (any wave) and marks it abandoned. It starts nothing (`workers.py:599-616`, `state.py:195-201`).

**The worker loop (lines 13 to 17)**
- End check order: install check, then foreign changes restored from backup and new files reported, with `E-ITER-OVERWRITE-REFUSED` exit 4 before any job is judged. Only the installed-file stop marks the run stopped (`workers.py:496-536`, `state.py:687-705`).
- Then stub comparison and the guard-log failure, removal of pointers, and the exit 1 key-value pairs `wave`, `filled`, `failed`, `worker`, `why` (`iterplan.py:851-874`).
- Replacement rules (`workers.py:304-431`):
  - The id regex and the "new in the run" rule.
  - A new prompt name that no earlier worker of that stub used since the start record.
  - The stub must be in the wave snapshot and begin with `Status: incomplete`.
  - The previous worker becomes `replaced`, and the stub is restored from backup.
  - An argument refusal is exit 2 with nothing changed.
  - A stub already replaced is `E-ITER-WORKER-STALLED` exit 4.
- The replacement counting, and the claim that it is the same on every worker wave:
  - Replacement is counted only by a `replaced` row (`failed_jobs_stall`, `workers.py:589-596`).
  - Registration stalls on the same row.
  - A `prepare --rebuild` stops at that batch's registration, after the files are rewritten and the earlier workers are registered.
  - A restart after `--take-over` leaves an `abandoned` row, not `replaced`.
- `check qa` has the extra test of two or more worker ids, which stalls the first failed check (`iterplan.py:2055-2060`).

**"Ends when" and "Stops" (lines 21 to 27)**
- "Ends when": only exit 0 or 1 carries a wave (`iterplan.py:281-306`). `ends_2` needs the newest wave-2 `check cards` to be `ok` and every `cards/batch-*.md` to read `Status: complete` (`state.py:792-796`). Gate G2 appears in `SKILL.md:92`.
- "Stops":
  - The four `E-ITER-WORKER-STALLED` causes.
  - The `E-ITER-OVERWRITE-REFUSED` causes. This includes "the run is marked stopped, and every later verb except `status` refuses with exit 4" (`state.py:179-192, 716-723`): `status` is registered with `needs_run=False` (`iterplan.py:2551`), and `worker --take-over` goes through `refuse_if_stopped` (`iterplan.py:394-396`). A verb that needs the lock checks the lock first (`state.py:179-192`).
  - The `E-ITER-RUN-LOCKED` causes, including `--take-over` with no lock.
  - `E-ITER-GH-READ` from `prepare` only.
- The "Left out" paragraph: every `E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` case, and the exit-1 failures. A run-table or key-rule failure shows `E-ITER-USAGE` with exit 1, because `TablesError` and `KeysError` carry exit 1 and no code (`iterplan.py:309-317`).

## Not verified, not read

- I did not open `templates/prompts/prompt-card.md`, `templates/card-file.md`, the agent file, the guard script `iterplan-worker-guard.sh`, or `SKILL.md`'s worker rule. This leaves line 13's loop step 1 ("Start the registered workers, all of the wave together") unverified, because it is a `SKILL.md` instruction and not code.
- I read `snapshot.py` only at `load_current`, `render.py` only at `untrusted_title` and its helpers, `qa.py` only for `TARGET_WAVE`, and `vocabulary.json` only for the card keys.
- I did not check the `state` column values of `keys.tsv` or `data/tsv-schemas.json`.
- I did not check how `intake` writes `config.lock.json` or `facts.json`.
- I did not check the sentence "a plugin copy ignores the guard hook" as a fact about Claude Code. It is only the code's own stated reason.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `refs/cards.md`, `scripts/lib/cards.py`, `scripts/lib/workers.py`, `scripts/lib/gh.py`, `scripts/lib/state.py`, `scripts/lib/keys.py`, `scripts/lib/tables.py`, `scripts/lib/config.py`, `scripts/lib/render.py`, `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`.
