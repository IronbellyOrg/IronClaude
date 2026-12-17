sha256 of the file the reader was given: 4dd02c2b021648814f0daf44e24d8475494a3d4580bbda25996c35e4f335c17d
reader prompt: ./artifacts/reader-prompts/final-refresh-read-4.md

(Reader report: no A or O. Notes and not-verified list verbatim; the long "what held" list is shortened.)

## Disagreements (A and O)

None.

## Notes (N, wording only)

- Line 14, "`live --require-fresh` reads nothing". It reads local files (`live/*.json`, `plan/map.json`, `rulings.tsv`; `live.py:349-355, 416-428`) and makes no GitHub read. The flag's help text in `iterplan.py:1713` says the same.
- Line 7 gives the `--rebuild` backup case as "when a worker holds `plan/pairs.tsv` as its stub". The file must also exist (`state.py:652`). Line 8 states that condition.
- Line 8, "An argument the parser refuses before it reaches that flag (such as `--run` with no value)". The example is right: `--run -h` errors out as `E-ITER-USAGE`. The general form for an unknown flag placed before `-h` was not checked (see below).

## What held (shortened)

- Line 7: `--refresh` is not a verb, `pull --refresh` and `pairs --new` return not-built, exit 2, before the config is read; one record line and one receipt with no wave; the `pairs --new --rebuild` backup path through `check_overwrite` and `backup_before`.
- Line 8: the order and codes of the four checks, only `pairs` has `writes`, the fifth refusal and its condition, `register_worker` and `Status: incomplete`, `workers.tsv` read only when `plan/pairs.tsv` exists, `TablesError` giving `E-ITER-USAGE` exit 1 with wave 4, a `workers.tsv` not UTF-8 or not openable ends in a trace, `-h` and `--help` exit 0 before `--run`, an invalid `run.lock` (or one with no `session`) traces, a bad `state.json` fails after the lock check.
- Lines 9 to 17: all compared and equal (wave R end check and record line, stale waves and receipts, the stopped run and `worker --take-over`, `abandon_started`, `E-ITER-WORKER-STALLED`, the `hold` message, the close path, all of `live`, `prepare qa` and `check qa` for `refresh`, wave 13).

## Not verified

- `--resume <run-id>` (line 10): not a driver flag; session level.
- `-h` with an earlier unknown flag: believed to print help (stdlib behaviour); not in the code given. (Checked by the worker with the driver: `prepare qa --bogus -h` prints the help and exits 0.)
- The `state` list and the headers of `tsv-schemas.json` were not read by this reader (an earlier reader read them).
- Other `live` inputs through `workmap.load_inputs` and `selection.load_inputs` (not every path traced; the four files named are the ones whose absence gives exit 1 with a message and no code).
- Not read: `rulings.py`, `planrecord.py`, `render.py`, `review.py`, `keys.py`, `templates/record.md`; `intake.py` and `error-codes.json` read by search only.
