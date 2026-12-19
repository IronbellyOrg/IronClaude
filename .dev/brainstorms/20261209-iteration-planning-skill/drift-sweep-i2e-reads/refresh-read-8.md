sha256 of the file the reader was given: 06d0612d6e5a8cc8fb87e1cde44d7c9aab35ac5af1a7c25b82bff0af2a4eb3b2
reader prompt: ./artifacts/reader-prompts/refresh-read-8.md

I found no disagreement of type A or O. Every checkable claim in refresh.md matched the code. The five items under Notes are wording only.

## Disagreements (A and O)

None verified.

## Notes (N, wording only)

1. Line 7, "the driver adds one line to `record.md` and one receipt (with no wave)".
   - `pairs --new --rebuild` over a `plan/pairs.tsv` that a worker started adds two lines. `state.backup_before` writes a backup line (state.py:633-636), and `_finish` then adds the ordinary line (iterplan.py:290).
   - Line 8 states the backup line, so the two bullets together are complete. Line 7 alone reads as exactly one line.

2. Line 8, "only `pairs --new` can meet a fifth refusal".
   - A `state.json` or `run.lock` that is not valid JSON ends in an uncaught trace with no code (state.py:176 and 494, reached from `hold` and `refuse_if_stopped`).
   - It is not a refusal, so the sentence is true as written.
   - `-h` prints argparse help and exits 0 (iterplan.py:246); the text does not mention it.

3. Line 11, "a verb that is not built in this version is not refused: it prints its not-built line".
   - That is true only for verbs with no registered module. `not_built` swallows run errors (iterplan.py:328-336, 382-384).
   - `pull --refresh`, `pairs --new` and `prepare qa` or `check qa --target refresh` also print not-built, but they are refused first by the lock (iterplan.py:399).
   - The text separates the two cases only by the word "verb".

4. Line 15, "`status` and `pull` read GitHub too".
   - `status` reads GitHub only when the config is readable, `keys.tsv` exists and no plan file is missing (closeout.py:380). Otherwise it reports "No live read".

5. Line 14, "`live --require-fresh` reads nothing".
   - It does read local files: `live/*.json`, `plan/map.json` and `rulings.tsv` (live.py:349-355 and 416-428). It makes no GitHub read and does not read the config.

## What held

- **Line 7, the flags.**
  - `pull --refresh` and `pairs --new` return `not-built` with exit 2 (iterplan.py:673-676 and 1237-1244).
  - A held, non-stopped run gets one record line and one receipt with wave None. `_finish` sets the wave only for exit 0 or 1 (iterplan.py:291).
  - Neither verb touches a plan file.
- **Line 8, the four checks and their order** (iterplan.py:388-400).
  - Parse and missing `--run` give `E-ITER-USAGE`, exit 2.
  - `open_run` gives `E-ITER-RUN-NOT-FOUND`, exit 2, for no folder or no `state.json` (state.py:109-116).
  - `hold` gives `E-ITER-RUN-LOCKED`, exit 4, for no lock or another session, whether or not the run is stopped, and checks this before the stop (state.py:179-192).
  - A stopped run held by this session gives the stored stop code, exit 4.
  - A refusal at any of these four writes no record line and no receipt, because `held` is False or `run` is None (iterplan.py:288).
  - The target check in `_prepare_qa` and `_check_qa` comes before `ctx.config()`, so a `refresh` call needs no config.
  - A missing `--target` is a parse error on both review verbs. `check qa` has no `--root` or `--rebuild`.
- **Line 8, the fifth refusal.**
  - `pairs` is the only one of the four registered with `writes=("plan/pairs.tsv",)` (iterplan.py:1488). The check runs after `held = True`.
  - `check_overwrite` and `worker_started` (state.py:640-659) match the text on all counts:
    - The file must exist.
    - The `workers.tsv` row must have `state` started or filled.
    - The call must have no `--rebuild`.
    - `--rebuild` copies the file to `backup/` and adds a backup line.
    - `workers.tsv` is read only when it exists.
    - An unreadable `workers.tsv` raises `TablesError`, which has no code and exit_code 1 (tables.py:20-24), so the result is `E-ITER-USAGE` with exit 1 (iterplan.py:310).
    - That result gets a record line and a receipt with wave 4.
  - The table examples match tables.py:63-86: empty file, wrong header, wrong column count, and a value outside a closed list (`state` is closed to started, filled, replaced and abandoned in tsv-schemas.json).
  - `register_worker` requires the first line to equal `Status: incomplete` (workers.py:347-353). `pairs.tsv` starts with the header `pair_id\tkey_a...`.
- **Line 9.** `ENDS` has waves 0-13 only, and `UNBUILT_WAVES` is [8, 12]. The ordinary record line is not the exact line `wave N not built in this version`.
- **Line 10.**
  - `_finish` gives a wave only for exit 0 or 1 when the verb has a wave. `worker`, `prepare qa` and `check qa` register wave None.
  - `stale_waves` marks the first changed wave and every later wave that has a recorded wave (state.py:578-593).
  - `next_wave` returns the lowest wave that is stale or unfinished (state.py:596-604).
- **Line 11.**
  - `check_install` is the only setter of `stopped`, with `E-ITER-OVERWRITE-REFUSED` (state.py:696). `state.json` is set from nowhere else.
  - `status` does not hold the lock (`needs_run=False`) and reports `outcome=stopped` (closeout.py:132-136 and 261).
  - `worker --take-over` calls `refresh_if_stopped` first (iterplan.py:394-397). On a stopped run it gives the stop code, exit 4, whoever holds the lock or with no lock, and moves nothing.
- **Line 12.**
  - `take_over` moves the lock and raises `E-ITER-RUN-LOCKED` when there is none (state.py:195-201).
  - `abandon_started` handles only rows in state `started`. It removes the pointer and its `.binding`, and restores the stub from the wave backup when that file exists (workers.py:599-616).
  - With `HOME` unset or empty, `pointer_dir` raises `E-ITER-WORKER-STALLED`, exit 4, before the loop (workers.py:51-57 and 604). The lock has already moved.
- **Line 13.**
  - `close` releases the lock (closeout.py:478-490).
  - `hold` refuses a run with no lock.
  - `check_lock` refuses `--final` only for a foreign lock on a run that is not stopped (closeout.py:463-475).
- **Line 14.**
  - `--require-fresh` returns exit 4 with `E-ITER-LIVE-STALE` when there is no read or the map or rulings digest differs from the newest read. It returns exit 0 otherwise (live.py:416-428; iterplan.py:1720-1729).
  - The baseline falls back to `snapshot_projection` when `plan-facts.tsv` is absent. A drift gives exit 1.
  - The order of checks matches:
    - `config.lock.json` missing or invalid JSON gives `E-ITER-RUN-NOT-FOUND`, exit 2 (iterplan.py:190-204). `ConfigError` is not a `ValueError`, so a rule failure gives `E-ITER-CONFIG-INVALID`, exit 2.
    - `facts.json` missing gives `E-ITER-RUN-NOT-FOUND`. Invalid JSON is uncaught: `JSONDecodeError` is not in `KNOWN_ERRORS` (iterplan.py:61-71 and 653).
    - A missing `keys.tsv` gives `E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first".
    - A missing plan file among the four listed gives exit 1 with a message and no code. `map.json` is not in `PLAN_FILES` (live.py:149-158).
- **Line 15.**
  - `live.write` is the only writer of `plan-facts.tsv`.
  - `live.write` runs before the drift return, so the baseline is updated even on exit 1.
  - Keys not in the new read keep their last row (live.py:384-391).
  - Failures during `read`, in `previous_projection`, or in `rulings.read_effective` come before any write.
  - `new_issues` compares the open in-scope issues of `out["keys"]` with `keys.tsv` on every call (live.py:250-263; live.py:144).
- **Lines 16 and 17.**
  - `qa.unbuilt_message` covers `refresh` through `review_targets_unbuilt`, with exit 2 and wave None.
  - The refusal order is the same as in line 8, so "the second bullet" is correct.
  - `held_waves` and the end-check table cover waves 0-13 only, so there is no wave R.

## Not verified (not in the files you named)

- Line 3: that the wave table and the result block "stay complete" (this depends on SKILL.md and the templates).
- Line 6: that the session answers `--refresh` with a not-built message. The driver has no `refresh` verb, but the session's answer is outside the code read.
- Line 10: the `--resume <run-id>` flag. It is not in `iterplan.py`; the only "resume" strings are doc text, `next_wave`'s docstring and the `NEXT` output.
- Line 19: the advice not to hand-copy files. It is not a code claim.
