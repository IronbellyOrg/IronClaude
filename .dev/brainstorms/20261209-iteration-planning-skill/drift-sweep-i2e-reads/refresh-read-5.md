sha256 of the file the reader was given: df91eab2384d2f6996398e6955f9c2265c0a6d949ca0b891a69039dc9f34ee4c
reader prompt: ./artifacts/reader-prompts/refresh-read-5.md

**Disagreements (A and O)**

No A finding: I found nothing in the text that states something the code contradicts. There are two O findings, both minor.

1. **O (Medium, consumer-unknown)**
   - Text (line 14): "without one of them: `E-ITER-RUN-NOT-FOUND`, exit 2; a `config.lock.json` that is there but fails the config rules gives `E-ITER-CONFIG-INVALID`, exit 2".
   - Code: `iterplan.py:190-204` (`Ctx.config`). A `config.lock.json` that is there but is not valid JSON hits `json.loads`, which raises `ValueError`. That is caught and re-raised as `E-ITER-RUN-NOT-FOUND`, exit 2, with the message "config.lock.json is not readable".
   - `ConfigError` is not a `ValueError` (`config.py:90`), so only a file that parses and then fails `validate` gives `E-ITER-CONFIG-INVALID`.
   - The text lists two cases (absent, and present but failing the rules). It reads as complete, and the unreadable-file case is not named. `data/error-codes.json:13` says "no readable `config.lock.json`".

2. **O (Medium, consumer-unknown)**
   - Text (line 15): "After a `live` call whose read completed, the baseline holds the newest values, also after one that exits 1 on a difference".
   - Code: `iterplan.py:1749-1765`. After `live.read` returns, `live.previous_projection(ctx.run)` runs, which is `tables.read` of `live/plan-facts.tsv` (`live.py:397-399`).
   - `tables.read` raises `TablesError` (`tables.py:70-85`) when the file's header or rows are wrong. `selection.iteration_moves(rulings.read_effective(...))` can also raise. Both are in `KNOWN_ERRORS`.
   - Either error ends the call before `live.write` (line 1765). The read has then completed but the baseline is untouched.
   - The text states the rule without that exception. Only the "stops before or during the read" case is covered, and these errors come after the read.

**Notes (N)**

- N1. Line 14, "`live` ... exits 1 on a difference": the exit-1 `live` call (`E-ITER-LIVE-DRIFT`) is only produced after `live.write` has run. This is consistent with line 15 and changes nothing a reader would act on.
- N2. Line 16, "print a not-built line": for `refresh` the line is `wave R not built in this version` (`qa.py:55-59`, via `UNBUILT_LINE.format(n="R")`).
  - Line 9 says Wave R has "no wave line in `record.md`". That is true: `has_unbuilt_line` (`state.py:618-619`) needs an exact-line match, and the call's record line starts with a timestamp.
  - A reader could still wonder about the text "wave R not built". Wording only.

**What I compared and found equal**

Line numbers refer to `refresh.md`.

- **Line 7: flags and not-built path.**
  - `pull --refresh` and `pairs --new` exist as flags (`iterplan.py:669`, `1230`) and return `not-built`, exit 2 (`673-676`, `1237-1244`).
  - There is no `refresh` verb in `ALL_VERBS` (`74-108`).
  - The not-built return comes before `ctx.config()` in `_pull` and `_pairs`.
  - For `prepare qa` (`1876-1879`) and `check qa` (`2013-2016`) it comes before `ctx.config()` too.
  - A held, non-refused call gets one record line (`_record`) and one receipt with wave `None`, because exit 2 is not in `(0, 1)` (`_finish`, `281-306`).
  - The code adds no wave line for these calls.
- **Line 8: the four checks, their order and codes.**
  - A parse error or a missing `--run` gives `E-ITER-USAGE`, exit 2 (`388-392`, `404-405`).
  - `--target` is `required=True` on both review verbs (`1856`, `2003`).
  - A flag the verb lacks is a parse error. `pull` has no `--rebuild`, because it has no `writes`.
  - `open_run` raises `E-ITER-RUN-NOT-FOUND`, exit 2, for no folder or no `state.json` (`state.py:109-112`).
  - `hold` checks the lock before the stop (`state.py:179-192`). So a missing lock or another session's lock gives `E-ITER-RUN-LOCKED`, exit 4, whether or not the run is stopped. A stopped run held by this session gives `stop["code"]`, exit 4.
  - `E-ITER-OVERWRITE-REFUSED` is the only code written to `stopped` (`state.py:696`, the only assignment of `"stopped"`). Its only caller is `check_install`.
  - `held` is set only after `hold` returns, so these four refusals add no record line and no receipt (`_finish` guard). They print an error line, not a not-built line.
- **Line 8: the fifth refusal for `pairs --new`.**
  - `pairs` is registered with `writes=("plan/pairs.tsv",)` (line 1488). `check_overwrite` runs after `hold` and before `verb.run` (lines 401-402).
  - It raises `E-ITER-OVERWRITE-REFUSED`, exit 4, only when the file exists, `worker_started` is true (a `workers.tsv` row with that `stub` and state `started` or `filled`, `state.py:640-647`), and `--rebuild` is absent.
  - That refusal happens with `held=True`, so a record line and a receipt are written.
  - With `--rebuild`, `backup_before` copies to `backup/before-pairs-N/` and appends a `backup:` record line (`state.py:622-637`).
  - No other one of the four calls has `writes`, and `prepare qa` returns before any overwrite check. So "only `pairs --new`" holds.
  - `register_worker` requires a first line equal to `Status: incomplete` (`workers.py:347-353`, `STUB_FIRST_LINE`). `pairs.tsv` starts with the header `pair_id\tkey_a\tkey_b\twhy` (`tsv-schemas.json:348-357`, `tables._text`). So no driver call can register it as a stub.
- **Line 9: no end check for wave R.** `ENDS` covers waves 0-13 only (`state.py:927-942`), and `UNBUILT_WAVES` is `[8, 12]` (`vocabulary.json:299`).
- **Line 10: staleness and resume.**
  - The wave is `verb.wave if exit_code in (0, 1) else None` (`iterplan.py:291`).
  - `rebuild_state` skips receipts whose wave is `None` (`state.py:549`).
  - `stale_waves` marks the first wave whose hash differs, plus every later wave that has a state record (`state.py:578-593`).
  - `next_wave` returns the first wave that is stale or whose end check fails (`596-604`).
  - Verbs with no wave: `worker`, `prepare qa` and `check qa` (`register(..., None, ...)`).
  - Exit codes 2, 3, 4 and 5 all give a receipt with no wave. A not-built call and a call refused after the lock is held are included.
- **Line 11: stopped runs and `worker --take-over`.**
  - `status` does not call `hold`. It reads the stop through `stop_of` (`closeout.py:132-136`).
  - Verbs not in `VERBS` go through `not_built` (`320-338`), which swallows the `hold` error (`StateError` is in `KNOWN_ERRORS`) and prints its not-built line.
  - `worker` is registered with `lock_skip="take_over"`, so `refuse_if_stopped` runs without checking the lock holder (`394-397`). A stopped run therefore gives the stop code whoever holds the lock, and `take_over` never runs.
- **Line 12: take-over.**
  - `take_over` raises `E-ITER-RUN-LOCKED`, exit 4, when there is no lock (`state.py:195-201`), after the stopped check above.
  - It moves the lock by atomic replace.
  - `abandon_started` handles only rows in state `started`. It removes the pointer and the `.binding` file. It restores the stub from `backup/<snap.backup>` when that copy exists (`workers.py:599-616`).
  - With `HOME` unset or empty, `pointer_dir` calls `home_dir()`, which raises `stalled` (`E-ITER-WORKER-STALLED`, exit 4). That happens at `workers.py:604`, before the loop that abandons jobs, and after the lock has already moved.
- **Line 13: `status --final`.**
  - `release_lock` is called only from `close` (`closeout.py:490`).
  - `check_lock` refuses with `E-ITER-RUN-LOCKED`, exit 4, only when there is a holder, the holder is another session, and the run is not stopped (`closeout.py:463-475`).
  - It runs before `result.md` is written (`iterplan.py:2527`).
  - Plain `status` takes no lock.
  - `hold` raises `E-ITER-RUN-LOCKED` for a run with no lock.
- **Line 14: `live`.**
  - `--require-fresh` returns before any config or GitHub read (`1720-1729`).
  - `stale_reason` gives "no live read" when no `live/*.json` exists, and gives "map/rulings changed" from the digest. Otherwise it returns `None` and the call exits 0.
  - The check order is `ctx.config()`, then `_facts`, then `keys.tsv` (`E-ITER-SNAPSHOT-COUNT`, exit 1, message "no complete snapshot: run pull first"), then `missing_plan_files` (exit 1, message only, no `code` key).
  - `PLAN_FILES` is exactly `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv` (`live.py:149-154`). `plan/map.json` is not in it. `assign` writes `themes.tsv` (wave 6, line 1562).
  - The baseline is `live/plan-facts.tsv`, falling back to `snapshot_projection` from the wave 1 files (`1758-1764`).
  - A difference gives `E-ITER-LIVE-DRIFT`, exit 1.
  - A `ConfigError` from `validate` gives `E-ITER-CONFIG-INVALID`, exit 2.
- **Line 15: the baseline.**
  - The only call to `live.write` is at `iterplan.py:1765`. `status` (`live_text`) calls only `live.read`. `pull` writes through `snapshot.write_pull`, which does not touch `live/`.
  - `live.write` runs before the drift result is returned, so the baseline is updated on exit 1.
  - A `SnapshotError` from `live.read` returns before `write` (`1750-1756`).
  - `kept` retains rows for keys the read did not cover (`live.py:386-388`).
  - `new_issues` compares against `keys.tsv` on every call. It uses in-scope repositories (`live.py:246`, `255-263`) and is added to the drift lines each time (`drift`, line 144).
  - `pull` rewrites `keys.tsv` (`snapshot.py:369`).
- **Line 16:** `unbuilt_message` reads `review_targets_unbuilt` (`["handoffs", "refresh"]`, `vocabulary.json:373-376`). Both review verbs return `not-built`, exit 2. `prepare qa` and `check qa` have no wave, so their receipts carry none anyway.
- **Line 17:** `closeout.unbuilt_waves` and `escalations` use only `state.UNBUILT_WAVES` (8 and 12). The result block has the nine fixed keys and none for wave R.
- **Line 19:** no code check applies; it is an instruction.

**Not verified**

- Line 7: the claim that "the session" answers the `--refresh` command flag, and line 10's `--resume <run-id>`. Neither is driver code; the driver has no `--resume` flag.
- Line 15: that `snapshot.pull` returns only open issues in `out["keys"]`. The text says "open issue" and I did not read `snapshot.pull` in full.
- I did not read `review.py`, `keys.py` or `vocabulary.json` beyond targeted greps, because no sentence of the text rests on them.
- I did not read `.dev/`, `tests/`, design documents or the compiled `.pyc` files.
- An unparseable `facts.json` raises `json.JSONDecodeError`, which is not in `KNOWN_ERRORS` (`iterplan.py:61-71`). It would escape as a traceback rather than give a code. The text does not claim otherwise, so I did not count it.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `refs/refresh.md`
- `scripts/iterplan.py`
- `scripts/lib/state.py`
- `scripts/lib/workers.py`
- `scripts/lib/closeout.py`
- `scripts/lib/tables.py`
- `scripts/lib/config.py`
- `scripts/lib/live.py`
- `scripts/lib/qa.py` (lines 15-74 plus a grep)
- `data/error-codes.json` (partial)
- `data/tsv-schemas.json` (the pairs entry)
- `data/vocabulary.json` (by grep)
