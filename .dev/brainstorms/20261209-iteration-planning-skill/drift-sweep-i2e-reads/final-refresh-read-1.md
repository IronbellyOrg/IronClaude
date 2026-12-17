sha256 of the file the reader was given: 89c42803415d85f63e594d49e130ea1a780f8eca858e764b3f92c6749e1b0e0d
reader prompt: ./artifacts/reader-prompts/final-refresh-read-1.md

(The "what held" list is shortened; disagreements, notes and not-read are verbatim.)

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **Line 8, "A `workers.tsv` that cannot be read as its table ... ends the call with the table refusal instead".**
   - The table refusal is only raised for `TablesError`, in `lib/tables.py:63-86`.
   - A `workers.tsv` that is not valid UTF-8 raises `UnicodeDecodeError` from `read_text`, in `tables.py:66`. A `workers.tsv` that cannot be opened raises `OSError`.
   - Neither is in `KNOWN_ERRORS` (`iterplan.py:61-71`), so both end in an error trace, not `E-ITER-USAGE` exit 1.
   - The text's own examples (empty, wrong header, wrong column count, value outside a closed list) are all `TablesError`, so I count this as a very narrow over-statement.

2. **Line 8, "a value outside the closed list of a column such as `state`".**
   - In the `workers.tsv` schema, `state` is the only closed column (`data/tsv-schemas.json:231-249`).
   - "A column such as" suggests more than one. This changes nothing a reader would act on.

3. **Line 7, "It changes no plan file, but the driver adds one line to `record.md` and one receipt".**
   - True for plan files. The call also rewrites `state.json`, because `write_receipt` calls `rebuild_state` (`state.py:528`, `state.py:544-563`).
   - `state.json` is not a plan file. The text does not claim otherwise.

## What I compared and found equal (shortened)

Line 7 (the two flags, `hold` first, one record line and one receipt with no wave, no `refresh` verb); line 8 (the four checks in order, `--target` required for the review verbs, the stop code, the only writer of `stopped`, no record line or receipt for a refused call, the fifth refusal of `pairs --new` and its `--rebuild` form, the table refusal with a receipt carrying wave 4, `register_worker` and the stub header); lines 9 and 17 (no wave R line, wave 13 never reports R); line 10 (the receipt wave rule, `rebuild_state`, `stale_waves`, `next_wave`); line 11 (`E-ITER-RUN-LOCKED` for another session or no lock, the not-built verbs, `worker --take-over` of a stopped run refused whoever holds the lock, `status` reporting a stopped run); line 12 (`take_over`, `abandon_started`, `HOME` unset or empty, a run with no lock, the same `hold` message for a stopped run); line 13 (`release_lock` only in `close`, `check_lock`); line 14 (`--require-fresh`, the order of the first needs, the error codes, the four plan files, the baseline); line 15 (only `live` writes the baseline, write before the exit 1, keys that left the plan keep their row, the newly opened issue compare); line 16 (the refresh review verbs); the cross-references.

## Not read, or not verified

- **Line 3, "so that the wave table and the result block stay complete".** This states a purpose, not a behaviour. The result block code has no wave R, and I could not check the reason against code.
- **Line 7, "The command flag `--refresh` is answered by the session".** This is slash-command behaviour in `SKILL.md`, not driver code. `SKILL.md` was outside the list and I did not read it.
- **Line 10, `--resume <run-id>`.** The driver has no `--resume` flag. The word appears only in docstrings (`state.py:597`) and in `closeout` text. Whether a closed run can be resumed is not enforced by the scripts.
- **Line 14, "the files of waves 2 to 6" as a complete list for `live`.** After the four-file check, `live.read` calls `workmap.load_inputs` and `selection.load_inputs`. Those read cards, `plan/link-dependencies.tsv`, `plan/overlaps.tsv` and others (`workmap.py:606-691`). I did not read `selection.py` or the rest of `workmap.py`, so I cannot say how a missing one of those behaves. The text's list matches `missing_plan_files`.
- **Files named in the brief that I did not read.** `rulings.py`, `planrecord.py`, `render.py`, `review.py` and `keys.py` carry no claim in this text. I did not read `_ruling_add`, `_quiet` or the rest of `iterplan.py` that the text does not name.
- **Contents of the `error-codes.json` long lines.** The tool omitted them. I used only the short `when` fields that were shown.
