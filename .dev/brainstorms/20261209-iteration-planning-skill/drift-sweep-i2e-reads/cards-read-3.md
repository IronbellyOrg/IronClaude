sha256 of the file the reader was given: eb68beedf0e28c1578cbf466ba8df86af0a2a7d945e4640a558eef57d5affcb3
reader prompt: ./artifacts/reader-prompts/cards-read-3.md

I found no place where the text states something the code contradicts (no A). I found two omissions (O) and four wording-level notes (N). Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. I read the text at `refs/cards.md` against the code, without running anything.

## Disagreements (A and O)

**O1. "a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given" (text line 5). The text reads as the whole rule.**
- Code: `scripts/lib/state.py:650-659`, called from `scripts/iterplan.py:942-943`. The refusal needs two things: a `started` or `filled` row for that stub (`state.py:640-647`) and the stub file existing on disk (`state.py:652`, `run.p(relpath).exists() and worker_started(...)`).
- A `started` row whose stub file is gone does not refuse. `prepare` goes on without `--rebuild`, and `backup_before` has nothing to copy. The text omits the file-exists condition.
- Weight: low, since a registered stub is normally on disk.

**O2. "On the cards path (wave 2) the one replacement is counted by a `replaced` row ... This is the cards path; on the review path ... `check qa` counts worker ids instead" (text line 17). The scoping reads as if the `replaced` row rule were cards-only.**
- Code: `workers.failed_jobs_stall` (`scripts/lib/workers.py:589-596`) is called for any wave at `iterplan.py:853-854`. The `replaced` stall in `register_worker` (`workers.py:371-374`) also applies to any wave.
- So waves 3, 4 and 9 (including the reviewer waves) also stall at `worker --end-check` and at registration on a `replaced` row. `check qa` (`iterplan.py:2055-2060`, two or more worker ids) is an additional rule on the review path, not a replacement for the row rule.
- "instead" omits that the row rule still holds there.

## Notes (N)

**N1.** "With no open in-scope issue it writes nothing and ends there" (line 5). It writes no wave files (`iterplan.py:935-936`). The driver still appends a record line and a hashed receipt for the call (`iterplan.py:281-306`).

**N2.** "exits 1 and prints `waiting`, `why` and `file`" and "(`why` then says a worker flipped the status itself)" (line 7). `why` and `file` come from the first waiting file only (`iterplan.py:1089-1097`). The status reset is written for every file that needs it, but `why` says "a worker flipped the status itself" only when the first waiting file is a reset one.

**N3.** "The newest `check cards` call exited 0" (line 21). `ends_2` (`scripts/lib/state.py:792-796`) uses the latest `check cards` receipt that carries wave 2 (`state.py:536-541`, `766-768`). Only exits 0 and 1 carry the wave (`iterplan.py:291`). A later call that exits 2, such as a config error (`iterplan.py:190-204`), writes a receipt with no wave and does not count as the newest.

**N4.** "every later verb of the run except `status` refuses with exit 4 under this same code, `worker --take-over` too" (line 25). `hold` (`state.py:179-192`) checks the lock before it checks the stop. If another session holds the lock, or there is no lock, the refusal is `E-ITER-RUN-LOCKED` (exit 4), not the stop's code. `status` is exempt because it is `needs_run=False` (`iterplan.py:2551`, no `hold` at `iterplan.py:390-399`). The `--take-over` path calls `refuse_if_stopped` directly (`iterplan.py:394-396`) and does give the stop's code.

**N5.** Line 17 lists what a replacement stub must satisfy: "must still start with `Status: incomplete` (it must also be one the wave started with)". Code also requires at least one `--stub` and that the stub exists (`workers.py:323-346`). Both are exit 2 and neither changes what a reader does.

**N6.** Line 7 uses "the closed-list fields" for 8 fields (the code's `simple` map, `cards.py:273-282`). Line 5 uses the same words for the words the driver writes into the prompt, which cover 11 lists (`cards.py:125-138`: those 8 plus gate kinds, overlap types and question kinds). Both sets are right for their own sentence.

## What held (compared and equal)

**Line 5, `prepare`**
- `E-ITER-SNAPSHOT-COUNT` with exit 1 when there is no snapshot (`iterplan.py:656-665`, `927-928`).
- Selection of rows that are open and in scope (`iterplan.py:929-934`).
- `E-ITER-GH-READ` with exit 3 after three tries (`gh.py:24`, `288-315`), and pagination of every page (`cards.py:62-67`, `gh.py:334-342`).
- Body cut at `BODY_CHARS` with no note, comments joined in GitHub order and cut at `COMMENT_CHARS` with a note (`cards.py:25-26`, `62-75`, `117`).
- `check cards` does not test that a linked comment exists (`cards.py:237-246`).
- Writing of inputs, stubs, prompts and `manifest.tsv` (`iterplan.py:961-1025`).
- Worker id `card-NN` or `card-NN-r<k>`, with `k` the count of ids that ever held the stub (`iterplan.py:998-999`, `workers.py:636-642`).
- Grouping by repository key order, issue number order inside a group, and batches of at most `card_batch_size` (14 in `thresholds.json`), with no mixing of repositories (`cards.py:34-44`).
- Early exit with no issues, before the preflight and without a `manifest.tsv` (`iterplan.py:935-937`), and `check cards` failing with "run prepare first" (`cards.py:375-376`).
- Order: preflight, overwrite check, reset (`iterplan.py:938-945`).
- `prepare` registers every worker as `started` (`workers.py:420-429`). A stub whose rows are all `abandoned` or `replaced` is overwritten without `--rebuild` (`state.py:640-647`).
- `reset_wave` behaviour: rows `started` or `filled` become `abandoned`, pointers and start record dropped, no row deleted (`workers.py:619-633`).
- Order of writing and registration, with the registration loop after all files are written (`iterplan.py:1029-1040`).
- A failed read leaves `manifest.tsv` unwritten and registers no worker.
- Every preflight cause listed (`workers.py:131-213`, `79-114`):
  - `HOME` unset or empty;
  - guard script absent or not executable;
  - `jq`, `realpath`, `find` or `timeout` missing;
  - `realpath -m` failing, not runnable or timing out;
  - a project copy that differs from both user and shipped copies;
  - plugin-only or no copy;
  - front matter delimiters, tools set, extra or repeated key, missing `hooks`, hooks block mismatch;
  - unreadable copy.
- The `E-ITER-WORKER-STALLED` code with exit 4 (`workers.py:47-48`).
- The prompt template path, the 21 `card_fields` (count verified in `vocabulary.json`), and the areas and capability tags taken from the config.

**Line 7, `check cards`**
- A missing or empty manifest is a problem.
- The five per-file checks and their order (`cards.py:399-419`), with a failed file getting no card check.
- The machine lines must be present, and card fields present and not empty, with an early return (`cards.py:254-263`).
- The repository check (`cards.py:264-272`).
- The 8 closed-list fields.
- The `hard-depends-on`, `blocks` and `soft-related` rules, including the own-key refusal (`cards.py:223-234`).
- The `overlap-candidates` rules, with no own-key refusal (`cards.py:290-302`).
- The `gate` rules (`cards.py:303-311`), and the `area` and `needs` rules.
- The `open-questions` shape, the optional dash, the three non-empty parts, the kind vocabulary and the `answered` link regex (`cards.py:237-246`, `322-352`).
- `question_answers` equals `not-now` and `issue-owner-decides` (`vocabulary.json:193-196`).
- Flip only when every file passes and the file is quiet for 90 seconds (`iterplan.py:1074-1087`, `state.py:747-762`).
- The deadline condition and the rule that a stub with no `started` or `filled` row has no deadline (`iterplan.py:1054-1068`, `state.py:754-759`).
- The marker case failing as still a stub.
- The reset of a worker-set `Status: complete`, only after all files passed (`cards.py:437-443`).

**Line 9**
- Keys `problems` and `first`, and the `errors` list in the receipt (`iterplan.py:292-306`).
- `prepare --rebuild` backing up each started stub (`state.py:650-659`).
- `worker --take-over`: lock moved, jobs `started` of any wave set to `abandoned`, stub restored, nothing started (`iterplan.py:839-848`, `workers.py:599-616`).

**Line 13, wave numbers**
- Waves 2, 3, 4, 9 (`workers.py:23`, `iterplan.py:1029`, `1166`, `1353`).
- Targets `links` 4 and `plan` 9 (`qa.py:26`).

**Line 16, `--end-check`**
- Order: installed-hash check, then restore of changed files and reporting of new ones, then stop with exit 4 (`workers.py:496-536`).
- Only the installed-file stop sets `stopped` (`state.py:687-705`).
- Marker check, outside-text check and guard-log check (`workers.py:538-576`).
- Keys `wave`, `filled`, `failed`, `worker`, `why` (`iterplan.py:853-868`).
- Pointer removal.

**Line 17, replacement rules**
- Id regex and uniqueness, exit 2 (`workers.py:317-321`, `365-370`).
- New prompt name per stub since the wave's start record (`workers.py:375-381`, with `prepare` making a new record).
- First line must be `Status: incomplete`, and the stub must be one the wave started with.
- The replacement restores the stub from backup and marks earlier `started` or `filled` rows `replaced` (`workers.py:383-397`).
- The `replaced` row triggers `E-ITER-WORKER-STALLED` with exit 4 at registration and at `--end-check` (`workers.py:371-374`, `589-596`).
- A `prepare --rebuild` stalls at the registration of that batch, after the earlier batches are registered (`iterplan.py:1030-1040`).
- `check cards` does not use worker rows for the replacement count.
- After a take-over, rows are `abandoned`, not `replaced`, so a failed restart still gets its replacement.
- `check qa` counts worker ids, and two ids stall it whatever their states (`iterplan.py:2055-2060`).

**Lines 25 and 27, stops and left-out codes**
- Every `E-ITER-WORKER-STALLED` cause listed.
- Every `E-ITER-OVERWRITE-REFUSED` cause listed, including the six installed items hashed (`state.py:663-678`).
- `E-ITER-RUN-LOCKED` for another session and for no lock, including `--take-over` with no lock (`state.py:179-201`).
- `E-ITER-GH-READ` only from `prepare`.
- `E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` with exit 2. `ConfigError` is not a `ValueError`, so an invalid lock file gives `E-ITER-CONFIG-INVALID` and unreadable JSON gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:199-204`, `config.py:90-98`).
- The `@@` marker failure: exit 1, no code, after the inputs and stubs, before any registration (`iterplan.py:1001-1020`, `cards.py:147-153`).
- A table or key rule failing with exit 1 and the `E-ITER-USAGE` label (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).

## Not verified

- Reachability of the `deadline` wait for an unchanged stub. Before `flip_when_quiet` is reached, `check_batches` fails any file that still holds a fill marker, with `problems` and `first` (`cards.py:403-405`). An unchanged stub would therefore end as "still a stub", not as `waiting` with `why=deadline`. I did not confirm by running whether any passing file can have an mtime at or before its worker's `started_at`.
- Anything in `SKILL.md` ("the worker rule"), `refs/review.md`, the name "gate G2", and the other refs that point to this one.
- The guard hook script's behaviour and the claim that a plugin copy ignores the hook.
- The template files `templates/prompts/prompt-card.md` and `templates/card-file.md`, and the contents of the vocabulary lists other than `card_fields`, `card_gate_kinds`, `question_kinds`, `question_answers` and `card_overlap_types`.
- `lib/snapshot.py` beyond `load_current`: the contents of `keys.tsv` and `known.tsv`, and the "open" state value.
- `render.untrusted_title` and the 500-character cap per card line (`cards.py:27`, `209`, `215`). It is not claimed by the text, but it can affect what `check cards` sees.

Skipped on purpose: `.dev/`, `tests/` and the design documents.
