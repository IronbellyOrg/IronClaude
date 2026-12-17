sha256 of the file the reader was given: e7097d6606e2fb2fc9bacccdc635e809c5748a6b853514c4f0e07d94e2f2142f
reader prompt: ./artifacts/reader-prompts/refresh-read-7.md

**Disagreements (A and O)**

I found no A (text states something wrong). I found one O.

1. O, COMPLETE-CLAIMING. Text, line 8: "a `workers.tsv` that cannot be read as its table (empty, a wrong header or a wrong number of columns) ends the call with the table refusal instead".
   - The parenthetical reads as the whole list of causes. The code has a fourth cause.
   - `tables.read` runs `check_row` on every row (`lib/tables.py:84`). `check_row` refuses a value outside a closed list (`lib/tables.py:54-58`).
   - `workers.tsv` has the closed column `state`, which accepts only `started`, `filled`, `replaced` and `abandoned` (`data/tsv-schemas.json:241-247`).
   - So a `workers.tsv` with any other `state` value gets the same refusal: `TablesError`, `E-ITER-USAGE`, exit 1.
   - `worker_started` (`lib/state.py:640-647`) calls `tables.read` on that file.
   - Grade: Medium, `consumer-unknown`. The result is the same refusal, and I can't name a decision that rests on the shortened list.

**Notes (N)**

1. Text, line 15: "`status` and `pull` read GitHub too and do not write it". `pull` always reads GitHub. `status` reads GitHub only when `cfg` is present, `keys.tsv` exists and `live.missing_plan_files` is empty (`lib/closeout.py:380-383`). Otherwise it prints "No live read". The conclusion that neither writes the baseline is correct: the only caller of `live.write` is `_live` (`iterplan.py:1765`), and `plan-facts.tsv` has no other writer.

**What held**

Line numbers are in `iterplan.py` unless a file is named.

Line 7:
- `pull --refresh` returns a not-built result (exit 2) before `ctx.config()` (`:673-676`).
- `pairs --new` does the same (`:1237-1244`).
- No verb named refresh exists in `ALL_VERBS` (`:74-108`).
- A held call writes one record line (`_record`) and one receipt. The receipt has no wave when the exit is 2 (`_finish`, `:281-306`).

Line 8, the four checks and their order:
1. `parse_args` and the `--run` test raise `UsageError`, giving `E-ITER-USAGE`, exit 2 (`:388-392`, `:404-405`).
   - `--target` is `required=True` on both review verbs (`:1856-1857`, `:2003-2004`).
   - `pull` has no `--rebuild` flag, because it has no `writes` (`:784`).
2. `open_run` gives `E-ITER-RUN-NOT-FOUND`, exit 2, when there is no folder or no `state.json` (`state.py:109-112`).
3. `hold` gives `E-ITER-RUN-LOCKED`, exit 4, when there is no lock or another session holds it. It checks the lock before the stop (`state.py:179-192`).
4. `refuse_if_stopped` raises the stop's own code, exit 4 (`state.py:716-723`).

More on line 8:
- Refused calls leave no record line or receipt. `held` is set only after `hold` succeeds, and `_finish` returns when `held` is false (`:399-400`, `:288`).
- Refused calls print no not-built line.
- `E-ITER-OVERWRITE-REFUSED` is the only code written to `state["stopped"]` (`state.py:696-700`, the only setter by grep).
- Only `pairs` has a `writes` entry among the four verbs: `plan/pairs.tsv` (`:1488`).
- `prepare qa` and `check qa` return not-built before any overwrite check (`:1876-1879`, `:2013-2016`). `prepare qa` registers no `writes` (`:1999`).
- The fifth refusal comes after `hold`, so it writes a record line and a receipt.
- `check_overwrite` refuses when the file exists, `worker_started` is true (a row with that stub and state `started` or `filled`) and `--rebuild` is not set (`state.py:650-659`).
- With `--rebuild`, `backup_before` copies the file to `backup/before-pairs-N/` and appends a "backup:" line (`state.py:622-637`).
- `TablesError` has no `code`, so `_error_result` gives `E-ITER-USAGE` with exit 1 (`:309-317`, `tables.py:20-24`). The receipt then carries wave 4, because exit 1 keeps `verb.wave` (`:291`).
- `worker_started` reads `workers.tsv` only when it exists. The `pairs.tsv` existence test comes first (`state.py:652`).
- `register_worker` requires a first line of `Status: incomplete` (`workers.py:347-353`). `pairs.tsv` starts with the header `pair_id`, `key_a`, `key_b`, `why`.

Line 9:
- `ENDS` has keys 0 to 13 only (`state.py:927-942`).
- `UNBUILT_WAVES` is `[8, 12]` (`vocabulary.json:299-302`).
- `has_unbuilt_line` needs an exact line match (`state.py:618-619`). The ordinary record line is `<time> <verb> <status> exit=...`.

Line 10:
- `_finish` gives a receipt a wave only for exit 0 or 1 (`:291`).
- `worker`, `prepare qa` and `check qa` are registered with wave `None` (`:902`, `:1999`, `:2097`).
- `rebuild_state` skips receipts with no wave (`state.py:548-550`).
- `stale_waves` takes the first wave whose recorded hash differs, then every later wave that has a record (`state.py:578-593`).
- `next_wave` returns the first wave that is stale or whose end check fails (`state.py:596-604`).

Line 11:
- `status` reports a stopped run. `stop_of` reads `state["stopped"]` (`closeout.py:132-136`), and `status` takes no lock (`:2551`).
- `not_built` swallows `KNOWN_ERRORS` and still prints its not-built line (`:328-338`).
- `worker --take-over` runs `refuse_if_stopped` and nothing else before returning the stop code. That happens whoever holds the lock, including nobody, and nothing moves (`:394-397`).

Line 12:
- `state.take_over` moves the lock (`state.py:195-201`).
- `abandon_started` handles rows in state `started`: it removes the pointer and binding, restores the stub from the wave backup when the backup file exists, and sets the state to `abandoned` (`workers.py:599-616`).
- `pointer_dir` raises `E-ITER-WORKER-STALLED`, exit 4, when `HOME` is unset or empty (`workers.py:51-57`). That happens at `workers.py:604`, after the lock move and before the abandon loop.
- No lock gives `E-ITER-RUN-LOCKED` (`state.py:197-198`). A stop code comes first.

Line 13:
- `status` has `needs_run=False`.
- `check_lock` refuses `--final` with exit 4 only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- `close` releases the lock (`closeout.py:490`).
- `hold` then gives `E-ITER-RUN-LOCKED` for a run with no lock.

Line 14, `live --require-fresh`:
- It exits 4 with `E-ITER-LIVE-STALE` when there is no live read, or when the digest of `map.json` or `rulings.tsv` differs from the newest read (`live.py:416-428`, `iterplan.py:1720-1729`).
- Otherwise it exits 0.

Line 14, `live` without the flag:
- `ctx.config()` runs before `_facts`. A missing file or invalid JSON gives `E-ITER-RUN-NOT-FOUND`, exit 2 (`:190-204`, `:647-653`).
- A config that is valid JSON but breaks the rules raises `ConfigError` with `E-ITER-CONFIG-INVALID`, exit 2. `ConfigError` is not a `ValueError`, so the `except ValueError` doesn't catch it (`config.py:90-102`, `:220-223`).
- A `facts.json` that is not valid JSON raises `JSONDecodeError` from `_facts`, which is not in `KNOWN_ERRORS`, so it ends in a trace with no code.
- A missing `keys.tsv` gives `_no_snapshot`: `E-ITER-SNAPSHOT-COUNT`, exit 1, "no complete snapshot: run pull first" (`:656-665`).
- `missing_plan_files` lists `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`, not `map.json` (`live.py:149-158`). A missing one gives exit 1 with a message and no code (`:1733-1742`).
- The baseline is `previous_projection`, else `snapshot_projection` (the wave 1 files) (`:1758-1764`).
- Drift lines give exit 1 (`:1772-1779`).

Line 15:
- `live.write` is the only writer of `plan-facts.tsv`.
- The write happens before the drift exit, so the newest values are stored even on exit 1 (`:1765`, `:1772`).
- Rows for keys no longer in the plan are kept (`live.py:384-388`).
- Failures during the read, during `previous_projection` and during `rulings.read_effective` come before `live.write`.
- `new_issues` is built from in-scope open keys not in `keys.tsv`, and it is added to the drift lines on every call (`live.py:255-263`, `:144`). `pull` rewrites `keys.tsv`. The snapshot keys are open issues (`snapshot.py:274,286`).

Line 16:
- `qa.TARGET_WAVE` is `{"links": 4, "plan": 9}` (`qa.py:26`).
- `refresh` is in `review_targets_unbuilt` (`vocabulary.json:373-376`).
- `unbuilt_message` returns "wave R not built in this version" (`qa.py:55-59`).
- Both verbs return `Result("not-built", 2, ...)`, held, with a record line and a receipt with no wave.
- "As in the second bullet" points at line 8, which is the second bullet.

Line 17:
- `end_check_table` iterates waves 0 to 13 only (`closeout.py:342-351`).
- `unbuilt_waves` and `escalations` use `UNBUILT_WAVES` only (`closeout.py:102-103`, `:250-256`).

**Not verified**

- Line 3, "declared here so that the wave table and the result block stay complete". The code has no R row in the status table, and the result block has no per-wave field. The purpose claim itself is not in code.
- Line 7, "answered by the session". The command-level handling of `--refresh` is outside the code I was given.
- Line 10, "`--resume <run-id>`". The `--resume` flag is a command-level flag. The driver has no such flag.
- Line 19 is an instruction and has no code to compare.
- Errors outside the `KNOWN_ERRORS` catch were not traced, for example a `workers.tsv` that is a directory, or a `state.json` that is unreadable.

**What I read**

- Fully: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py`, `lib/workers.py`, `lib/tables.py`, `lib/closeout.py`.
- `scripts/iterplan.py`: lines 1-740, 786-905, 1210-1340, 1700-1790, 1840-2100 and 2440-2556.
- `lib/qa.py`: grep only. I read `TARGET_WAVE`, `unbuilt_message` and the `loop_hash` region, not the whole file.
- `lib/config.py`: the `ConfigError` class and `validate` entry only.
- `data/vocabulary.json` and `data/error-codes.json`: grep context only.
- Outside your list: `lib/live.py` (fully), `data/tsv-schemas.json` (the `workers.tsv` and `pairs.tsv` entries), and grep of `lib/snapshot.py` for how `keys` is built. I read these because the text's `live` sentences needed them.
- Not read: `lib/review.py` and `lib/keys.py`. For `keys.py` I read only the `KeysError` class through a grep. Neither is named by any sentence of the text.
