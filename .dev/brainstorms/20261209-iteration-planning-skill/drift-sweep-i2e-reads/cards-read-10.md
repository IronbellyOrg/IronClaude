sha256 of the file the reader was given: 5a7993f1313a395005c2e24a319dc201189f1a089b0abf99a12505a8b8ea1c9f
reader prompt: ./artifacts/reader-prompts/cards-read-10.md

**A and O findings**

O1 (low, COMPLETE-CLAIMING). Step 2 and the Stops entry for `E-ITER-OVERWRITE-REFUSED` say "a driver file that changed outside the stubs" and "a run file other than a worker's own stub changed or appeared during a wave". They read as the whole rule.
- `workers.py:42-43` and `workers.py:217-228` leave some paths out of the comparison. Those are `record.md`, `state.json`, `run.lock`, `workers.tsv`, any file under `receipts/`, `guard/`, `backup/` or `tmp/`, and any file whose name starts with `.tmp-`.
- A change to one of those during a wave raises no stop (`workers.py:511-536`).
- "A worker's own stub" is narrower than "a stub": it means only stubs of this wave's rows in `started` or `filled` state (`workers.py:482-487`, `:514`).
- Nothing in the text says a reader would act differently on this. I found no A (stated wrongly) in the same sentences.

I found no A findings at all.

**Notes (N)**

N1. "With no open in-scope issue it writes nothing and ends there".
- `iterplan.py:935-936` returns `Result("ok", 0, ...)`, which has no outputs.
- `_finish` (`iterplan.py:281-306`) still appends a line to `record.md` and writes a receipt carrying wave 2.
- No run input file is written, so the sentence holds for the files that matter.

N2. The `parse_cards` parenthesis says "control characters dropped".
- `render.untrusted_title` (`render.py:58-66`) uses `drop_controls`, which drops categories Cc, Cf, Cs, Co, Zl and Zp (`render.py:36-43`).
- That also removes zero-width and bidirectional format characters, private-use characters, surrogates and line or paragraph separators.
- The cut is `t[:cap-3].rstrip() + "..."` (`render.py:66`), so the cut text ends in "...". This agrees with "can fail the checks below".

N3. The `facts.json` wording: "no `facts.json`, at the start of the call for `check cards` and `worker`". For `worker`, the read happens later than the start.
- `iterplan.py:849-850` raises on a missing `--wave`.
- The end-check path reads it at `:852`.
- The start path reads it at `:877`, after the `--id` and `--prompt` check at `:875-876`.
- For the replacement command, the real order is:
  - wave given;
  - `--id` and `--prompt` given;
  - `facts.json` read;
  - worker-wave test (`workers.py:244-249`);
  - preflight (`workers.py:250`).
- The text's "after it has checked that the wave is a worker wave and that `--id` and `--prompt` are given" lists the two checks without an order. It leaves out the `facts.json` read between them and the preflight.

N4. End check: "restored from the backup" is conditional on a backup copy existing (`workers.py:519`). Nothing is restored otherwise.

**What I compared and found equal**

Step 1, `prepare`:
- No snapshot (or no `keys.tsv`) gives `E-ITER-SNAPSHOT-COUNT`, exit 1 (`iterplan.py:927-928`, `:656-665`).
- Rows are open, in-scope and taken from `keys.tsv` (`iterplan.py:930-934`).
- Comments are read from `repos/<repo>/issues/<n>/comments?per_page=100` with pagination (`cards.py:62-75`).
- Failed reads give `E-ITER-GH-READ`, exit 3, after `TRIES=3` (`gh.py:24`, `:288-315`).
- The body is cut at `BODY_CHARS` with no note (`cards.py:117`).
- All comments together are cut at `COMMENT_CHARS` with a note, unsorted (`cards.py:69-75`).
- `check cards` does not test that a linked comment exists (`cards.py:237-246`).
- Inputs are written as each issue's comments are read (`iterplan.py:966-983`).
- Order of writing:
  - inputs, then the stub, then the prompt, batch by batch;
  - then `manifest.tsv`;
  - then `start_wave`;
  - then the registrations (`iterplan.py:961-1040`).
- Worker id is `card-NN`, or `card-NN-r<k>` with `k` the number of distinct worker ids that ever held the stub, in any state and with or without `--rebuild` (`iterplan.py:998-999`, `workers.py:636-642`).
- Batching is by repository key sorted, then issue number, cut at `card_batch_size` (14), never mixing repositories (`cards.py:34-44`).
- With no open in-scope issue it returns before the preflight and writes no `manifest.tsv`, so `check cards` fails with "run prepare first" (`cards.py:375-376`).
- Order of the early steps: preflight, then `check_overwrite` per stub, then `reset_wave` when any wave-2 row exists (`iterplan.py:938-945`).
- `check_overwrite` refuses when the stub exists and a row is `started` or `filled`, with exit 4 unless `--rebuild`, which backs up first (`state.py:650-659`).
- A second plain `prepare` is refused because registration sets `started` (`workers.py:420-429`). Stubs whose rows are all `abandoned` or `replaced` are overwritten freely.
- `reset_wave` turns `started` and `filled` rows into `abandoned`, removes pointers, drops the start record and keeps all rows (`workers.py:619-633`).
- `start_wave`:
  - runs the preflight again;
  - compares the installed scripts, data, templates, agent, guard and team file with the recorded baseline, if one exists;
  - marks the run stopped on a difference;
  - records the current hashes;
  - takes the run-file snapshot and backups, once per wave (`workers.py:235-275`, `state.py:663-705`).
- A failed read stops after the reset, after the inputs and stubs written so far, with no `manifest.tsv` of this call and no worker registered (`iterplan.py:961-1025`).
- A failed `@@` prompt returns exit 1 with a message and no code, at the first such batch, before any registration (`iterplan.py:1001-1020`, `cards.py:147-153`).
- `E-ITER-WORKER-STALLED` exit 4 for a failed preflight (`iterplan.py:939-940`). The causes match `workers.py:131-213` and `79-114`:
  - `HOME` unset or empty;
  - guard script absent or not executable;
  - `jq`, `realpath`, `find` or `timeout` missing;
  - `realpath -m` failing, not runnable, or timing out;
  - project copy differing from both the user and shipped copies, including when neither exists;
  - plugin-only copy, or no copy;
  - front matter not wrapped by `---`;
  - tools not exactly Read, Grep, Glob and Edit;
  - extra or repeated key;
  - missing `hooks` key;
  - hooks block not equal to the guard block;
  - unreadable copy.
- There are 21 `card_fields` (`vocabulary.json:75-97`).
- The driver writes the closed-list words and takes areas and capability tags from the team file (`cards.py:125-144`, `iterplan.py:1011-1016`).

Step 3, `check cards`:
- A missing or empty manifest is a problem (`cards.py:375-376`).
- The five per-file checks run in the stated order and the file gets no card check on failure (`cards.py:399-419`).
- The only first-line difference allowed is the flip (`workers.py:435-448`).
- `parse_cards` treats field lines and continuation lines (two spaces or `- `) as stated, cut at `WORKER_TEXT_CAP` (`cards.py:195-216`).
- `render.py:44-46` supplies the whitespace collapse, backticks and angle brackets to spaces, and square brackets to round ones.
- Machine lines present, all 21 fields present and non-empty, and an early return (`cards.py:254-263`).
- Repository check by node id (`cards.py:264-272`).
- The eight closed-list fields (`cards.py:273-287`).
- The three key-list fields: `none` or known keys, not the card's own (`cards.py:223-234`, `:288-289`).
- `overlap-candidates` does not refuse the card's own key (`cards.py:290-302`).
- The gate kind and its text after a colon (`cards.py:303-311`).
- `area` and `needs` (`cards.py:312-321`).
- Open questions (`cards.py:322-352`), with `question_answers` = `not-now`, `issue-owner-decides` (`vocabulary.json:193-196`).
- The flip happens only when no problems exist, per file, after `quiet_seconds` (`iterplan.py:1075-1087`, `state.py:747-762`).
- The deadline test and "no started or filled row means no deadline" (`iterplan.py:1054-1068`, `state.py:754-759`).
- The `waiting`, `why`, `file` output and the "worker flipped the status itself" text (`iterplan.py:1088-1100`).
- A self-set `Status: complete` is put back to `Status: incomplete` (`cards.py:437-443`).
- Problem output is `problems` and `first`, with all problems in `errors` (`iterplan.py:1075-1082`).
- `prepare --rebuild` and `worker --take-over` behave as described (`state.py:195-201`, `workers.py:599-616`).

Worker loop:
- Waves 2, 3, 4 and 9 (`workers.py:23`). Wave 4 for `links` and wave 9 for `plan` (`qa.py:26`). The registrations at `iterplan.py:1029`, `:1166`, `:1353` and `:1965` match.
- `end_check` order and the stop and restore behaviour (`workers.py:496-536`). Only the install stop sets `stopped` (`state.py:696-705`).
- The guard-log test and the marker and outside-text tests (`workers.py:537-576`).
- The failed-job output keys (`iterplan.py:856-867`).
- Replacement rules in `register_worker`:
  - id regex `[A-Za-z0-9][A-Za-z0-9._-]{0,63}` (`workers.py:317`);
  - id new in the run (`:365`);
  - `replaced` row gives STALLED (`:371-374`);
  - new prompt name per stub (`:375-381`);
  - stub must exist, be in the snapshot and start with `Status: incomplete` (`:334-353`);
  - only `started` and `filled` rows become `replaced`, and the stub is restored (`:383-397`);
  - refusals come before any change (`:364`).
- `failed_jobs_stall` counts only a `replaced` row, on any wave (`workers.py:589-596`).
- `check qa` adds the third worker-id test, `>= 2` ids in any state (`iterplan.py:2055-2060`).

Ends when:
- `ends_2` requires the latest `check cards` receipt for wave 2 to be `ok` and every `cards/batch-*.md` to start with `Status: complete` (`state.py:792-796`).
- Receipts carry a wave only for exit 0 or 1 (`iterplan.py:291`).

Stops:
- The `E-ITER-WORKER-STALLED` list matches (`workers.py:330`, `:481`, `:371-374`, `:594`).
- The `E-ITER-OVERWRITE-REFUSED` list matches.
- Stopped-run behaviour:
  - `hold` checks the lock first, then `refuse_if_stopped` (`state.py:179-192`);
  - `worker --take-over` runs `refuse_if_stopped` via `lock_skip` (`iterplan.py:394-397`);
  - `status` is registered `needs_run=False` and never calls `hold` (`iterplan.py:2551`).
- `E-ITER-RUN-LOCKED` for a foreign lock or no lock, also for `take_over` (`state.py:174-201`).
- The no-GitHub-call claim for `check cards` and the worker loop.
- `E-ITER-USAGE` (`iterplan.py:404-405`, `:849-850`, `:875-876`).
- `E-ITER-RUN-NOT-FOUND`:
  - `open_run` (`state.py:109-116`);
  - `ctx.config()` catches only `ValueError` (`iterplan.py:199-204`);
  - `_facts` (`iterplan.py:647-653`);
  - the facts read inside the wave-start call for `prepare` (`iterplan.py:1029`).
- `E-ITER-CONFIG-INVALID` exit 2: `ConfigError` is not a `ValueError` (`config.py:90-98`). Only `prepare` and `check cards` read `config.lock.json`.
- Exit-1 failures:
  - `TablesError` and `KeysError` carry exit 1 and no code, so the line shows `E-ITER-USAGE` (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
  - Prompt `@@` failure and `check cards` problems and waits.

**Not verified**
- The SKILL.md worker rule ("as the worker rule of `SKILL.md` says"), "Start the registered workers, all of the wave together", and the claim that the refs of waves 3, 4 and 9 point to this loop. The first two are not code, and I did not open the other refs.
- The "gate G2" label (only seen in `SKILL.md:92` and the text itself).
- The contents of `templates/prompts/prompt-card.md` and `card-file.md`, and the `agents/iterplan-worker.md` file the hooks block is compared with.
- `config.validate` internals beyond its error class and code.
- The text-wide claim that this list of stops is "not every code" a verb of this wave can end with. Codes I saw but the text does not list include `E-ITER-REPO-REFUSED` from `Gh.validate` (`gh.py:105-164`) and exit-1 `KeysError` from `check cards`. The text's list of left-out kinds has no sentence calling it exhaustive, so I raised no disagreement.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/cards.md`
- `scripts/iterplan.py`
- `scripts/lib/cards.py`
- `scripts/lib/workers.py`
- `scripts/lib/gh.py`
- `scripts/lib/state.py`
- `scripts/lib/render.py`
- `scripts/lib/config.py`
- `scripts/lib/tables.py`
- `scripts/lib/keys.py`
- `scripts/lib/qa.py`
- `scripts/lib/snapshot.py`
- `data/thresholds.json`
- `data/vocabulary.json`

I read `config.py`, `tables.py`, `keys.py`, `qa.py` and `snapshot.py` only at the lines named above.
