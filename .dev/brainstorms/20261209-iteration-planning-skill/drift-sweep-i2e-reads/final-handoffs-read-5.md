sha256 of the file the reader was given: b4328f251203655870f095c92a315f74aecb06da648f4c19852ffc18c0cf16f5
reader prompt: ./artifacts/reader-prompts/final-handoffs-read-5.md

(Reader report: no A or O. Notes verbatim; the long "what held" list is shortened.)

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **N. Line 7, "These two verbs add no record log line and no receipt."** The same bullet says the verb may append `wave 8 not built in this version` to `record.md`, and that appended line is itself a record line. What the code skips is the logged per-call line and the receipt. `iterplan.py:320-338` (`not_built`) never calls `_finish` (`iterplan.py:281`). The reader can resolve this from context.
2. **N. Line 7, "is skipped with no error and no line."** The skipped call still prints the `ITERPLAN ... not-built` line and exits 2 (`iterplan.py:337-338`). "No line" means no record line.
3. **N. Line 7, "takes the group and other permission bits off the run folder and everything in it."** `state.py:91-106` (`tighten`) skips symlinks and changes only entries that have a group or other bit set.
4. **N. Line 9, "`intake` writes that line..." and "adds it to an older run's...".** Intake writes one line per unbuilt wave (`UNBUILT_WAVES` is `[8, 12]`), so it also writes the wave 12 line. The text names only wave 8.
5. **N. Line 12, "wave 13 reports `outcome: partial`".** `status` is registered with wave `None` (`iterplan.py:2551`); "wave 13" is the module's own naming (`closeout.py:1`).
6. **N. Line 11, "Until it is built, the approval brief names the launch route...".** `brief.what_yes_writes` lists the route for every story that has a row, with no condition on wave 8 (`brief.py:232-254`). "Until it is built" is a version statement the code does not test.

## What held (shortened)

- Line 7: both verbs not-built, exit 2, wave 8, the append rules, the skip of a missing, other-session, no-lock or stopped run, an unreadable `run.lock` traces, an unreadable `state.json` traces only after the lock check (only for a run this session holds), `tighten`.
- Line 8: both verbs registered, the target check before `ctx.config()`, the refusal order and codes and exits, the only stop code, no record line and no receipt for a refusal, one record line and one receipt (no wave, status "error") for an accepted call, `check qa` has no `--rebuild`, `-h` and `--help` exit 0 before `--run`, `--run` with no value gives `E-ITER-USAGE`, an unreadable lock including one with no `session` traces.
- Line 9: `ends_8`, `record_stub`, the held and not-stopped run, the team file load, the bytes rule and the missing `config.lock.json` with and without `--amend`, `config_diff`, the order of the steps before `ensure_unbuilt_lines`, the branch role wait, every uncaught case of the new sentence (`facts.json`, `rulings.tsv`, `config.lock.json`), `TablesError` giving `E-ITER-USAGE`, exit 1.
- Line 10: `_files_under`, `_fenced_body`, `.tmp-` files, path counted, no script writes `handoff/`, `PLAN.md` and `overview/`.
- Line 11: `what_yes_writes` lists one route per story key that has a row; a closed issue gets no row.
- Line 12: `escalations`, `outcome_of`, the stop paths, `status` takes no lock, the `--stop` early returns.
- Error codes and exit numbers against `error-codes.json`.

## Not verified

- Line 10, "When this wave is built, its files are covered the same way" (a future version).
- Line 14, an instruction with nothing in the code to compare.
- Line 3, the part about "the wave table" (other text); only the end check and the result block were confirmed.
- argparse prefix abbreviations such as `--he`.
- A `record.md` that is not valid UTF-8 would make `has_unbuilt_line` raise in `not_built`; the text does not mention it.
- Not read end to end: `planrecord.py`, `render.py`, `workers.py`, `review.py`, `keys.py`, `rulings.py`.
