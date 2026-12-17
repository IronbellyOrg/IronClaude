sha256 of the file the reader was given: c812043316d1f85f4d6f7799571e992ef99eb6de849c54728daad66bf5383558
reader prompt: ./artifacts/reader-prompts/publish-read-1.md

**Disagreements (A and O)**

O1. Line 8: "`intake --run` does this only for a run this session holds that is not stopped, and only when the reads of the intake did not stop it." This reads as the whole rule for when `intake --run` adds the line, and it is not (COMPLETE-CLAIMING).
- Code: `iterplan.py:561-609`. `ensure_unbuilt_lines` at line 609 is reached only if everything before it in the `try` passes. The text names only the first two conditions and the reads.
  - `state.hold` at 563 requires the lock to exist, belong to this session and the run not to be stopped (`state.py:179-192`). The text covers this part.
  - `config.load` (575) must pass.
  - Without `--amend`, the team file must be unchanged from `config.lock.json` (576-585). A change raises `E-ITER-CONFIG-INVALID`.
  - With `--amend`, `intake.config_diff` (586) and `intake.amend` (607) must not refuse. `config_amend_refused` in `vocabulary.json:439-445` lists keys they refuse.
  - A refusal at 576-585 or 586-590 is a config check on the team file, not a live read, and the text's "reads" does not clearly cover it.
- An exit-5 wait does not prevent the line. `ensure_unbuilt_lines` (609) runs before the wait result is built (631-639). A reader who counts a wait as a stop would wrongly expect no line on a wait. The code calls a wait a stop in places (`closeout.py:70-72`), so the text is ambiguous here.

**Notes (N)**

N1. Line 7: "It writes nothing". In `not_built` (`iterplan.py:320-338`), the `--run` branch calls `state.open_run`. That call runs `state.tighten` (`state.py:91-116`), which can chmod every file and folder under the run to remove group and other bits. No content or receipt is written, since `not_built` returns before `_finish`. This is a permission change only.

N2. Line 10: "nothing uses them yet". `publish_skill` and `publish_monitor` map to wave 12 in `vocabulary.json:435-436`. `WAVE_INPUTS[12]` and `[13]` are `CONFIG` (`state.py:449-450`), so both keys enter the wave 12 and 13 input hash through `config_slice` (`state.py:296-314`). No verb is registered at wave 12 or 13, and `status` and `not_built` write no wave receipt (`iterplan.py:291`, `2551`, `_finish`). The hash therefore never marks a wave stale in this version. The statement holds in effect.

**What held (compared and equal)**

- Line 7:
  - `publish-prep` is in `ALL_VERBS` (`iterplan.py:103`), is not registered anywhere, and maps to wave 12 in `NOT_BUILT_WAVE` (113). `_main` sends it to `not_built` (382-384).
  - `not_built` emits `ITERPLAN publish-prep not-built message="wave 12 not built in this version"` and returns 2 (337-338). `UNBUILT_LINE` is `wave {n} not built in this version` (`vocabulary.json:303`).
  - The append happens only when `--run` is present and wave is not None. It opens the run and calls `state.hold`, which needs this session's lock and a run that is not stopped. It appends only if `has_unbuilt_line` is false (330-334).
  - A stopped run raises from `refuse_if_stopped` inside `hold`. The error is caught by `KNOWN_ERRORS`, so the stopped run gets no line (335-336).
  - `--run=value` and `--run value` are both read by `_loose` (341-350).
- Line 8:
  - A new run gets the line. `record_stub` fills `{{RF_PLACEHOLDER:unbuilt_lines}}` (`templates/record.md:11`) with the lines for every wave in `UNBUILT_WAVES` (`intake.py:604-614`). `write_new_run` writes the stub (636-638).
  - `intake --run` calls `ensure_unbuilt_lines` (`intake.py:643-646`), which adds a missing line to an older run.
  - `ends_12` is `has_unbuilt_line(run, 12)` (`state.py:916-917`). That is an exact whole-line match on `record.md` split by newline (618-619). So the wave ends on the line alone, with no call of `publish-prep`.
- Line 9:
  - `published()` (`closeout.py:110-117`) returns `publish/<first sorted sub-folder>` or None. It counts only directories inside `publish/`, and a missing `publish/` gives None.
  - Nothing in the scripts creates a `publish/` folder (grep for "publish" in `scripts`).
- Line 10:
  - `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$` (`config.py:42`): a lower-case letter first, then lower-case letters, digits and hyphens, up to 64 characters.
  - `none` is accepted, and any other value goes through `_pat` to `_bad`, which raises `E-ITER-CONFIG-INVALID` (`config.py:534-547`, 101-102, 213-217).
  - The default for an absent `publish_skill` is `pr-submit` (24).
  - `publish_monitor` goes through `_int(…, 0, 3)` with default 3. A bool or non-integer is refused, and `_int` also raises `E-ITER-CONFIG-INVALID` (`config.py:186-196`, 548-550, 25).
  - Both fields are in `TOP_KEYS` (72-73) and are returned (573-574).
- Line 11:
  - `parse_line` (`brief.py:454-520`) takes `without`, then `no-publish`, then `accept-findings`, each optional and in that order. `no_publish` becomes True.
  - The approval row stores `"yes" if parsed["no_publish"] else "no"` (`iterplan.py:2336`). The closed values are yes and no (`tsv-schemas.json:225-228`).
  - Nothing else reads `no_publish`: grep over the whole skill folder finds only the writers, the parser, the schema and `refs/approve.md`.
  - Nothing in the code calls any skill or `publish_skill`, so "In this version nothing is called" holds.
- Line 12:
  - `escalations()` adds `wave {n} is not built: this version of the skill ends before it…` for each wave in `UNBUILT_WAVES` that has its line (`closeout.py:250-256`).
  - `outcome_of` gives `partial` when there is at least one item and no stop (260-261).
  - For a stopped run, `values_for` sets `items = []` and the outcome to `stopped` (278-300).
  - The `status` verb opens the run without needing the lock, so a stopped run is reported rather than refused (`iterplan.py:2525`, 2551).
  - The key is printed as `outcome:` in `templates/build/result.md:5`.

**Not verified (not read or not decidable from the named code)**

- Line 1: the title "Wave 12: Publish brief and messages", and the wave-table claim in line 3 (the wave table is not in the named files).
- Line 9: the numbering "The fourth wait (the publication hand-off)". `error-codes.json` has only two exit-5 codes (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`). The named code has no ordinal list of waits. The claim that no hand-off wait occurs holds, because nothing publishes.
- Line 11: "The design is that, when this wave is built…" and "With `publish_skill` set to `none` it calls nothing". These describe future design, and no code exists to compare.
- I did not read `intake.gather`, `intake.amend` or `intake.config_diff` beyond their call sites and the start of `config_diff`. I also did not read `render.py`, `tables.py`, `planrecord.py` or `keys.py` closely, since the text names nothing they enforce.
