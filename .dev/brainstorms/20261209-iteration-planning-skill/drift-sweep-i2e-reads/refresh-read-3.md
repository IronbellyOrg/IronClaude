sha256 of the file the reader was given: 246da3211ef645e3f34b1005542bc0ad3b7f4a14ed202ce6a65cdcc1a87ee2e1
reader prompt: ./artifacts/reader-prompts/refresh-read-3.md

**Result:** I found one omission (O) and two wording notes (N). I found no statement the code contradicts.

## Disagreements (A and O)

**O-1. The set of calls that leave a receipt with no wave is incomplete and reads as complete.**
- Text, line 10: "every later wave that has a receipt carrying its wave (the receipt of a done verb or a failed check; a not-built call, or a call refused after the lock is held, leaves a receipt with no wave)".
- Code: `iterplan.py:291`, `wave = verb.wave if result.exit_code in (0, 1) else None`. The wave also comes from `Verb.wave`, so it is set only if the verb was registered with a wave. The registrations at `iterplan.py:527-529`, `902`, `1999` and `2097` pass `None` for `ruling add`, `ruling list`, `quiet`, `worker`, `prepare qa` and `check qa`. `status` also registers with `None` (line 2551).
- What is wrong: two kinds of receipt carry no wave and the text names neither.
  - A done verb that has no wave of its own, such as `prepare qa` or `check qa`, leaves a no-wave receipt. The text says "the receipt of a done verb" carries its wave.
  - After the lock is held, exit codes 2 (usage, config or run-folder error), 3 (GitHub read failed) and 5 (a wait) also leave no wave, not only "refused" (exit 4). `RECEIPT_STATUS` at line 278 and `_finish` at line 291 show this.
- Effect: `state.rebuild_state` skips receipts whose wave is None (`state.py:549`), and `stale_waves` only counts waves that appear in `state["waves"]` (`state.py:593`). A reader following the text could expect these calls to put a wave into the stale set, and they never do.
- Grade: Medium, `consumer-unknown`. The refresh calls the file is about are covered correctly. The gap is in the general rule.

## Notes (N)

- **N-1.** Line 10, "a failed check". Any exit-1 result carries its wave, not only checks (`iterplan.py:291`). For example, `pull` with a count mismatch, `live` with drift (`E-ITER-LIVE-DRIFT`) and a partial `apply` also carry theirs. This matches the code's own comment at `iterplan.py:284`, so it is wording only.
- **N-2.** Line 14, "(without one of them: `E-ITER-RUN-NOT-FOUND`, exit 2)".
  - This is true for a missing `config.lock.json` or `facts.json` (`iterplan.py:193-198`, `650-652`).
  - An unreadable JSON file also gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:201-204`).
  - A `config.lock.json` that parses but fails validation raises `ConfigError`, which is not a `ValueError` (`config.py:90`). That gives `E-ITER-CONFIG-INVALID`, exit 2.
  - The text says only "without one of them", so the text states nothing wrong.
- **N-3.** Line 7 says a call that is not refused "adds one line to `record.md`". With `pairs --new --rebuild` on a started `plan/pairs.tsv`, the backup line (`state.py:633-636`) comes first, so there are two lines. Line 8 states the backup line, so the pair is consistent.

## What held (compared and found equal)

**Line 7**
- Verb and flag names: `pull --refresh` (`iterplan.py:669-676`) and `pairs --new` (`1230-1244`) are flags on registered verbs, and the driver has no `refresh` verb (`ALL_VERBS`, lines 74-108).
- Both flags need `--run` and a held, unstopped run (`_main`, lines 390-399).
- A call that is not refused prints a `not-built` line and exits 2.
- It writes one record line and one receipt with no wave (`_finish`, lines 281-306).
- `pairs` and `pull` change no plan file.

**Line 8, the four checks and their order** (`iterplan.py:388-399`)
- Argparse errors and a missing `--run` both give `E-ITER-USAGE`, exit 2. `--target` is `required=True` on both review verbs (lines 1856, 2003), and a flag the verb lacks is an argparse error.
- `open_run` gives `E-ITER-RUN-NOT-FOUND`, exit 2, for a missing folder or a missing `state.json` (`state.py:109-112`).
- `hold` gives `E-ITER-RUN-LOCKED`, exit 4, for no lock or another session's lock, and checks this before the stop (`state.py:179-192`).
- A stopped run held by this session gives `stop["code"]`, exit 4 (`state.py:716-723`).
- `check_install` is the only place that sets `stopped` (`state.py:696`), and its code is `E-ITER-OVERWRITE-REFUSED`.
- A call refused by any of these four leaves `held` False, so there is no record line and no receipt (`iterplan.py:288`).

**Line 8, the fifth refusal**
- `check_overwrite` runs after `hold` for `verb.writes` (`iterplan.py:401-402`), and only `pairs` declares `plan/pairs.tsv` (line 1488).
- Its condition is the file exists, `worker_started` is true for a `started` or `filled` row, and `--rebuild` is not set (`state.py:640-659`).
- It exits 4 and has a record line and a receipt because `held` is True.
- With `--rebuild`, `backup_before` copies the file to `backup/` and adds a backup line.
- `register_worker` requires the stub's first line to equal `Status: incomplete` (`workers.py:347-353`). `tables._text` makes the first line of `plan/pairs.tsv` its header (`tables.py:89-93`, columns `pair_id key_a key_b why`).

**Lines 9 to 13**
- Wave R has no entry in `ENDS` and no `NOT_BUILT_WAVE` entry, and the unbuilt-line check compares whole lines, so the ordinary record line is not a wave line.
- `stale_waves` and `next_wave` pick the first stale or unfinished wave (`state.py:578-604`).
- `status` does not hold the lock and still reports a stopped run (`closeout.stop_of`, lines 132-136).
- The not-built path swallows run errors, so a not-built verb is not refused (`iterplan.py:328-338`).
- `worker --take-over` on a stopped run calls `refuse_if_stopped` before the verb runs (`iterplan.py:394-396`), so it gives the stop code whoever holds the lock and moves nothing. With no lock and no stop it gives `E-ITER-RUN-LOCKED` (`state.py:197-198`).
- Take-over moves the lock, abandons only `started` workers, removes the pointer and binding files, and restores the stub from the wave backup when it holds one (`workers.py:599-616`).
- With `HOME` unset or empty, the lock has already moved when `pointer_dir` raises `E-ITER-WORKER-STALLED`, exit 4. That happens before the loop (`workers.py:51-57`, `604`).
- `status --final` is refused with `E-ITER-RUN-LOCKED` only when another session holds the lock and the run is not stopped (`closeout.py:463-475`). `close` releases the lock (`closeout.py:490`).

**Line 14**
- `--require-fresh` calls only `stale_reason` and reads no GitHub data (`iterplan.py:1720-1729`, `live.py:416-428`). It gives exit 4 `E-ITER-LIVE-STALE` when there is no read or when the `plan/map.json` or `rulings.tsv` digest differs, and exit 0 otherwise.
- Without the flag, the baseline is `live/plan-facts.tsv`, and the wave 1 snapshot is used when it is absent (`iterplan.py:1758-1764`).
- Drift exits 1.
- The check order is config, then facts, then `keys.tsv` (`E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first"), then `missing_plan_files`.
- `PLAN_FILES` is exactly `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`, with no `plan/map.json` (`live.py:149-158`). A missing file gives exit 1 with a message and no code.

**Line 15**
- Only `_live` calls `live.write`. `status` calls `live.read` only (`closeout.py:383`), `pull` calls `write_pull`, and nothing else writes `plan-facts.tsv`.
- `live.write` runs before the drift return, so a run that exits 1 still updates the baseline (`iterplan.py:1765-1779`).
- The read and the drift steps come before any write.
- Rows for keys that left the plan are kept (`live.py:384-388`).
- `new_issues` is computed from `keys.tsv` on every call, for in-scope keys not in `keys.tsv`, so it repeats until `pull` rewrites `keys.tsv` (`live.py:250-263`; `snapshot.write_pull` writes `keys.tsv`, `snapshot.py:369`).

**Lines 16 and 17**
- For `--target refresh`, `_prepare_qa` and `_check_qa` hit `unbuilt_message` before `ctx.config()` (`iterplan.py:1876-1879`, `2013-2016`). The message is the `wave R not built in this version` line, with exit 2 and a no-wave receipt.
- "The second bullet" is the four-checks bullet.
- Wave 13 reports unbuilt waves only from `UNBUILT_WAVES = [8, 12]` (`closeout.py:102-103`), so it never reports R.

## Not verified

- `--resume <run-id>` and the session-level handling of the `--refresh` command flag. Neither is in the driver code I was given.
- Whether `out["keys"]` in `snapshot.pull` holds only open issues, which the line 15 claim about issues "opened since the snapshot" relies on. `snapshot.py` was not on your list, and I read only its `keys.tsv` write at `snapshot.py:369`.
- `review.py` and `keys.py`: I checked only `review.TARGETS` and the `KeysError` class. Nothing in the text depends on the rest.
- The "wave table and result block stay complete" wording in line 3. It is a design reason, not a checkable condition.
- `live.py` was not on your list. I read it in full because the line 14 and 15 sentences cannot be checked without it. The line 14 and 15 results above rest on it.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/refresh.md`
- `scripts/iterplan.py`
- `scripts/lib/state.py`
- `scripts/lib/qa.py`
- `scripts/lib/workers.py`
- `scripts/lib/closeout.py`
- `scripts/lib/live.py`
- `scripts/lib/tables.py`
- `data/vocabulary.json`
- `data/error-codes.json`
- `scripts/lib/config.py` (lines 85-115 and a grep of the rest)
