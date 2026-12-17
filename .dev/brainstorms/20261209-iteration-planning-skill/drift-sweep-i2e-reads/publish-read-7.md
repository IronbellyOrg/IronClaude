sha256 of the file the reader was given: 1e2a8527902a2e8205989ff54c93fbf836736ba963114c54fb82ac77d30622cf
reader prompt: ./artifacts/reader-prompts/publish-read-7.md

**Result:** I found no A-type disagreements and one O-type omission. The rest of `refs/publish.md` matched the code on every point I could check.

## Disagreements

**O (omits a condition, COMPLETE-CLAIMING), low consequence**
- Text, line 8: "A `facts.json` that has content but no such entry ends the call."
- Code: `iterplan.py:567-574` reads `recorded["config"]["pointer"] or recorded["config"]["path"]`.
- The code needs the `config` entry to hold a `pointer` key, whether or not it is empty.
  - A `facts.json` with a `config` entry but no `pointer` key ends the call with an uncaught `KeyError`. The text's "no such entry" does not cover this.
  - The `path` key is read only when `pointer` is empty.
- Only a `facts.json` that intake did not write would trigger this. Intake always writes both keys (`intake.py:555-559`).

## Notes (N, wording only)

1. Line 8: "Without `--amend`, the team file must be the file the run was made with."
   - `iterplan.py:576-585` compares the SHA-256 of the loaded team file's bytes with `config.lock.json`. It does not compare paths.
   - A different path with identical bytes passes. The same path with edited bytes is refused with `E-ITER-CONFIG-INVALID`.
2. Line 10: "starts with a lower-case letter and goes on with lower-case letters, digits and hyphens".
   - `RE_SKILL` (`config.py:42`) is `^[a-z][a-z0-9-]{0,63}$`, matched with `rx.match` (`config.py:215`).
   - Python's `$` also matches before a trailing newline, so a value like `pr-submit\n` passes the check.
   - I read this from the regex and did not run it.
3. Line 10: "`publish_monitor` is a whole number".
   - `_int` (`config.py:186-196`) accepts only Python `int` and refuses `bool`. A JSON `2.0` parses as a float and is refused.
4. Line 8: errors from the `facts.json` JSON parse and the `KeyError` cases are not in `KNOWN_ERRORS` (`iterplan.py:61-71`).
   - They leave `_intake` and `_main` as uncaught exceptions, with no `ITERPLAN` line.
   - The text says only that the call ends before the line, which is true.

## What held

Line 7 (`publish-prep`):
- It prints `ITERPLAN publish-prep not-built message="wave 12 not built in this version"` and returns 2 (`iterplan.py:110-116, 320-338`). `publish-prep` is in `ALL_VERBS` and never registered, and no module under `lib/` calls `register(`.
- The text is right that no file content is written. `not_built` does not call `_finish`, so there is no receipt and no record line.
- `open_run` calls `tighten`, which removes only the group and other bits and skips links (`state.py:91-116`).
- The append happens only when `--run` is given and `state.hold` passes.
  - `hold` refuses when the lock is missing, held by another session, or the run is stopped (`state.py:179-192`).
  - Those errors are caught as `KNOWN_ERRORS`, so a stopped run gets no line.
  - The line is appended only if `has_unbuilt_line` is false (`iterplan.py:330-336`).
- The line text is `wave {n} not built in this version` (`vocabulary.json:303`).

Line 8 (wave end and `intake --run`):
- `ends_12` is `has_unbuilt_line(run, 12)`, a whole-line match (`state.py:618-619, 916-917`).
- A new run's `record.md` gets all unbuilt lines (8 and 12) through the template `unbuilt_lines` placeholder (`intake.py:602-616`, `record.md:11`).
- `intake --run` adds missing lines through `ensure_unbuilt_lines`, which is the last statement of the `try` block (`iterplan.py:609`, `intake.py:643-646`).
- A branch-role wait returns after the `try`, so the line is already written (`iterplan.py:631-639`).
- The order of steps matches `iterplan.py:552-609`:
  1. Open the run, then `hold` (lock, session, stopped).
  2. Parse `facts.json`.
  3. Take the team file name from `facts.json`, only when `--config` is absent. An empty or absent `facts.json`, or an empty name, gives `None`, which `config.load` turns into the install default.
  4. `config.load`.
  5. Without `--amend`, the hash comparison (`config.lock.json` against the loaded file). With `--amend`, parse both files as JSON and run `config_diff`.
  6. The iteration title is read as `recorded["iteration"]["title"]` only when `--iteration` is absent, and only after the team file checks.
  7. `load_rulings` goes through `tables.read`.
  8. `gather`.
  9. `amend`, which writes one `config-change` ruling per changed key (`intake.py:690-701`) and writes none when nothing changed.
  10. `write_facts`.
  11. `ensure_unbuilt_lines`.

Line 9:
- `published()` returns `None` unless `publish/` contains a directory (`closeout.py:110-117`). `scalar(None)` renders as `null` (`closeout.py:304-306`).
- Nothing under `scripts/` creates a `publish/` folder. A grep for `publish/` finds only that read.

Line 10:
- `publish_skill` is `none` or must satisfy `_pat(..., RE_SKILL, ...)`. It defaults to `pr-submit` when absent. Anything else raises `E-ITER-CONFIG-INVALID` (`config.py:534-547`).
- Every string value is checked, first for `RE_TOKEN` and then for `RE_PLACEHOLDER`, both with `E-ITER-CONFIG-INVALID` (`config.py:224-229`).
- `RE_PLACEHOLDER` covers angle-bracket text, `CHANGE[-_ ]?ME`, `REPLACE[-_ ]?ME` and `\bTODO\b`, case-insensitively (`config.py:47-49`). So `todo` and `change-me` match `RE_SKILL` and are still refused.
- `publish_monitor` runs through `_int(..., 0, 3)` with default 3 (`config.py:25, 548-550`).
- Nothing outside `config.py` reads `publish_skill` or `publish_monitor`.

Line 11:
- The approval line order is `without`, then `no-publish`, then `accept-findings` (`brief.py:482-513`).
- The approval row records `no_publish` as `yes` or `no` (`iterplan.py:2336`). The column exists (`tsv-schemas.json:217`).
- No reader of the value exists. The only code that sets or writes it is `brief.py:478, 497` and `iterplan.py:2336, 2348`.

Line 12:
- `escalations` appends `wave {n} is not built: ...` for each unbuilt wave that has its line (`closeout.py:250-256`).
- `outcome_of` returns `stopped` when a stop is set, `partial` when escalations exist, and `complete` otherwise (`closeout.py:260-261`). A stop, from a stopped run or from `--stop`, sets `items = []` (`closeout.py:279-280`).
- In `_status` (`iterplan.py:2499-2548`), a wait code returns exit 5 with no block. A no-block code returns `stopped` with no block. Any other `--stop` code prints the block with `outcome` `stopped`.

Line 14 is an instruction, not a code claim.

## Not verified

- "The fourth wait (the publication hand-off)": I found no code that counts waits, so the number "fourth" is unchecked. I found no publication wait in `error-codes.json` or in the code.
- The design sentence in line 11 ("calls, with the `Skill` tool, only the skill that `publish_skill` names, at the monitor level of `publish_monitor`") is a statement about future behaviour, with no code to read it against.
- `vocabulary.json:435-436` lists `publish_skill` and `publish_monitor` with first wave 12, so `config_slice` includes them for the wave 12 and 13 input hashes (`state.py:296-314, 449-450`).
  - No verb writes a wave 12 or 13 receipt, so that hash is never computed. This does not contradict "nothing uses them yet", but I did not trace every caller of `wave_input_hash`.
- `brief.py` and `tsv-schemas.json` are not on your list. I read `brief.py:454-520` and grepped `tsv-schemas.json` only to check the approval-line order and the `no_publish` column.

## Not read

I did not open `planrecord.py`, `render.py` or `keys.py` beyond grepping `planrecord.py` and `render.py` for publish and unbuilt terms, which found nothing. I did not open `.dev/`, `tests/` or any design or planning document.
