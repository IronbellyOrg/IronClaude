sha256 of the file the reader was given: 08dea3dcc88cc827d1b7eea415e77438ca3b06bace587ad09bf011bf7ea855c4
reader prompt: ./artifacts/reader-prompts/cards-read-12.md

I found no A (text states something wrong) or O (text omits a condition) disagreements. Every claim I could tie to the code held. The only differences are three small wording points, listed as N below.

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. I did not read `.dev/`, `tests/` or any design document.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **"with no open in-scope issue it writes nothing and ends there"**
   - In `scripts/iterplan.py:935-936` the call returns `Result("ok", 0, {"batches": 0, "issues": 0})`.
   - `_finish` (`scripts/iterplan.py:281-306`) still writes a record line and a receipt that carries wave 2 with status `ok`.
   - No wave file is written, so "writes nothing" holds for the wave's files. The run record and receipt are written on every call that holds the lock.
2. **"must hold words of `data/vocabulary.json`"** (the eight closed-list fields)
   - `check_card` (`scripts/lib/cards.py:283-287`) uses `value in allowed`. The whole field must equal exactly one word of the list.
3. **"made one neutral line (… control characters dropped) and cut at `WORKER_TEXT_CAP`"**
   - `untrusted_title` (`scripts/lib/render.py:58-66`) drops more than control characters. It also drops format, private-use, surrogate and line/paragraph-separator characters.
   - A cut line ends in `...` (it is cut to cap-3 characters plus the dots).
   - Neither detail changes any check the text lists.

## What held (compared and equal)

**Step 1, `prepare`**
- **No snapshot:** `prepare` without a snapshot (or without `keys.tsv`) gives `E-ITER-SNAPSHOT-COUNT`, exit 1 (`scripts/iterplan.py:926-928`, `656-665`).
- **Issue selection:** it takes the open issues of the in-scope repositories from `keys.tsv` (`:929-934`).
- **Comment reads:**
  - Comments are read with `--paginate --slurp`, so every page is read (`scripts/lib/gh.py:334-342`).
  - `TRIES` is 3 and the failure is `E-ITER-GH-READ`, exit 3 (`gh.py:24`, `288-315`).
- **Cuts:**
  - The body is cut at `BODY_CHARS` with no note (`scripts/lib/cards.py:117`).
  - The comments are joined in GitHub's order with no sort, and cut at `COMMENT_CHARS` with a note (`:62-75`).
  - `answered_ok` checks only the form of the link and that the issue number matches (`:237-246`), so a linked comment's existence is not checked.
- **Files written:**
  - `inputs/<key>.md` is written per issue, then the stub and the prompt per batch, then `manifest.tsv` (`:961-1025`).
  - The worker id is `card-NN`, or `card-NN-r<k>` with `k` the count of distinct worker ids that ever held the stub (`:998-999`; `workers.py:636-642`).
- **Batching:** groups are sorted by repository key, each group is in issue-number order and cut at `card_batch_size` (14), and a batch never mixes repositories (`cards.py:34-44`; `thresholds.json`).
- **Order of work:** the order matches `scripts/iterplan.py:935-1040`.
  - Return on no issues.
  - Preflight.
  - The `check_overwrite` pass over every stub.
  - `reset_wave` when any wave 2 row exists, in any state.
  - Inputs, stubs and prompts, batch by batch.
  - `manifest.tsv`.
  - `start_wave`.
  - Register one worker per batch.
- **Overwrite check:**
  - It refuses with exit 4 when the stub file exists and a worker row for it is `started` or `filled`, unless `--rebuild` is given. With `--rebuild` it backs the stub up (`scripts/lib/state.py:640-659`).
  - A stub whose rows are all `abandoned` or `replaced` is overwritten without `--rebuild`.
  - A second plain `prepare` is refused because the first registers its workers as `started`.
- **`reset_wave`:** it turns `started` and `filled` rows to `abandoned`, removes the wave's pointers, and drops its start record. No row is deleted (`workers.py:619-633`).
- **`start_wave`:**
  - It runs the preflight again (`workers.py:235-275`).
  - It calls `check_install` (the hashes cover scripts, data, templates, agent, guard and team file), which marks the run stopped and raises `E-ITER-OVERWRITE-REFUSED` on a difference. It is skipped when no earlier hashes were recorded (`state.py:687-705`).
  - It then records the current hashes and makes the snapshot with backups.
- **Failed comment read:** it stops the call after the reset and the files already written, with no `manifest.tsv` written by this call and no worker registered.
- **Preflight causes** (`workers.py:131-213`):
  - `HOME` unset or empty.
  - Guard script absent or not an executable file.
  - `jq`, `realpath`, `find` or `timeout` missing from the PATH.
  - `realpath -m` failing, not runnable, or timing out.
  - A project copy that is neither the user-level nor the shipped copy.
  - Only a plugin copy, or no copy at all.
  - Front-matter wrapping, tools equal to {Read, Grep, Glob, Edit}, no extra or repeated key, the `hooks` key present and its block equal to the guard hook, and an unreadable copy.
  - All of these stop with `E-ITER-WORKER-STALLED`, exit 4.
- **Prompt and card fields:**
  - The prompt template path is as stated (`scripts/iterplan.py:958`).
  - `card_fields` holds 21 entries.
  - The vocabulary, areas and capability tags are filled in from the data and the team file (`:1001-1018`).

**Step 3, `check cards`**
- **File checks:** the five file checks run in the stated order and a failing file gets no card check (`cards.py:396-422`). The status flip is the only text difference `matches_stub` allows.
- **Reading a card:** `parse_cards` makes each field line and each continuation line (two spaces or `- `) one neutral line cut at 500 (`:195-216`).
- **Card checks** (`:249-353`) all match the text:
  - Machine lines and fields present and non-empty, with an early return.
  - Repository matches the key's repository.
  - The eight closed-list fields.
  - `hard-depends-on`, `blocks`, `soft-related`: keys known from `keys.tsv` or `known.tsv`, and not the card's own key.
  - `overlap-candidates`: `<key>:<type>`, own key allowed.
  - `gate`: the kind before the colon, and text required unless the kind is `none`.
  - `area` and `needs` against the team file.
  - `open-questions`: optional leading dash, three non-empty parts, kind in the vocabulary, and the `answered <link>` form on the card's own issue.
  - A `gate` question answered only by `not-now`, `issue-owner-decides` or an answered link.
- **Flip and wait:**
  - The flip happens only when no file has a problem, and only after `quiet_seconds` (90) (`scripts/iterplan.py:1075-1087`; `cards.py:425-451`; `state.py:747-762`).
  - The deadline is `worker_deadline_minutes` (20), applied to the file's mtime against the latest `started` or `filled` row's `started_at`. With no such row there is no deadline.
  - The output keys are `waiting`, `why` and `file`, with exit 1, and `errors` lists every waiting file.
  - A `Status: complete` the checker did not flip is reset to `incomplete`, with `why` reading "a worker flipped the status itself" when the first waiting file is a reset.
  - The reset happens only after all files pass.
- **Failed check output:** `problems` and `first` are printed, and every problem goes in the receipt's `errors`.

**Repair paragraph**
- **`prepare --rebuild`:** it does what the text says.
- **`worker --take-over`:**
  - It moves the lock.
  - It abandons every `started` row of any wave, and puts each such stub back from its wave's backup.
  - It starts nothing (`workers.py:599-616`; `state.py:195-201`).

**Worker loop**
- **Waves:** `WORKER_WAVES` is (2, 3, 4, 9), and `qa.TARGET_WAVE` is `{"links": 4, "plan": 9}` (`scripts/lib/qa.py:26`).
- **`--end-check` order** (`workers.py:465-586`):
  - `check_install` first, which marks the run stopped.
  - Then the foreign-change and new-file check, which restores from backup, records the stop and raises exit 4, but does not mark the run stopped.
  - Then the per-worker guard-log check, then the stub check.
  - The not-compared set is `record.md`, `state.json`, `run.lock`, `workers.tsv`, the four folders and `.tmp-*` (`:42-43`, `217-228`).
  - Failed output has the keys `wave`, `filled`, `failed`, `worker`, `why`.
- **Replacement path** (`scripts/iterplan.py:837-899`; `workers.py:304-431`):
  - The `--wave` and `--id`/`--prompt` usage checks, then the worker-wave check and the preflight inside `start_wave`, then the registration checks.
  - The id regex allows 64 characters.
  - The id must be new.
  - The stub must exist, be in the start record, and start with `Status: incomplete`.
  - A replaced stub stalls with exit 4.
  - A prompt name already used for that stub since the start record is refused, and `reset_wave` drops that list.
  - Every path must lie inside the run folder.
  - Only `started` and `filled` rows become `replaced`.
  - An `abandoned` row does not use up the replacement.
- **Stall tests** (`workers.py:371`, `589-596`; `scripts/iterplan.py:2055-2060`):
  - The wave-independent `replaced` row tests in `failed_jobs_stall` and `register_worker` match.
  - The third test in `check qa` counts worker ids (two or more stall it).

**Ends when**
- `ends_2` and the receipt wave rule (exit 0 or 1 carries the wave) match (`state.py:792-796`; `scripts/iterplan.py:291`).
- Gate G2 matches `SKILL.md:92`.

**Stops and left-out list**
- **Raise sites:** `E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED` and `E-ITER-RUN-LOCKED` all arise where the text says (`state.py:179-205`, `716-723`).
- **Stopped run:** a stopped run refuses every verb that needs a run except `status` (which has `needs_run=False`), and `--take-over` through `refuse_if_stopped` (`scripts/iterplan.py:385-403`).
- **`E-ITER-GH-READ`:** `prepare` is the only verb of this wave that calls GitHub.
- **Left-out list:**
  - Usage, run-not-found and config-invalid conditions and their exit codes match.
  - `worker` does not read `config.lock.json`.
  - The `facts.json` timing is right for `check cards`, `worker`, and `prepare` (wave start only).
  - The `@@` marker failure is exit 1 with no code.
  - Key and table errors show `E-ITER-USAGE` with exit 1 (`scripts/iterplan.py:309-317`; `keys.py:19-22`; `tables.py:20-24`).

## Not verified

- **Not read:** `templates/prompts/prompt-card.md`, `templates/card-file.md`, the guard script, `agents/iterplan-worker.md`, `SKILL.md` ("the worker rule") and `refs/review.md`. I read only the code the text names, plus the `qa.TARGET_WAVE` line, the thresholds and vocabulary values, the TSV schema columns, and `render.py`'s `untrusted_title` and `drop_controls`.
- **What the guard script and snapshot files contain:** I did not read the guard script, so I did not check that it writes the log line `--end-check` looks for. The code that writes `keys.tsv` and `known.tsv` (`snapshot.py`) is outside the listed files.
- **Sentences I could not tie to code:** the statements that the driver "does all the counting and all the checking" and that waves 3, 4 and 9 point to this loop.
