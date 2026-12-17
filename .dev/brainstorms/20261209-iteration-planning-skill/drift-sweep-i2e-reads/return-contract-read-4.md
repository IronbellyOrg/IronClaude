sha256 of the file the reader was given: db1ea19554b5b8f7c087465fa476c56bd08c94b3ac31db54a3a041445a0819eb
reader prompt: ./artifacts/reader-prompts/return-contract-read-4.md

Disagreements first, then notes, then what held, then what I did not read.

## Disagreements (A and O)

**1. O (complete-claiming): the list of read errors that yield "no live read"**
- Text line 3: "...and it says so when the read fails with a GitHub, snapshot, table, key, file or value error."
- Code: `closeout.py:392-400`, in `live_text`, catches seven classes: `ghmod.GhError`, `snapshot.SnapshotError`, `tables.TablesError`, `keymod.KeysError`, `OSError`, `KeyError`, `ValueError`.
- The text names six kinds. "Key" can cover only one of `KeysError` and the built-in `KeyError`, so one of the two is missing. The sentence reads as the whole set.

**2. A: what the report says when the read fails**
- Text line 3: "Otherwise it says that no live read was made, and it says so when the read fails..."
- Code: `closeout.py:380-381` returns "No live read: the plan files it compares with are not built yet." That covers `cfg is None`, a missing `keys.tsv` and missing plan files. On a failed read, `closeout.py:401` returns "The live read failed: <message>".
- So a failed read produces a "failed" sentence carrying the error message, not a "no live read was made" sentence. The `cfg is None` case also blames "plan files not built yet", although the cause there is an unreadable config or facts file.
- Impact is low, but the two strings differ.

**3. O: which review rows are named**
- Text line 11: "A review row is named only when it is in the current loop..., its status is not `resolved`... and its category is not `other`."
- Code: `closeout.py:239` calls `review.blocking_rows`, which (`review.py:390-396`) takes `loop_state(...)["blocking"]`. That list (`review.py:305-309`) keeps a row when `is_strict(strictest(run, ledger, r))` holds and its status is not `resolved`.
- `strictest` (`review.py:259-264`) takes the strictest category across all members of the row, each read from that member's own report (`review.py:233-256`). The ledger row's own `category` is used only when the row has no members. `UNREADABLE` also counts as strict.
- A row whose own category field says `other` is still named if any member is strict. The text's "its category" reads as the row's own category, so the condition is incomplete.
- The first sentence of Close step 1 does name the unreadable case.

## Notes (N)

- **Text line 3:** "takes the group and other permission bits off its folder". `state.tighten` (`state.py:91-106`, called from `open_run` at `state.py:113`) walks every folder and file under the run folder, not only the folder.
- **Close step 2, last sentence:** "the verbs that work on the plan and `worker --take-over` need the run lock". Every verb except `status` and a new `intake` needs the lock: `iterplan.py:399` calls `hold`, and `intake --run` holds it at `iterplan.py:563`. `ruling list`, `quiet` and the not-built verbs with `--run` (`iterplan.py:332`) also need it. The conclusion ("cannot be resumed or taken over") is true.
- **Close step 2:** "`record.md` gets `Status: complete` as its first line". `closeout.py:487-489` replaces the existing first line (`Status: incomplete` in the template). It does not insert a new line. The effect is the same.

## What held (compared and equal)

**Paragraph 1 (close and lock)**
- `--final` is refused for another session's lock: `check_lock` (`closeout.py:463-475`) raises `E-ITER-RUN-LOCKED` with exit 4, unless a stop is recorded in `state.json`. A `--stop` argument does not count (`iterplan.py:2527`).
- Nothing is written on that refusal. `status` has `needs_run=False`, so `held` stays False and `_finish` writes no record line or receipt. The `tighten` in `open_run` runs first, as the text says.
- Only `status` passes `block=` (`iterplan.py:2523` and `iterplan.py:2548`).
- Without `--final`, no lock is needed, a new report is written, and the same block is printed.
- The live-read conditions match: config and facts readable (`cfg` is None when either fails, per `_status_inputs`), `keys.tsv` exists, and `live.PLAN_FILES` (`live.py:149-154`) are `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`.
- A readable `config.lock.json` that fails validation raises `ConfigError`.
  - `Ctx.config` (`iterplan.py:200-204`) catches only `ValueError`, and `_status_inputs` (`iterplan.py:2483`) does not catch `ConfigError`.
  - It reaches `KNOWN_ERRORS`, so the result is `E-ITER-CONFIG-INVALID` with exit 2 and no block.
  - `new_status_path` runs after `_status_inputs`, so no report is written.
  - With `--final`, it happens after `closeout.close` and both `result.md` writes.
  - No other status code path validates the config. I grepped for `config.validate` and `config.load`.

**Paragraph 2 (`--stop`)**
- A stop before any run (`closeout.py:266-277`, `iterplan.py:2513-2524`): `run`, `wave` and `plan` are null, board counts are zero, escalations are empty, and `outcome` is `stopped`. `published` is null, `stop` holds the code, and `next` is "fix the cause the message names, then run the command again". It exits 0.
- `--run` is left out only with `--stop` and no `--final`; otherwise `E-ITER-USAGE` (`iterplan.py:2514-2517`).
- With a run, `values_for` gives `stop` set, outcome `stopped` and no escalations, also with `--final`.
- With a run, `next` is "...then resume", except `E-ITER-OVERWRITE-REFUSED` (`closeout.py:283-287`).
- The result line carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final`, `next` in that order (`iterplan.py:2538-2547`).
- The no-run line carries only `outcome` and `stop`.
- A null `wave`, `plan` or `next` shows as `none`.

**Paragraph 3 (waits and no-block stops)**
- `error-codes.json` has exit 5 only for `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`. `WAIT_CODES` is derived from it.
- Wait codes give one `DECISION NEEDED:` line, no block, and exit 5.
- `E-ITER-USAGE` and `E-ITER-NOT-A-PERSON-SESSION` give exit 2 and no block.
- These checks run before `open_run` (`iterplan.py:2503-2512`), so nothing is closed, even with `--final`.

**Close step 1**
- `--final` checks no wave; `close` runs `check_lock` only.
- The first stale or unended wave is listed (`closeout.py:225-238`). Waves 8 and 12 are skipped. Wave 10 gives the approval-wait wording.
- Entry order matches: wave entry, review sentence, journal entries, watcher skips, board counts, then the unbuilt sentences.
- Journal entries cover `failed`, `intent`, `drift` and `restricted`.
- Board counts are listed only when `closed`, `restricted` or `mismatches` is not zero.
- The `qa/` folder condition is right, and `deferred` rows are named (`status != "resolved"`).
- Outcome rule: `partial` when any entry is listed, `stopped` when a stop is recorded or given, and a stop lists no entry.

**Close step 2**
- Order of `--final` (`iterplan.py:2526-2537`): `check_lock`, then `result.md` from `templates/build/result.md`, then `close`, then the block built again, `result.md` rewritten, and the report written.
- `close` returns early with no ClickUp line and no flip when there is no lock. Otherwise the order is ClickUp line, `Status: complete`, release lock.

**Close step 3**
- `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$` (`config.py:42`).
- `none` is accepted, the default is `iteration-clickup`, and a bad value gives `E-ITER-CONFIG-INVALID` (`config.py:534-547`).
- `close` never looks for a skill file. The line `ClickUp: not called (not built in this version)` is added once, guarded by a `ClickUp:` prefix check, and only when the lock exists.

**The block table and text**
- Nine keys in template order (`templates/build/result.md`), and the table matches.
- `wave` is the last of the unbroken run of held waves from 0, or null (`last_wave`).
- `plan` is the first 12 characters of the plan hash, or null until `plan/map.json` exists.
- Board mapping matches `JOURNAL_COUNT`. The journal states are `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`, `left-alone` and `intent`, so only `left-alone` and `intent` count nowhere.
- `published` is the first sorted sub-directory of `publish/`. Nothing in `scripts/` creates `publish/`.
- `next` follows `closeout.py:282-289`, including the "first non-unbuilt entry, else the first entry" rule.
- The unbuilt sentence starts `wave <n> is not built`.
- `intake` writes the unbuilt lines for waves 8 and 12 into a new record (`record_stub`) and into a continued one (`ensure_unbuilt_lines`), so such a run that is not stopped ends `partial`.
- `clean` rewrites `#n`, `PR n` and the wide dashes with exactly the text's lookbehind sets.
- `check_text` refuses `name#12`. `RenderError` is not in `KNOWN_ERRORS`, so no `E-ITER` code is produced and no block is printed.
- Nothing checks that the block names no agent or model.
- The block is printed last as a fenced yaml block.
- `refs/apply.md` exists.

## What I did not read or verify

- I did not read `planrecord.py`, `tables.py` or `keys.py` in full. Nothing in the text depended on them beyond what `closeout.py` imports.
- I did not open `refs/apply.md` for its content, only confirmed it exists.
- I did not verify the "design" statement that a later version will call the ClickUp skill with the `Skill` tool and look up the two command-file paths. It describes future behaviour, and no code reads or contradicts it.
- I did not read `intake.write_new_run` beyond the `record_stub` call site (`intake.py:637`) and `ensure_unbuilt_lines`.
- I did not verify which exact exceptions `live.read` can raise beyond those `live_text` catches.
