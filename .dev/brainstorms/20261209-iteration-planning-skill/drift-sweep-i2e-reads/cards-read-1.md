sha256 of the file the reader was given: 187281e96d3a9d6a836e70028cf17ce003d42e7f73ef03ee9b1dd0520cb4d73a
reader prompt: ./artifacts/reader-prompts/cards-read-1.md

No disagreement of type A (text states something wrong) turned up. I found two omissions (O) and a few wording notes (N). Everything else in the text matched the code.

## Disagreements

**O1. "one prompt `prompts/card-NN.md` per batch (`card-NN-r<k>.md` after a rebuild)"**
- Code: `iterplan.py:998-999`. The worker id is `card-NN`, plus `-r<len(earlier)>` whenever `workers.worker_ids_for` finds any earlier worker row for that stub. That function is `workers.py:636-642`.
- The suffix does not depend on `--rebuild`. A plain `prepare` also gets `card-NN-r1` when all earlier rows are `abandoned` or `replaced`. The text itself says that case is overwritten without `--rebuild`, for example after `worker --take-over`.
- `k` is the number of distinct worker ids that ever held the stub, not a count of rebuilds.
- A reader would expect `card-NN.md` after a plain re-`prepare`.

**O2. The "Left out of the list above" paragraph, entry `E-ITER-RUN-NOT-FOUND` (exit 2: "no run folder, no `config.lock.json` or `facts.json`, or an argument of `worker` that is refused")**
- Code: `iterplan.py:199-204` (`Ctx.config`). A `config.lock.json` that exists but is not valid JSON, or whose content raises `ValueError`, also ends with `E-ITER-RUN-NOT-FOUND`, exit 2, message "config.lock.json is not readable".
- The text reads as the whole cause list for that code and omits this one.
- This is also the reason `E-ITER-CONFIG-INVALID` is narrower than the text suggests. `ConfigError` is not a `ValueError` (`config.py:90`), so only a file that parses and then fails validation reaches `E-ITER-CONFIG-INVALID`. The text's one-line cause for that code is correct.

## Notes (wording only)

- **N1.** Step 3 says "a line it set itself is put back to `Status: incomplete`". The code `flip_when_quiet` (`cards.py:437-443`) resets any first line of `Status: complete` unless the file is byte for byte what the checker flipped, which it tracks by hash. Any edit to an already flipped file is reset too, and `why` then shows the same "a worker flipped the status itself" text.
- **N2.** Step 1 says that with no open in-scope issue prepare "writes nothing". It exits 0 with `batches=0 issues=0` (`iterplan.py:935-936`). The generic run record line and the receipt are still written (`_finish`, `iterplan.py:281-306`). No wave 2 file is written.
- **N3.** The failed-comment-read sentence says the call stops "after the inputs and stubs written so far". The prompts of the batches already done are written as well (`iterplan.py:1021-1023`). `manifest.tsv` is not written, because it comes after the loop (`iterplan.py:1025`).
- **N4.** Step 2 gives `worker --wave <n> --end-check --root <checkout>`. `--root` is accepted but not used on the `--end-check` path (`iterplan.py:851-852`). It only matters when starting a worker.
- **N5.** "`worker --take-over` ... puts the stub of each job still `started` back" is true only when the wave's backup copy of the stub exists (`workers.py:611-613`). It also acts on `started` rows of every wave, not only wave 2 (`workers.py:606-614`).

## What I compared and found equal

**Step 1 (prepare)**
- **No snapshot:** `E-ITER-SNAPSHOT-COUNT`, exit 1 (`iterplan.py:656-665`, called at `:927-928`).
- **Comment reads:** every page (`cards.py:62-68`, `gh.py:334-342`) and three tries then `E-ITER-GH-READ` exit 3 (`gh.py:24, 288-315`).
- **Cuts:** the body is cut at `BODY_CHARS` with no note (`cards.py:117`). The joined comments are cut at `COMMENT_CHARS` with a note and are not sorted (`cards.py:69-75`).
- **Batching:** grouped by repository, issue number order, at most `card_batch_size` (14), never mixing repositories (`cards.py:34-44`).
- **Empty case:** with no open in-scope issue, prepare ends before the preflight, and `check cards` then fails with "run prepare first" (`cards.py:375-376`). A missing or header-only manifest both give that problem.
- **Order of steps:** preflight, then overwrite check per stub, then wave 2 reset, then inputs, stubs and prompts batch by batch, then the manifest, then `start_wave`, then one registration per batch (`iterplan.py:938-1040`).
- **Overwrite check:** a `started` or `filled` row refuses with `E-ITER-OVERWRITE-REFUSED` exit 4 unless `--rebuild`. `abandoned` and `replaced` rows do not refuse. A second plain prepare is refused (`state.py:640-659`).
- **Reset:** it runs when any wave 2 row exists in any state. `started` and `filled` become `abandoned`, pointers are removed, the start record is dropped, no row is deleted (`workers.py:619-633`).
- **Preflight causes:** every cause listed is in `workers.py:131-213` and `:79-114`.
  - `HOME` unset or empty, guard not an executable file, missing `jq`, `realpath`, `find` or `timeout`.
  - `realpath -m` failing, cannot run, or timing out.
  - A project copy differing from both the user copy and the shipped copy (so also when neither exists).
  - A plugin-only copy, no copy at all, or a copy that cannot be read.
  - Front matter not wrapped in `---`, tools not exactly Read, Grep, Glob and Edit, an extra or repeated key, no `hooks`, or a different hooks block.
- **Prompt and fields:** the prompt template is `prompt-card.md` (`iterplan.py:958`). `card_fields` has 21 entries (`vocabulary.json:75-97`). Closed-list words come from the vocabulary and the areas and capability tags from the team file (`iterplan.py:1005-1017`, `cards.py:125-144`).
- **Template marker failure:** the `@@` marker failure has no code and exit 1 (`iterplan.py:1019-1020`).

**Step 3 (check cards)**
- **Per-file order:** missing file, fill marker, no recorded stub, text outside markers changed (first-line flip allowed), cards not equal to the batch's issues (`cards.py:396-419`). A failing file gets no card check.
- **Machine lines and fields:** machine lines must be present. The 21 fields must be present and not empty. A card failing this gets no further check (`cards.py:254-263`).
- **Repository check:** the repository on the card must match the key's repository.
- **Closed-list fields:** exactly the 8 named fields (`cards.py:273-287`).
- **Key lists:** the three key-list fields use `keys.tsv` plus `known.tsv`, and may not name the card's own key (`cards.py:223-234, 387-391`).
- **overlap-candidates:** it takes `<key>:<type>`, and the own key is not refused (`:290-302`).
- **gate:** the kind is checked and text after a colon is required unless `none` (`:303-311`).
- **area and needs:** both are checked against the team file (`:312-321`).
- **open-questions:** optional leading dash, three non-empty parts, kind from the vocabulary. An `answered` answer must be the exact comment link on the card's own issue. A `gate` question needs `issue-owner-decides`, `not-now` or an `answered` link (`:322-352`; `vocabulary.json:187-196`).
- **Flip and wait:**
  - The flip happens per file, only after all files pass and the file has been quiet for `quiet_seconds` (90).
  - `deadline` needs a file unchanged since the registered worker's start plus `worker_deadline_minutes` (20), and a stub with no `started` or `filled` row has no deadline (`state.py:747-762`, `iterplan.py:1054-1068`).
  - A wait prints `waiting`, `why`, `file`, exit 1 (`iterplan.py:1088-1100`).
  - A worker-set flip is reset only after all files pass (`cards.py:425-451`).
- **Output:** a failure prints `problems` and `first`. `errors` goes to the receipt (`iterplan.py:1075-1082`).

**Repair paragraph**
- `prepare --rebuild` backs up each started stub and re-registers workers.
- `--take-over` moves the lock, abandons `started` jobs, restores their stubs, and starts nothing. A restart afterwards uses the replacement command and leaves the one replacement unused (`workers.py:371-393, 599-616`).

**Worker loop**
- **Wave numbers:** the worker waves are 2, 3, 4, 9 (`workers.py:23`). Merge is wave 3 (`iterplan.py:1166`). Links slices are wave 4 (`:1353`). Reviewer waves are links 4 and plan 9 (`qa.py:26`).
- **End check order:** installed-file check first (this marks the run stopped), then foreign changes (restore, then stop, no marking). Then the guard log, then each stub, then pointer removal (`workers.py:465-586`). The failure output keys are `filled`, `failed`, `worker`, `why`.
- **Replacement rules:** id regex (max 64 characters), id new in the run, prompt under a new name not used by an earlier worker of the stub, stub still `Status: incomplete` and part of the wave snapshot (`workers.py:317-381`).
- **Replacement effects:** exit 2 refusals come before any change. A stub already replaced once stops with `E-ITER-WORKER-STALLED` exit 4. The replacement marks `started` and `filled` rows `replaced` and restores the stub. `failed_jobs_stall` counts `replaced` rows only (`workers.py:589-596`). `prepare --rebuild` stops at the registration of the affected batch, after the earlier batches are registered.
- **Review path:** `check qa` counts worker ids, and two or more stall it (`iterplan.py:2055-2060`).

**Ends when and Stops**
- **Ends when:** the newest `check cards` ok plus every batch file reading `Status: complete` (`state.py:792-796`).
- **Stalled:** `E-ITER-WORKER-STALLED` exit 4 for a failed preflight, a stub already replaced, a failed replacement, and a wave with no start record (`workers.py:330, 481`).
- **Overwrite refused:** the listed causes. `check_install` marks the run stopped, and `hold` then refuses every verb that needs a run. `status` has `needs_run=False` and does not call `refuse_if_stopped` (`iterplan.py:2551`). `--take-over` calls `refuse_if_stopped` (`iterplan.py:394-397`).
- **Run locked:** both `E-ITER-RUN-LOCKED` causes (`state.py:179-201`).
- **GH read:** `E-ITER-GH-READ` comes from `prepare` only. `check cards` and the worker verb make no GitHub call.
- **Left-out codes:** the `E-ITER-USAGE` causes and the `E-ITER-CONFIG-INVALID` cause. Table and key errors show `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`; `tables.py:20-24`, `keys.py:16-22`).

## Not verified

- "from the wave 1 snapshot": the code reads open in-scope rows from `keys.tsv` (`iterplan.py:930-934`). Whether `snapshot.write_pull` writes that file was not read, because `snapshot.py` is outside the list.
- "gate G2, cards": no `G2` appears under `scripts/`.
- `config.validate`: I did not read it, so I did not check that it always raises `E-ITER-CONFIG-INVALID` and never `E-ITER-CONFIG-MISSING`.
- `render.untrusted_title`, `render.drop_controls` and `qa.py` internals beyond line 26.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `refs/cards.md`
- `scripts/lib/cards.py`, `workers.py`, `gh.py`, `state.py`, `keys.py`, `tables.py`
- `scripts/lib/config.py` (partial: the `ConfigError` class and grep hits only)
- `scripts/iterplan.py`
- `data/thresholds.json`, `data/vocabulary.json`
