sha256 of the file the reader was given: 961b805ae610d3212578ffcd3a616e8a71fd82fa280c583ed8b551fdcfd618e4
reader prompt: ./artifacts/reader-prompts/publish-read-3.md

**Result: no A or O disagreements found.** I read all of `publish.md` (14 lines) against the code. I found two wording-level notes (N), listed below.

## Disagreements (A and O)

None.

## Notes (N)

1. Line 7, "opening the run only takes the group and other permission bits off the run folder".
   - `state.open_run` calls `tighten(run.path)` (`state.py:109-116`). `tighten` walks the folder and every folder and file under it, skipping symlinks (`state.py:91-106`).
   - So the effect reaches the whole run tree, not only the top folder. It also runs on any call that opens an existing run, including a refused one.
   - A reader would act the same either way.
2. Line 10, "nothing uses them yet".
   - `vocabulary.json:435-436` maps `publish_skill` and `publish_monitor` to first wave 12. `state.config_slice` and `WAVE_INPUTS[12]` and `[13]` (`state.py:296-314, 449-450`) therefore include them in the wave 12 and 13 input hashes.
   - No call of a verb writes a wave 12 receipt. `publish-prep` is not registered (`iterplan.py:110-116, 320-338`), and `status` registers with wave None and no lock (`iterplan.py:2551`).
   - `stale_waves` (`state.py:578-593`) only looks at waves that have a record, so the hash use has no visible effect.
   - Nothing else reads the fields. A grep of `scripts/` outside `config.py` finds no use of either name.

## What I compared and found equal

- **Line 7, the not-built verb** (`iterplan.py:320-338`, `_main` at 383-384).
  - `publish-prep` is in `ALL_VERBS` (line 103) and not registered, so `_main` calls `not_built`. It emits an `ITERPLAN publish-prep not-built message=...` line and returns 2.
  - `NOT_BUILT_WAVE["publish-prep"]` is 12. The message is `UNBUILT_LINE.format(n=12)`, which is `wave 12 not built in this version` (`vocabulary.json:303`).
  - It runs `open_run` and `hold` only when `--run` is given and the wave is not None. `hold` checks the lock holder and then `refuse_if_stopped` (`state.py:179-192`).
  - It appends the line only if `has_unbuilt_line` is false, so a stopped run gets none.
  - Errors in `KNOWN_ERRORS` (which includes `StateError`) are swallowed. `_finish` is never reached, so there is no record line and no receipt.
  - `_loose` takes `--run` and `--session`, including the `=` form.
- **Line 8, when the wave ends.**
  - `ends_12` is `_unbuilt(run, 12)`, which is `has_unbuilt_line`: an exact line match after splitting on `\n` (`state.py:618-619, 916-917`).
  - `intake` writes the lines for every `UNBUILT_WAVES` entry (8 and 12) into a new run's `record.md`. They go into the template slot `{{RF_PLACEHOLDER:unbuilt_lines}}`, which sits on its own line (`intake.py:602-616, 625-640`, `templates/record.md:11`).
  - `intake --run` order in `_intake` (`iterplan.py:552-640`): `open_run`, then `hold`, then `config.load`, then the sha check that raises `E-ITER-CONFIG-INVALID` unless `--amend`, then `config_diff` and `amend` if `--amend`, then `gather`, then `ensure_unbuilt_lines`, then the wait result.
  - Every precondition in the text appears: held and not stopped, team file loads, same file or taken in by `--amend`, and the intake reads. A branch role wait comes back from `gather` as `waits` and is reported after `ensure_unbuilt_lines`. The line is therefore added before the wait is reported.
- **Line 9, `published`.** `closeout.published` (`closeout.py:110-117`) returns `publish/<first sub-folder name>` only for directories inside `publish/`. Otherwise it returns None, which `scalar` prints as `null` (`closeout.py:304-306`). Nothing in the code creates a `publish/` folder; I found no code that makes one. `values_for(None)` also gives `published` None (`closeout.py:273`).
- **Line 10, config fields.**
  - `RE_SKILL = ^[a-z][a-z0-9-]{0,63}$` (`config.py:42`), so a lower-case first letter, then lower-case letters, digits and hyphens, within a length bound.
  - `validate` accepts `none` or an `RE_SKILL` match and defaults to `pr-submit` when the field is absent (`config.py:24, 534-547`). Anything else goes through `_pat`, which calls `_bad` and raises `E-ITER-CONFIG-INVALID` (`config.py:101-102, 213-217`).
  - `publish_monitor` goes through `_int(..., 0, 3)` with default 3 (`config.py:25, 548-550`). `_int` rejects bools and non-integers and values outside 0 to 3 with the same code (`config.py:186-196`).
- **Line 11, the approval line.**
  - `parse_line` (`brief.py:454-520`) takes the parts in the order `without`, then `no-publish`, then `accept-findings`.
  - `_approve` writes `no_publish` as `yes` or `no` into the `approvals.tsv` row, and into the result kv (`iterplan.py:2336, 2348`).
  - No code reads `no_publish` after that. The only mentions are `tsv-schemas.json` and the approval wait text.
- **Line 12, the result block.**
  - `escalations` (`closeout.py:222-257`) appends, for each wave in `unbuilt_waves(run)`, `wave {n} is not built: ...`. `outcome_of` returns `partial` when there are items and no stop.
  - `values_for` (`closeout.py:264-300`) sets `items = []` when a stop is set, either from `state["stopped"]` or from a forced `--stop` code. The outcome is then `stopped` with no escalations.
  - `_status` (`iterplan.py:2499-2548`): a `--stop` code that is a wait code (the exit 5 codes) returns a wait with no block. A code in `NO_BLOCK` (`E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-USAGE`) returns exit 2 with no block. Any other code prints the block as `stopped`.
  - The template key is `outcome:` (`templates/build/result.md:5`).
- **Line 3.** The statement that the wave is not built holds. `publish-prep` is unregistered and `ends_12` rests on the line alone. The wave 12 slot is kept in the table, the end check and the result block as the text says.
- **Line 14.** No code in the files read publishes, pushes or opens anything for wave 12.

## Not verified

- Line 9, "The fourth wait (the publication hand-off) does not occur". `error-codes.json` lists exit-5 waits for `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`. `brief` also ends in a wait. I found no code or data that names a "fourth" wait, so the count and label rest on the design, which I did not read.
- Line 11, "The design is that ... calls, with the `Skill` tool, only the skill ...". This describes future behaviour. No code exists to compare it with.
- I did not read the internals of `intake.gather`, `intake.amend`, `intake.config_diff` or `config.load`. I relied on their position in `_intake` and on the exceptions it catches. I did not read `render.py`, `tables.py`, `keys.py` or `planrecord.py`; no sentence in the text depends on them beyond `closeout.py`'s calls into them.

Files compared: refs/publish.md; scripts/iterplan.py; scripts/lib/closeout.py, state.py, config.py, brief.py (`parse_line`), intake.py (`ensure_unbuilt_lines`, `record_stub`, `write_new_run`); data/vocabulary.json, data/error-codes.json; templates/record.md; templates/build/result.md (the last three added beyond the list by the reader).
