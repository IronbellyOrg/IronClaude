sha256 of the file the reader was given: 3316677c040a225ebb8e72792211d7f5a0661261692108ab96050aa7e35ab937
reader prompt: ./artifacts/reader-prompts/refresh-read-1.md

I found two disagreements and one note. Everything else in the text held against the code.

## Disagreements

**1. A (text states something wrong): the baseline sentence, "The baseline holds the newest values after every call that reads GitHub, also after one that exits 1 on a difference (a call that stops before the read leaves it as it was)". The sentence reads as complete.**
- Only `live` writes the baseline. `live.write` is called from one place, `iterplan.py:1765` in `_live`. It rewrites `live/plan-facts.tsv` at `lib/live.py:383-394`.
- `status` reads GitHub and never writes the baseline. `closeout.py:380-401` (`live_text`) calls `live.read` (`closeout.py:383`) and then only builds text.
- `pull` and `prepare qa` also read GitHub and do not touch `live/plan-facts.tsv`.
- A `live` call whose read fails also leaves the baseline alone. `live.read` raises `SnapshotError` (the count check), and `_live` returns exit 1 before `live.write` (`iterplan.py:1748-1756`). A GitHub read error raised inside `live.read` likewise skips the write.
- The parenthetical covers only "a call that stops before the read". It does not cover a read that starts and fails.
- The "also after one that exits 1 on a difference" part is correct. `live.write` runs at `iterplan.py:1765` before the drift result is returned at `iterplan.py:1772-1779`.

**2. O (text omits a condition): "Four checks refuse a call of `pull --refresh`, `pairs --new`, ...". The text reads as the whole rule.**
- `pairs` is registered with `writes=("plan/pairs.tsv",)` (`iterplan.py:1488`). So `_main` runs `state.check_overwrite(run, name, rel, args.rebuild)` after `hold` succeeds and before `verb.run` (`iterplan.py:401-402`).
- `check_overwrite` (`state.py:650-659`) raises `E-ITER-OVERWRITE-REFUSED` (exit 4) when two things hold and `--rebuild` is absent. First, `plan/pairs.tsv` exists. Second, `workers.tsv` has a row whose stub is `plan/pairs.tsv` in state `started` or `filled`.
- That refusal happens with `held=True`, so it writes a record line and a receipt. That contradicts "A refused call ... adds no record line and no receipt".
- With `--rebuild`, the call adds a backup line to `record.md` (`state.py:633-636`) and then prints the not-built line. The parser accepts `--rebuild` for `pairs`, so "a flag the verb does not have" does not apply to it.
- I did not verify whether `register_worker` or `start_wave` can accept `plan/pairs.tsv` as a stub. The pairs wave registers its own stubs under `plan/links/`, not this file. I only verified the code path, not that it can be reached. Consumer unknown.
- `pull --refresh` and the two `qa` verbs have no `writes`, so this does not apply to them. `prepare qa` has its own `--rebuild` and `check_overwrite` call, but only after the target check returns not-built (`iterplan.py:1916`).

## Notes (N)

- **"the files of waves 2 to 6 (`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; ...)".** The four files come from waves 2, 5, 6 and 6. `plan/themes.tsv` is written by `assign` (`iterplan.py:1562, 1574`), which is wave 6. No file from wave 3 or 4 is read. The file list matches `live.PLAN_FILES` (`lib/live.py:149-154`). Only the wave span could mislead.
- **"A run with no lock cannot be taken over (`E-ITER-RUN-LOCKED`, exit 4)".** This is true for a run that is not stopped. A stopped run with no lock gives the stop code first (`iterplan.py:394-396`, `refuse_if_stopped`). The previous bullet already says this, so only the wording of this bullet is incomplete.

## What held (compared and equal)

**Bullet 1: not-built calls (`iterplan.py` unless noted)**
- No verb `refresh` exists in `ALL_VERBS` (73-108).
- `_pull` returns `Result("not-built", 2)` when `--refresh` is set (672-676), with no outputs.
- `_pairs` does the same for `--new` (1237-1244).
- `_finish` writes one record line and one receipt for a held call (281-306). The receipt wave is `None` because the exit code is 2, so the `wave` field is null and the wave goes into `extra` as `verb_wave`.
- Both flags need `--run` and a held, non-stopped run (390-400).

**Bullet 2: the four refusal checks and their order**
- Parser errors raise `UsageError` and become `E-ITER-USAGE`, exit 2 (176-180, 404-405).
- `--run` missing gives the same code (391-392).
- `--target` is `required=True` on both review verbs (1854-1858, 2002-2007).
- `open_run` raises `E-ITER-RUN-NOT-FOUND`, exit 2, for no folder or no `state.json` (`state.py:109-116`).
- `hold` (`state.py:179-192`) gives `E-ITER-RUN-LOCKED`, exit 4, for no lock or another session. It does this before calling `refuse_if_stopped`, so a stopped run still gives LOCKED to a non-holder.
- A stopped run held by this session gives the stop's own code, exit 4 (`state.py:716-723`).
- `E-ITER-OVERWRITE-REFUSED` is the only code ever stored in `state["stopped"]` (`state.py:696` is the only setter).
- Every refusal happens before `held=True`, so `_finish` writes nothing (`iterplan.py:288`).

**Bullet 3: no wave R**
- `UNBUILT_WAVES` is `[8, 12]` (`vocabulary.json`), and `ENDS` covers waves 0 to 13 only (`state.py:927-942`).
- The refresh message "wave R not built in this version" appears only as a result message (`qa.py:55-59`).
- The record line the call adds has a prefix, so it never equals the exact wave line that `has_unbuilt_line` matches (`state.py:618-619`).

**Bullet 4: stale waves and resume**
- `stale_waves` marks the first wave whose recorded input hash differs, and every later wave that has a record (`state.py:578-593`).
- Records come from receipts with a non-null wave (`state.py:548-551`).
- Exit 0 or 1 carries the wave and every other exit code does not (`iterplan.py:291`).
- `next_wave` takes the first stale or unfinished wave in wave order (`state.py:596-604`).

**Bullet 5: stopped runs**
- `hold` and `refuse_if_stopped` behave as the text says, so only the lock holder gets the stop code.
- `worker --take-over` uses `lock_skip`, which calls only `refuse_if_stopped`, before anything moves (`iterplan.py:394-396, 902`).
- That gives the stop code whoever holds the lock, including no lock. Nothing is moved.
- `status` has `needs_run=False` and never calls `hold` (`iterplan.py:2551`), so it still reports a stopped run (`closeout.py:132-137`).
- `not_built` swallows the `hold` error and writes nothing for a stopped run, another session's run, or a run with no lock (`iterplan.py:328-336`).

**Bullet 6: take-over**
- `state.take_over` raises `E-ITER-RUN-LOCKED` (exit 4) with no lock, and otherwise replaces the lock file (`state.py:195-201`).
- `_worker` calls `take_over` and then `abandon_started` (`iterplan.py:839-841`).
- `abandon_started` calls `pointer_dir(home)` before its loop (`workers.py:604`), and that calls `home_dir()`. With `HOME` unset, `home_dir()` raises `E-ITER-WORKER-STALLED`, exit 4, after the lock moved and before any job is abandoned (`workers.py:47-57`).
- Only workers in state `started` are abandoned.
- Their pointer and `.binding` files are removed (`workers.py:298-301`).
- The stub is restored only when the wave backup holds it (`workers.py:609-613`).
- Another session's lock without `--take-over` gives `E-ITER-RUN-LOCKED`.

**Bullet 7: `status --final`**
- `check_lock` refuses with `E-ITER-RUN-LOCKED` (exit 4) only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- `close` returns early when there is no lock, and `release_lock` removes the lock otherwise (`closeout.py:478-490`).
- `status` never calls `hold`, so it does not need the lock.

**Bullet 8: `live`**
- `--require-fresh` reads nothing (`iterplan.py:1720-1729`).
- `stale_reason` returns a reason when there is no live read, or the `plan/map.json` or `rulings.tsv` digest differs from the newest read (`live.py:416-428`, `_digest` at 349-355).
- The result is exit 4 with `E-ITER-LIVE-STALE`, else exit 0.
- Without the flag, `live` compares against `previous_projection` (`live/plan-facts.tsv`), else `snapshot_projection` (the wave 1 files) (`iterplan.py:1758-1762`).
- A difference gives `failed`, exit 1.
- The order of needs is `ctx.config()` then `_facts()`, both `E-ITER-RUN-NOT-FOUND` exit 2 (`iterplan.py:190-204, 647-653, 1730`). Then `keys.tsv`, giving `E-ITER-SNAPSHOT-COUNT` exit 1 with "no complete snapshot: run pull first" (656-665, 1731-1732). Then `missing_plan_files`, giving exit 1 with only a message and no code (1733-1742).
- `PLAN_FILES` is `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`, and `plan/map.json` is not among them.

**Bullet 9: baseline contents**
- `live.write` keeps a departed key's last row: `kept` holds previous rows whose key is not in this read, merged and sorted (`live.py:386-388`). Only changed bytes are rewritten.
- New issues are open in-scope issues from `snapshot.pull` (`read_open_issues`) whose key is not in the wave 1 `keys.tsv` (`live.py:255-263`).
- `snapshot.pull` and `write_pull` rewrite `keys.tsv`, so "until `pull` is run again" is right (`snapshot.py:369`).
- The "opened since the snapshot" drift lines are added on every `live` (`live.py:144`).

**Bullet 10: refresh review**
- `unbuilt_message` returns the "wave R" line for `refresh` (`qa.py:55-59`).
- `_prepare_qa` and `_check_qa` return `not-built`, exit 2, before touching config or files (`iterplan.py:1876-1879, 2013-2016`).
- Both verbs are registered with wave `None` (1999, 2097), so the receipt has no wave.

**Bullet 11: wave 13**
- `unbuilt_waves` and `escalations` use only `UNBUILT_WAVES` `[8, 12]` (`closeout.py:102-103, 250-256`), so wave 13 never mentions R.

## Not verified

- **`--resume <run-id>`.** The driver has no such flag. It appears only in the docstring of `state.next_wave` (`state.py:597`). I could not check that the session handles it.
- **The command flag `--refresh`.** The only evidence is that no `refresh` verb exists in the driver. I could not check what the session answers.
- **`config.py`, `tables.py`, `keys.py`, `review.py`.** I did not open them, because no sentence in the text depends on them. I opened `lib/live.py` and `lib/snapshot.py` even though they are not on your list, because the `live` and baseline sentences describe their behaviour. I did not read the rest of `snapshot.py`, `intake.py`, or the body of `workers.start_wave` or `register_worker`. I did not open the skill's `templates/`.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/refresh.md`
- `scripts/iterplan.py`
- `scripts/lib/state.py`
- `scripts/lib/workers.py`
- `scripts/lib/qa.py`
- `scripts/lib/closeout.py`
- `scripts/lib/live.py`
- `scripts/lib/snapshot.py`
- `data/vocabulary.json`
- `data/error-codes.json`
