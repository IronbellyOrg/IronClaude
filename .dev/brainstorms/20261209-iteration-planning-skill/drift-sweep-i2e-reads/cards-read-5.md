sha256 of the file the reader was given: c2355fed51e4a6c3ac1383dd64bbb9753e2b95bc268cc1293927681773001b50
reader prompt: ./artifacts/reader-prompts/cards-read-5.md

I found one disagreement of type A and no type O. Four wording notes (N) follow.

## Disagreements (A and O)

**A-1. The "Left out of the list above" sentence says every verb can give E-ITER-CONFIG-INVALID.**
- Text: "Left out of the list above, because every verb of an existing run can give them: ... `E-ITER-CONFIG-INVALID` (exit 2: the run's `config.lock.json` does not validate)".
- Code: only a verb that calls `Ctx.config()` validates the file (`iterplan.py:190-204`, via `config.validate`, which raises ConfigError with code E-ITER-CONFIG-INVALID and exit 2).
- `worker` never calls it. `_worker` (`iterplan.py:837-899`) reads only `facts.json`, through `_config_path` (`iterplan.py:833-834`). `quiet` (`iterplan.py:515-524`) also does not call it.
- So `worker` and `quiet` cannot end with E-ITER-CONFIG-INVALID. Of the same list's entries, E-ITER-USAGE and E-ITER-RUN-NOT-FOUND do hold for `worker`, because `open_run` and the usage checks run for every verb.
- This is not COMPLETE-CLAIMING. It is an "every verb" claim that the code does not support for this one code.

## Notes (N)

- **N-1: the `why` field after a reset.**
  - Text: "is put back to `Status: incomplete` (`why` then says a worker flipped the status itself)".
  - Code: `iterplan.py:1089-1093` sets `why` from the first waiting file only. A reset on a later file is only in the `errors` list (`iterplan.py:1098`) when an earlier file waits for another reason, such as `changing`.
  - A reader checking `why` could miss a reset on file two or later.
- **N-2: "The newest `check cards` call exited 0".**
  - Text: "The newest `check cards` call exited 0 and every `cards/batch-*.md` reads `Status: complete`".
  - Code: `ends_2` uses `latest(run, "check cards", 2)` (`state.py:792-796, 536-541`). `_finish` gives a receipt a wave only for exit 0 or 1 (`iterplan.py:291`).
  - A later call that exits 2 or 4, or that never held the lock, writes no wave-2 receipt, so the earlier exit-0 receipt still counts as the newest.
- **N-3: "every later verb of the run except `status` refuses with exit 4".**
  - Code: verbs that are not built in this version (`build handoffs`, `check handoffs`, `publish-prep`, `prepare place`, `prs`) go through `not_built` (`iterplan.py:320-338`). It swallows the stopped-run error and exits 2 with `not-built`.
  - All registered verbs except `status` and `intake` do refuse with exit 4 through `hold` and `refuse_if_stopped` (`state.py:179-192`, `iterplan.py:394-399`).
- **N-4: the `@@` marker failure.**
  - Text: it "fails after the inputs and stubs were written and before any worker is registered".
  - Code: `fill_prompt` raises inside the batch loop (`iterplan.py:1001-1020`). The failure comes at the first batch whose prompt holds the marker, so only the inputs and stub of that batch and earlier ones exist.
  - It also comes after the wave-2 reset (`iterplan.py:944-945`). The text's "before any worker is registered" is correct.

## What held

I compared these sentences with the code and found them equal.

- **Wave-2 `prepare`, general:**
  - Needs a snapshot or `keys.tsv`, else E-ITER-SNAPSHOT-COUNT with exit 1 (`iterplan.py:656-665, 927-928`).
  - Takes open in-scope rows from `keys.tsv` (`iterplan.py:930-934`).
  - Comments are read with `--paginate`, three tries, then E-ITER-GH-READ with exit 3 (`gh.py:24, 288-315, 334-342`). They are in GitHub's order and cut at `COMMENT_CHARS` with a note (`cards.py:62-75`).
  - The body is cut at `BODY_CHARS` with no note (`cards.py:117`).
  - `check cards` does not check that a linked comment exists (`cards.py:237-246`).
  - Output files: `inputs/<key>.md`, `cards/batch-NN.md`, `prompts/<id>.md`, `manifest.tsv`.
- **Batching:**
  - Groups are sorted by repository key, then by issue number.
  - Batches hold at most `card_batch_size` (14), and a batch never mixes repositories (`cards.py:34-44`, `thresholds.json:4`).
- **Worker ids and prompts:**
  - The worker id is `card-NN`, or `card-NN-r<k>` when `workers.tsv` already has a row for the stub. `k` is the count of distinct ids that held the stub (`iterplan.py:998-999`, `workers.py:636-642`).
  - The prompt comes from `templates/prompts/prompt-card.md`, with the closed-list words from the vocabulary and the areas and tags from the team file (`iterplan.py:957-1018`).
  - There are 21 card fields (`vocabulary.json:75-97`).
- **Empty case:** with no open in-scope issue it returns exit 0 before the preflight and writes no `manifest.tsv` (`iterplan.py:935-936`). `check cards` then fails with "run prepare first" (`cards.py:375-376`).
- **Order of `prepare`:**
  - Preflight, then the overwrite check per stub, then the wave-2 reset when rows exist, then the writes, then `manifest.tsv`, then `start_wave`, then registration (`iterplan.py:938-1040`).
  - The overwrite refusal is E-ITER-OVERWRITE-REFUSED with exit 4, only for a `started` or `filled` row (`state.py:640-659`). A plain second `prepare` is therefore refused.
  - `abandoned` and `replaced` stubs are overwritten without `--rebuild`.
- **`reset_wave`:** started and filled rows become `abandoned`, pointers and the start record are dropped, and no row is deleted (`workers.py:619-633`).
- **`start_wave`:** it re-runs the preflight, compares the six install hashes only if a baseline was recorded, and stops with E-ITER-OVERWRITE-REFUSED and a stopped run on a difference. Then it records the hashes and takes a backup snapshot (`workers.py:235-275`, `state.py:663-705`).
- **Failure after a failed comment read:** the call stops after the reset and after the files written so far, with no `manifest.tsv` from this call and no worker registered. This follows from `iterplan.py:944-1025`.
- **Preflight causes, all of them:**
  - `HOME` unset or empty.
  - Guard not an executable file.
  - `jq`, `realpath`, `find` or `timeout` missing.
  - `realpath -m` failing, absent or timing out after 10 seconds.
  - A project copy that matches neither the user-level nor the shipped copy.
  - A plugin-only copy, or no copy.
  - Front matter not wrapped by `---`, tools not exactly Read, Grep, Glob and Edit, an extra or repeated key, a missing `hooks` key, or a wrong hooks block.
  - An unreadable copy.
  - All of these end with E-ITER-WORKER-STALLED and exit 4 (`workers.py:47-57, 79-213`, `iterplan.py:938-940`).
- **`check cards`, per file:**
  - The five per-file checks run in the stated order, and a failure skips the card check (`cards.py:396-421`).
  - The four machine lines and 21 fields must be present and non-empty, and a failure there ends that card's check (`cards.py:254-263`).
  - The repository, the eight closed-list fields and the key-list fields are checked as stated. The key lists use `keys.tsv` or `known.tsv` and refuse the card's own key. `overlap-candidates` does not refuse the own key.
  - The gate kind and gate text, `area`, `needs`, and the `open-questions` form are checked as stated. The `answered` link regex and the rule for gate-kind questions (`issue-owner-decides`, `not-now` or an answered link) match `cards.py:303-352`.
- **`check cards`, flip and waits:**
  - Flipping happens only after all files pass, and per file after `quiet_seconds` (90) (`iterplan.py:1075-1087`, `state.py:747-762`).
  - A wait exits 1 with `waiting`, `why` and `file`, and the deadline rule matches (`worker_deadline_minutes` is 20).
  - A file with no `started` or `filled` row has no deadline (`iterplan.py:1054-1068`).
  - A first line `Status: complete` that the checker did not flip is reset (`cards.py:425-451`).
- **Failure output and `--take-over`:**
  - A failed check prints `problems` and `first`, and every problem is in `errors`.
  - `worker --take-over` moves the lock, restores each `started` stub of any wave, marks the job `abandoned` and starts nothing (`state.py:195-201`, `workers.py:599-616`).
- **Worker loop:**
  - Waves 2, 3, 4 and 9 are the worker waves (`workers.py:23`).
  - Wave 3 is the merge worker, wave 4 the link slices, and `TARGET_WAVE` is `links` 4 and `plan` 9 (`qa.py:26`).
  - `end_check` runs the install check first (which marks the run stopped), then the folder check (restore changed files, report new ones, E-ITER-OVERWRITE-REFUSED with exit 4 but no stopped mark), then the guard-log and stub comparison, then removes the pointers (`workers.py:465-586`). The failure line fields (`wave`, `filled`, `failed`, `worker`, `why`) match `iterplan.py:856-867`.
- **Replacement rules:**
  - The id regex, the new-id rule, the new-prompt rule per stub and per start record, the `Status: incomplete` first-line rule, and the stub having to be in the wave's start snapshot all match `workers.py:317-381`.
  - Argument refusals exit 2 before anything changes, and a stub with a `replaced` row is refused with E-ITER-WORKER-STALLED and exit 4.
  - The restore from backup, and `started` or `filled` becoming `replaced`, match `workers.py:383-397`.
  - The stall at `--end-check` counts `replaced` rows only, on every wave (`workers.py:589-596`, `iterplan.py:854`).
  - A `prepare --rebuild` stops at the registration of the batch whose stub was replaced, after the files were rewritten and the earlier batches' workers were registered.
  - A restart after `--take-over` does not use up the replacement.
  - `check qa` adds the third test, which counts worker ids and stalls at two or more (`iterplan.py:2054-2060`).
- **Stops list:**
  - The causes of E-ITER-WORKER-STALLED and E-ITER-OVERWRITE-REFUSED match, including that a filled stub changed outside its markers is not a stop.
  - A stopped run refuses every registered verb except `status` with exit 4. The lock is checked first, so a session without it gets E-ITER-RUN-LOCKED, and `--take-over` also refuses on a stopped run (`state.py:179-192, 716-723`).
  - E-ITER-RUN-LOCKED has two causes: another session holds the lock, or there is no lock (also refused by `take_over`).
  - E-ITER-GH-READ comes only from `prepare`. `check cards` and the worker code make no GitHub call.
- **Left-out list, other items:**
  - E-ITER-USAGE and E-ITER-RUN-NOT-FOUND causes match (`iterplan.py:390-393, 849-876`; `state.py:109-113`; `iterplan.py:192-204, 647-653`).
  - Table and key errors exit 1 with no code, so the line shows E-ITER-USAGE (`iterplan.py:310`, `tables.py:20-24`, `keys.py:16-22`).
  - The failed exit-1 calls listed (snapshot, `@@` marker, `check cards`, `worker --end-check`) are as stated.

## Not verified

- I did not open `SKILL.md`, so the "worker rule of `SKILL.md`" and the gate label G2 are unchecked. G2 appears only in `SKILL.md:92`.
- I did not open `refs/review.md`, the templates (`prompt-card.md`, `card-file.md`), the guard script or `snapshot.py`. I read only the `check qa` code in `iterplan.py`.
- I did not read the whole of `config.py`, only its error classes and the start of `validate`. I read the top of `iterplan.py` and the status, `quiet` and registration parts. I did not read the intake, waves 3 to 13 or `apply` code.
- Whether the "deadline" wait can ever be reached in practice is not verified. An unchanged stub still holds fill markers and fails earlier, so this affects reachability, not the text's accuracy.
