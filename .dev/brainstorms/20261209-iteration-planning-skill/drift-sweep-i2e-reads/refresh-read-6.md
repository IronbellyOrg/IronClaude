sha256 of the file the reader was given: 64f3e100a606b732c49fbdea643836c6c3c803999ba7703c9efccd412cd2797c
reader prompt: ./artifacts/reader-prompts/refresh-read-6.md

**Disagreements (A and O)**

No sentence states something the code contradicts. I found one omission.

**O-1 (COMPLETE-CLAIMING, low consequence).** Line 8: "Among these four calls, only `pairs --new` can meet a fifth refusal … `E-ITER-OVERWRITE-REFUSED`, exit 4, when `plan/pairs.tsv` exists, a worker that is started or filled holds it as its stub, and the call has no `--rebuild`".

- The text gives this refusal one form only. Reading workers.tsv can fail, and that is a second form.
- When `plan/pairs.tsv` exists, `state.check_overwrite` calls `worker_started` (state.py:650-652 and 640-647). That calls `tables.read` on `workers.tsv`.
- `tables.read` raises `TablesError` with exit_code 1 when the file is empty, its header differs, or a row has the wrong column count (tables.py:63-86).
- The driver runs `check_overwrite` after `state.hold` and inside the try (iterplan.py:399-402). `TablesError` is in `KNOWN_ERRORS` (iterplan.py:59-71).
- `_error_result` gives that exception the code `E-ITER-USAGE` and exit 1 (iterplan.py:309-317). `error-codes.json` line 20 says the same ("a key or table refusal prints this code too, with exit 1").
- The lock is held, so the call adds a record line and a receipt. Because the exit is 1 and `pairs` has wave 4, the receipt carries wave 4 (iterplan.py:291). The text says a receipt of a call "refused after the lock is held" has no wave. That is true for exit 4, but not for this path.
- The text's "only … a fifth refusal" and its single `E-ITER-OVERWRITE-REFUSED` description read as the whole rule.
- The trigger is a damaged `workers.tsv` alongside an existing `plan/pairs.tsv`.

**Notes (N)**

- Line 7, "It changes no plan file": `state.open_run` runs `tighten()` on the whole run folder, so a call that gets that far can chmod files (state.py:109-116). That changes modes, not content. It also applies to calls refused for a lock or a stop.
- Line 15, "`status` and `pull` read GitHub too":
  - `status` reads GitHub only when the config exists, `keys.tsv` exists and `live.missing_plan_files` is empty (closeout.py:378-381).
  - Otherwise it writes "No live read".
  - `status --stop` without `--run` reads nothing.
  - The claim that neither writes the baseline holds. Only `live.write` writes `plan-facts.tsv`.
- Line 14, "a `config.lock.json` that is not valid JSON": the same `RUN-NOT-FOUND` exit 2 also covers a file that is not valid UTF-8. `UnicodeDecodeError` is a `ValueError` (iterplan.py:199-204).

**What held (compared and equal)**

Line 7:
- `pull --refresh` and `pairs --new` need `--run` and a held, non-stopped run. They return not-built, exit 2, before `ctx.config()` (iterplan.py:672-676, 1235-1243).
- Such a call changes no plan file.
- It adds one record line and one receipt with wave None, because exit 2 is outside (0, 1) (iterplan.py:281-306).

Line 8, the four checks and their order:
- The parser runs first (iterplan.py:388) and gives `E-ITER-USAGE`, exit 2.
- Then the `--run` required check gives `E-ITER-USAGE`, exit 2 (iterplan.py:391-392).
- Then `open_run` gives `E-ITER-RUN-NOT-FOUND`, exit 2, for no folder or no `state.json` (state.py:109-112).
- Then `hold` runs its checks in this order (state.py:179-192):
  - No lock, or a lock held by another session, gives `E-ITER-RUN-LOCKED`, exit 4. This comes before the stopped check, so it applies whether or not the run is stopped.
  - Only a session that holds the lock gets `refuse_if_stopped`, which raises `stop["code"]` with exit 4.
- `--target` is `required=True` on both `prepare qa` and `check qa` (iterplan.py:1856, 2003), and `check qa` has no `--rebuild`.
- `E-ITER-OVERWRITE-REFUSED` is the only stop code written. The only assignment of `state["stopped"]` is `check_install` (state.py:696); every other hit is a read.
- A refused call prints no not-built line. `held` stays False, so `_finish` returns without a record line or receipt (iterplan.py:288).
- `pairs` registers `writes=("plan/pairs.tsv",)`, and the fifth refusal comes after the lock is held, so a record line and a receipt follow.
- `worker_started` matches state "started" or "filled" on the stub path.
- `--rebuild` calls `backup_before`, which copies the file to `backup/` and appends a "backup:" record line (state.py:622-637, 650-659).
- `register_worker` requires the stub's first line to be `Status: incomplete` (workers.py:347-353). The `pairs.tsv` header row is `pair_id`, `key_a`, `key_b`, `why`, so the first line is never that status line.
- `pull --refresh`, `prepare qa` and `check qa` have no `writes`, so they meet no overwrite check.

Line 9:
- `ENDS` and `WAVES` run 0 to 13 only (state.py:32, 927-942).
- `has_unbuilt_line` compares whole lines, so the timestamp-prefixed record line is not a wave line (state.py:618-619, iterplan.py:269-275).

Line 10:
- `stale_waves` takes the first wave whose recorded input hash differs, then every later wave present in `state["waves"]`, which holds only receipts with a wave (state.py:544-563, 578-593).
- A receipt carries its wave only for exit 0 or 1 and a verb that has a wave (iterplan.py:291).
- The verbs `worker`, `prepare qa` and `check qa` have wave None (iterplan.py:902, 1999, 2097).
- `next_wave` returns the first wave in order that is either stale or whose end check fails (state.py:596-604).

Line 11:
- `hold` gives the stop code only to the lock-holding session.
- Any other session, and a run with no lock, gets `RUN-LOCKED` whether or not the run is stopped.
- A not-built verb swallows `KNOWN_ERRORS` and prints its not-built line (iterplan.py:320-338).
- `worker --take-over` goes through `lock_skip` to `refuse_if_stopped` before the verb runs, with no lock check. A stopped run gives the stop code, exit 4, and nothing moves (iterplan.py:394-397).
- `status` takes no lock, and `closeout.values_for` reports the stop.

Line 12:
- `take_over` moves the lock first and raises `RUN-LOCKED` (exit 4) when there is no lock (state.py:195-201).
- `abandon_started` handles only rows in state "started". It removes the pointer and the `.binding` file and restores the stub from the wave backup when that copy exists (workers.py:599-616).
- `pointer_dir` is computed before the loop. With `HOME` unset or empty, `home_dir` raises `E-ITER-WORKER-STALLED`, exit 4, after the lock moved and before any job is abandoned (workers.py:51-57, 604).

Line 13:
- `close` releases the lock (closeout.py:478-490).
- `check_lock` refuses with `RUN-LOCKED` only when another session holds the lock and the run is not stopped (closeout.py:463-475).
- `status` without `--final` calls no `hold` (iterplan.py:2525-2527).

Line 14:
- `--require-fresh` calls only `stale_reason`.
  - It returns exit 4 with `E-ITER-LIVE-STALE` when there is no `live/*.json` read, or when the digest of `plan/map.json` or `rulings.tsv` changed.
  - Otherwise it returns exit 0 (iterplan.py:1720-1729, live.py:416-428).
- The order is `ctx.config()`, then `_facts`.
  - A missing file, or a `config.lock.json` that is not valid JSON, gives `RUN-NOT-FOUND`, exit 2.
  - `ConfigError` is not a `ValueError`, has code `E-ITER-CONFIG-INVALID` and exit_code 2, and propagates (config.py:90-102, 220-223, 101-102).
  - `facts.json` with bad JSON raises `JSONDecodeError`, which is not in `KNOWN_ERRORS`, so it ends in a trace with no code.
- A missing `keys.tsv` gives `_no_snapshot()`: `E-ITER-SNAPSHOT-COUNT`, exit 1, "no complete snapshot: run pull first".
- `missing_plan_files` checks exactly `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`. It returns exit 1 with a message and no code, and `plan/map.json` is not required.
- When the baseline is None, the comparison falls back to `snapshot_projection`, built from the wave 1 files.

Line 15:
- `live.write` runs before the drift result is returned, so a drift exit of 1 still leaves the new baseline.
- `previous_projection` and `rulings.read_effective` run before `write`, which gives the "stops earlier" cases.
- Keys that left the plan keep their previous row (live.py:386-388).
- `new_issues` compares `keys.tsv` against `out["keys"]`. Every row in `out["keys"]` is an open issue, and the filter is `in_scope`. So the drift line repeats until `pull` rewrites `keys.tsv` (live.py:250-263, snapshot.py:267-280).

Line 16:
- `qa.TARGET_WAVE` is `{links, plan}` and `review_targets_unbuilt` is `[handoffs, refresh]`.
- `unbuilt_message("refresh")` is non-empty, so both verbs return not-built, exit 2, before `ctx.config()`.
- The record line and receipt follow, with wave None.
- "Second bullet" refers to line 8.

Line 17:
- `UNBUILT_WAVES` is `[8, 12]`, and `closeout.unbuilt_waves` iterates only those.

**What I did not verify**

- Line 7: "answered by the session". In the driver, a leading `--refresh` gives `E-ITER-USAGE` with no verb (iterplan.py:231-237, 364-374). The session behaviour is outside the code I was given.
- Line 10: `--resume <run-id>`. iterplan.py has no `--resume` flag; it appears only in docstrings and messages. Any command-level handling is outside the listed code.
- Line 14: whether `live.read` needs files beyond the four listed.
  - `selection.load_inputs` hard-requires only `manifest.tsv` and `keys.tsv` through `tables.read`.
  - `workmap.load_inputs` hard-requires `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`.
  - Everything else uses `_read`, which returns an empty list when the file is absent.
  - I did not follow `rulings.read_effective` or the card parser, so a corrupt optional file might fail differently.
- I opened only part of `qa.py` (lines 1-200), `config.py` (about lines 85-125 and 215-275) and `snapshot.py` (lines 222-372), plus `vocabulary.json` lines 285-395 and a `error-codes.json` grep. I did not read `review.py` or `keys.py`. The text names nothing in `review.py` or `keys.py` and nothing past `qa.py` line 200, so none of it bears on this file.
- `live.py`, `workmap.py` and `selection.py` were outside your list. I read them only to check lines 14 and 15.

Files read:
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
