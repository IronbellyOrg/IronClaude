sha256 of the file the reader was given: a0b87e5f707708cb7d49cf304f46fc8b993a4463ad80f283f6d03111e0ebb933
reader prompt: ./artifacts/reader-prompts/refresh-read-4.md

**Disagreements (A and O)**

I found no A (text states something wrong). I found one O, and it is minor.

O1. Line 14, "It first needs the `config.lock.json` and `facts.json` of the run (without one of them: `E-ITER-RUN-NOT-FOUND`, exit 2)."
- Code: `iterplan.py:190-204` (`Ctx.config`) and `iterplan.py:647-653` (`_facts`). `Ctx.config` turns only a `ValueError` into `E-ITER-RUN-NOT-FOUND`. A `config.lock.json` that is present but fails `config.validate` raises `ConfigError` (`config.py:90-98`, code `E-ITER-CONFIG-INVALID`, exit 2). `ConfigError` derives from `Exception`, not `ValueError`, so it passes through to `_error_result` (`iterplan.py:309-317`).
- What is wrong: the text names only "without one of them". A present but invalid saved config gives `E-ITER-CONFIG-INVALID`, not the code the text gives. `error-codes.json` lists this case under that code.
- This is not COMPLETE-CLAIMING. The sentence is worded as "without", which is true as written. I rate it a minor omission. It matters only to a reader who reads the clause as the full list of ways `live` can fail on the run's files.

**Notes (N)**

N1. Line 8, "A fifth refusal belongs to `pairs --new` alone".
- Code: `iterplan.py:1488` registers `pairs` with `writes=("plan/pairs.tsv",)`, and `iterplan.py:401-402` runs `state.check_overwrite` for every `pairs` call.
- A plain `pairs` call gets the same refusal. "Alone" is true only among the four verbs the sentence lists (`pull --refresh`, `pairs --new`, `prepare qa --target refresh`, `check qa --target refresh`). Those other three have `writes=()`. No condition a reader would act on changes, because the next sentence says no driver call can bring the state about.

**What held (compared and equal)**

Line 7:
- The driver has no verb for a first word that starts with a dash. It gives `E-ITER-USAGE`, exit 2 (`iterplan.py:233-234`, `365-374`).
- `pull --refresh` returns not-built, exit 2 (`iterplan.py:673-676`).
- `pairs --new` returns not-built, exit 2, before `ctx.config()` (`iterplan.py:1237-1244`).
- `prepare qa --target refresh` and `check qa --target refresh` return not-built, exit 2, before `ctx.config()` (`iterplan.py:1876-1879`, `2013-2016`).
- These calls need `--run` and a held, unstopped run, because the lock is taken in `_main` before the handler runs (`iterplan.py:388-403`).
- A not-refused call adds one record line and one receipt (`iterplan.py:281-306`). The receipt has no wave because the exit is 2 (`iterplan.py:291`).

Line 8, the four checks and their order:
- Parse comes first. A parser error becomes `UsageError`, giving `E-ITER-USAGE`, exit 2 (`iterplan.py:176-180`, `388`, `404-405`).
- A missing `--run` also gives `E-ITER-USAGE` (`iterplan.py:391-392`).
- `--target` is `required=True` for both review verbs (`iterplan.py:1855`, `2003`).
- `pull` has no `--rebuild`, because `writes` is empty and `build_parser` adds `--rebuild` only when `writes` is set (`iterplan.py:253`).
- A `--run` with no folder or no `state.json` gives `E-ITER-RUN-NOT-FOUND`, exit 2 (`state.py:109-112`).
- `hold` gives `E-ITER-RUN-LOCKED`, exit 4, for no lock or another session's lock. It does so before it checks for a stop (`state.py:179-192`).
- `refuse_if_stopped` gives the stored stop code with exit 4 (`state.py:716-723`).
- `E-ITER-OVERWRITE-REFUSED` is the only stop code set. The only assignment to `state["stopped"]` is `state.py:696-699`.
- Because `held` is set only after `hold` returns, the four refusals write no record line and no receipt (`iterplan.py:399-400`, `288`).
- The fifth refusal:
  - `check_overwrite` runs after the lock is held, so it adds a record line and a receipt (`iterplan.py:401-402`).
  - It fires when `plan/pairs.tsv` exists, a `workers.tsv` row names it as `stub`, and that row's state is `started` or `filled` (`state.py:640-659`).
  - With `--rebuild` it copies the file to `backup/before-pairs-N/` and appends a backup line to `record.md` (`state.py:622-637`).
- `register_worker` requires the stub's first line to equal `Status: incomplete` (`workers.py:347-353`). `tables.write` gives `plan/pairs.tsv` the header `pair_id\tkey_a\tkey_b\twhy`, including when it has no rows (`tables.py:89-93`, `tsv-schemas.json:348-357`). So no driver call can make a worker hold that file.

Line 9:
- There are 14 waves (0-13) and `ENDS` has no wave R (`state.py:32`, `927-942`).
- The record's wave lines are the exact strings `wave 8 not built in this version` and `wave 12 not built in this version` (`vocabulary.json:299-303`, `state.py:618-619`).
- A refresh call's ordinary record line is `<iso> <verb> not-built exit=2 message=...`. It is not an exact-line match for a wave line.

Line 10:
- A receipt carries its wave only when `verb.wave` is set and the exit is 0 or 1 (`iterplan.py:291`).
- `worker`, `prepare qa` and `check qa` are registered with wave `None` (`iterplan.py:902`, `1999`, `2097`).
- `stale_waves` marks the first wave whose input hash changed and every later wave that has a recorded receipt wave (`state.py:578-593`).
- `next_wave` returns the lowest stale or unfinished wave (`state.py:596-604`).

Line 11:
- `refuse_if_stopped` gives the stop code only after the holder check passes, so only the holder session sees it (`state.py:179-192`).
- The `worker --take-over` path calls `refuse_if_stopped` and does not check the lock first (`iterplan.py:394-396`). So it refuses a stopped run whoever holds the lock, or with no lock, and moves nothing.
- Unregistered verbs go through `not_built`, which swallows lock and stop errors and prints the not-built line (`iterplan.py:320-338`, `383-384`).
- `status` takes no lock (`needs_run=False`, `iterplan.py:2551`) and reports a stopped run's stop (`closeout.py:132-136`).

Line 12:
- Take-over moves the lock first (`state.py:195-201`).
- `abandon_started` calls `pointer_dir`, which calls `home_dir()`, before its loop. With `HOME` unset or empty it raises `E-ITER-WORKER-STALLED`, exit 4, before any job is abandoned (`workers.py:47-57`, `599-616`).
- Take-over abandons every `started` row, removes its pointer and binding files, and restores the stub from the wave backup when that backup file exists (`workers.py:599-616`).
- With no lock, take-over gives `E-ITER-RUN-LOCKED`, exit 4. A stopped run gives its stop code first (`state.py:197-198`).

Line 13:
- `close` releases the lock (`closeout.py:478-490`).
- `check_lock` refuses with `E-ITER-RUN-LOCKED`, exit 4, only while another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- `status` is registered with `needs_run=False`.

Line 14:
- `--require-fresh` reads nothing from GitHub. It returns exit 4 with `E-ITER-LIVE-STALE` when there is no live read or the `map.json` or `rulings.tsv` digest changed, and exit 0 otherwise (`iterplan.py:1720-1729`, `live.py:416-428`).
- Without the flag, `live` compares with `previous_projection`, falling back to `snapshot_projection`, which reads the wave 1 files (`iterplan.py:1758-1764`, `live.py:100-122`, `397-399`).
- `live` calls `ctx.config()` and then `_facts` first. A missing file for either gives `E-ITER-RUN-NOT-FOUND`, exit 2 (`iterplan.py:1730`).
- A missing `keys.tsv` gives `_no_snapshot`: `E-ITER-SNAPSHOT-COUNT`, exit 1, "no complete snapshot: run pull first" (`iterplan.py:656-665`, `1731-1732`).
- `missing_plan_files` checks exactly `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`live.py:149-158`). A miss returns exit 1 with a message and no code (`iterplan.py:1733-1742`).
- `plan/map.json` is not among those files.
- `manifest.tsv` is written in wave 2. `plan/themes.tsv` is written by `assign`, wave 6 (`iterplan.py:1562`).

Line 15:
- `plan-facts.tsv` is written only in `live.write` (`live.py:383-393`). The only other hits for `plan-facts` are reads.
- `status` and `pull` read GitHub through `live.read` and `snapshot.pull`, but only `live.write` writes the baseline (`closeout.py:378-401`, `iterplan.py:672-710`).
- `live.write` runs before the drift result is returned, so exit 1 still leaves the new baseline. A read that raises before `live.write` leaves it untouched (`iterplan.py:1748-1780`).
- Rows for keys not in this read are kept (`live.py:384-391`).
- `new_issues` compares open in-scope issue keys against `keys.tsv`. They are reported on every `live` until `pull` rewrites `keys.tsv` (`live.py:250-263`, `drift` at `live.py:144`).

Line 16:
- `qa.TARGET_WAVE` is `{links, plan}` and `unbuilt_message` returns a message for `handoffs` and `refresh` (`qa.py:26`, `55-59`, `vocabulary.json:373-376`).
- Both verbs return not-built, exit 2, before config.
- They have wave `None`, so the receipt has no wave.

Line 17:
- Closeout reports unbuilt waves only from `state.UNBUILT_WAVES` (8, 12), and the end-check table runs over `state.WAVES` (0-13). Neither mentions R (`closeout.py:102-103`, `250-256`, `342-351`).

**Not verified**

- Line 7: "answered by the session". The session's handling of the `--refresh` command flag is not in the code I was given. The driver's side, no verb for a leading-dash first word, I did verify.
- Line 10: `--resume <run-id>`. The driver has no such flag (grep found none). Only the comment in `state.py:597` mentions it, so it must be a command-level flag. I could not check the claim that a not-closed run "is resumed" through it.
- Line 3: "so that the wave table and the result block stay complete". This describes other documents and the result template, and I did not compare it.
- Line 15, "open issue" in the new-issues sentence. I did not read `snapshot.pull` to confirm `out["keys"]` holds only open issues, so I can't confirm that "open" is exact.
- Line 15, "until `pull` is run again". I did not read `snapshot.write_pull` to confirm it rewrites `keys.tsv`.

**What I did not read**

- Whole-file reads: `state.py`, `workers.py`, `tables.py`, `closeout.py`, `vocabulary.json`, `error-codes.json`. I read `live.py` in full as well, though it was not on your list, because lines 14 and 15 depend on it.
- `iterplan.py`: lines 1-1000 (I skipped 440-530 and 1000-1220), 1220-1390, 1700-1800, 1850-2110 and 2455-2556. I also grepped the `register` calls.
- `qa.py`: lines 1-130 only.
- `config.py`: the `ConfigError` class and the head of `validate` only.
- `review.py`: a grep of definitions only.
- `keys.py`: not opened. Nothing in the text pointed to it.
- I opened no `.dev/`, `tests/`, or design or planning document.
