sha256 of the file the reader was given: ca8f1629777838a58e4b70c2eadd0415fb82c49b5ced640234eb0e32c41f18a2
reader prompt: ./artifacts/reader-prompts/cards-read-2.md

**Disagreements (A and O)**

1. **A, parenthetical "(no `manifest.tsv` yet)" and "no `manifest.tsv` exists then"**
   - Text, step 1: "stops the call after the reset (when rows existed) and after the inputs, stubs and prompts written so far (no `manifest.tsv` yet)". Also: "With no open in-scope issue it writes nothing and ends there ... (no `manifest.tsv` exists then, so `check cards` fails with "run prepare first" ...)".
   - Code: `iterplan.py:1025` writes `manifest.tsv` only after the batch loop. Nothing deletes an existing one.
   - A worker row exists only after registration (`iterplan.py:1030-1040`), and registration comes after the manifest write. So whenever the first sentence's "when rows existed" applies, an older `manifest.tsv` is already on disk and stays there.
   - The same holds for the no-open-issue case after an earlier successful `prepare`. The early return at `iterplan.py:935-936` leaves the old manifest.
   - Both claims are true only on a first run. `check cards` then reads the old manifest, not "run prepare first".
   - For the failed-read case, the reset at `iterplan.py:945` has already dropped the wave start record. `check cards` would then fail per file with "no recorded stub" (`cards.py:406-410`), not with "run prepare first".

2. **O, "a prompt template that still holds an `@@` marker after its values are filled"**
   - Code: `cards.py:147-153`. The `@@` scan runs on the text after substitution, so it also catches `@@` inside a substituted value.
   - The values include `AREAS`, `CAPABILITY_TAGS` (team-file meanings, `iterplan.py:1011-1016`), `VOCABULARY` and `INPUTS`.
   - The text names only the template as the cause. A team-file meaning containing `@@` also ends `prepare` with exit 1 and no code.
   - The "no code, exit 1, after inputs and stubs written, before any worker is registered" parts match `iterplan.py:1019-1020`.

3. **O, "the prompt must be a new file name inside the run folder that no earlier worker of that stub used"**
   - Code: `workers.py:375-381`. The "used" memory is `snap["prompts"]`, which lives in the wave's start record. `reset_wave` drops that record (`workers.py:632`) when `prepare` is rerun.
   - After a rebuild, a prompt name used before the rebuild is no longer refused. The text states the rule without that limit.
   - The rule is also not complete-claiming for existence: the file need not exist (`_rel` does not check).
   - This is narrow, because `prepare` itself names its prompts `card-NN-r<k>`.

**Notes (N)**

- Step 2: "(`filled`, `failed`, `worker`, `why`)". The failed end-check line also carries `wave` (`iterplan.py:859-865`).
- Step 2 passes `--root` to `--end-check`. The code accepts it but does not use it on that path (`iterplan.py:851-852`).
- Step 1: "needs the wave 1 snapshot (without one it refuses...)". The code (`iterplan.py:927`) also refuses when `keys.tsv` is missing, same code and exit.
- Step 1: the batch order across repositories is `sorted(by_repo)` on the key prefix (`cards.py:40`). The text says only "grouped by repository". This sets the `batch-NN` numbers.
- Step 1: "the overwrite check of each stub (a stub whose worker row is `started` or `filled` refuses...)". The code also requires the stub file to exist (`state.py:652`).
- Left-out list, "no run folder". `open_run` (`state.py:111-112`) gives the same code and exit when the folder exists but `state.json` is missing.
- Ends when: "The newest `check cards` call exited 0". `ends_2` reads the newest receipt that has wave 2 (`state.py:536-541`, `794`). Receipts of calls that exit 2, 3 or 4 carry no wave (`iterplan.py:291`), so such a later call does not override an earlier exit 0.
- Step 3: "On the cards path (wave 2) the one replacement is counted by a `replaced` row". The end-check rule (`workers.py:589-596`) is the same code for waves 3, 4 and 9. Only `check qa` differs, and the text says so.

**What held (compared and equal)**

- **Wave and ids**
  - Worker waves 2, 3, 4 and 9 (`workers.py:23`).
  - Wave numbers 4 for links and 9 for plan (`qa.py:26`).
  - Worker id `card-NN` / `card-NN-r<k>`, with `<k>` the count of distinct ids that held the stub (`iterplan.py:998-999`, `workers.py:636-642`).
- **`prepare` input and output**
  - `BODY_CHARS` cut with no note, comments cut at `COMMENT_CHARS` with a note, comments in GitHub order and unsorted, all pages read (`cards.py:62-75`, `117`).
  - `check cards` does not test that a linked comment exists (`cards.py:237-246`).
  - Files written: `inputs/<key>.md`, stubs, prompts, `manifest.tsv`.
  - Grouping by repository, issue-number order within a group, at most 14 per batch from `card_batch_size`, no mixed repositories (`cards.py:34-44`).
  - The 21 `card_fields` (counted in `vocabulary.json:75-97`).
  - The prompt template path, closed-list words written into the prompt, areas and capability tags from the config (`iterplan.py:1002-1017`).
- **`prepare` order and refusals**
  - Ordering: snapshot refusal (exit 1) before the empty-scope return, then preflight, then the overwrite check, then reset, then inputs, stubs and prompts batch by batch, then manifest, then start record, then registration.
  - Overwrite refusal on `started` or `filled` rows only, exit 4, unless `--rebuild`; `abandoned` or `replaced` rows pass (`state.py:640-659`).
  - The reset: every `started` or `filled` row of wave 2 becomes `abandoned`, pointers and start record dropped, no row deleted (`workers.py:619-633`).
  - A failed comment read after three tries gives exit 3 (`gh.py:24`, `288-315`).
  - Failed read leaves written files, no manifest from this call, no worker registered.
- **Preflight causes**
  - HOME unset or empty, guard not an executable file, the four tools on PATH, `realpath -m` (including OSError and timeout).
  - Project copy against the user or shipped copy, plugin-only copy, no copy, unreadable copy.
  - Front matter fences, exactly the four tools, extra or repeated key, missing `hooks`, hooks block equality (`workers.py:79-213`).
- **`check cards`**
  - The five per-file checks run in the stated order, and a failure skips the card check.
  - Four machine lines plus 21 present and non-empty fields, with early return.
  - Repository against the key's repository.
  - The eight closed-list fields.
  - The three key lists, using `keys.tsv` and `known.tsv`, with no own key.
  - `overlap-candidates` accepts the own key.
  - Gate kind and its colon text.
  - `area` and `needs` against the config.
  - `open-questions`: three parts, optional dash, kind, `answered` plus link regex, gate-kind answers.
  - Flip only after all files pass and the file is quiet for 90 s.
  - Deadline: unchanged since the current worker's registration and 20 minutes passed. A stub with no `started` or `filled` row has no deadline.
  - Exit 1 with `waiting`, `why`, `file`.
  - A fill marker fails as "still a stub".
  - A foreign `Status: complete` is reset only when all files pass, with `why` "a worker flipped the status itself".
  - `problems` and `first` printed, with `errors` in the receipt.
- **Repair**
  - `prepare --rebuild` backs up each started stub.
  - `worker --take-over` moves the lock, restores `started` stubs of any wave, marks them `abandoned`, starts nothing (`workers.py:599-616`, `state.py:195-201`).
- **Worker loop**
  - End-check order: install hashes, then foreign changes (restore, report new), then the guard log, then each stub.
  - Only the installed-file stop marks the run stopped.
  - The replacement rules: id regex and 64-character limit, new id, stub exists and was in the wave snapshot, first line `Status: incomplete`.
  - Exit 2 refusals change nothing.
  - The replaced-once stop is exit 4 at registration.
  - `failed_jobs_stall` counts `replaced` rows only.
  - After `--take-over`, an `abandoned` row does not use up the replacement.
  - The `prepare --rebuild` stop at registration, after the earlier batches' workers are registered.
  - `check qa` stalls on two or more worker ids for the stub (`iterplan.py:2055-2060`).
- **Stops and left-out list**
  - All stop codes and exits listed.
  - After an installed-file stop every verb except `status` refuses with exit 4, `--take-over` included (`state.py:716-723`, `iterplan.py:394-396`, `2551`).
  - No lock gives the same code (`state.py:183-185`, `197-198`).
  - E-ITER-USAGE, E-ITER-CONFIG-INVALID exit 2, and E-ITER-USAGE with exit 1 for table and key errors (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
  - A `config.lock.json` that is not readable JSON gives E-ITER-RUN-NOT-FOUND (`iterplan.py:199-204`).
  - Exit 1 for `prepare` without a snapshot.

**Not read or not verified**

- `refs/review.md`, `SKILL.md` (only the gate "G2" label in its wave table, `SKILL.md:92`), the worker rule of `SKILL.md`, the templates (`prompt-card.md`, `card-file.md`) and the agent file itself.
- `qa.py` beyond `TARGET_WAVE`, `review.py`, `snapshot.py` and `config.validate` internals. `config.validate` was checked only for the exception class and exit code.
- The guard hook's own behaviour and the guard log writer, so the claim that the guard log gets a line per worker call is unchecked.
