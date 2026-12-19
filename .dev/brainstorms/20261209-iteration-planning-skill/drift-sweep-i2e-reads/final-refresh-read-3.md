sha256 of the file the reader was given: 26b30aed6f893fb89bf71dd44119892988c892c764cb22b98fccd4801845135b
reader prompt: ./artifacts/reader-prompts/final-refresh-read-3.md

(Reader report, verbatim for the disagreements, notes and not-verified list; the long "what held" list is shortened.)

## Disagreements (A and O)

**O-1 (omission, low weight). The `state.json` trace is stated without its condition.**
- Text (line 8, last sentence): "A `run.lock` or `state.json` that is not valid JSON, or cannot be opened, is not covered by these checks: the call ends in an error trace with no code, and adds no record line and no receipt."
- Code: `state.py:179-192` (`hold`) and `iterplan.py:399` (the call to `hold`).
  - `hold` reads `run.lock` first. With no lock file it raises `E-ITER-RUN-LOCKED`. With another session's lock it also raises `E-ITER-RUN-LOCKED`.
  - Only a lock this session holds reaches `refuse_if_stopped` (`state.py:716-717`), which calls `load_state` and parses `state.json`.
  - So a bad `state.json` ends in a trace only when this session holds the lock. Otherwise the call ends with `E-ITER-RUN-LOCKED`, exit 4.
  - `open_run` (`state.py:109-116`) only checks that `state.json` exists, not what it holds.
- The sentence reads as the whole rule for `state.json`. The sentence before it says "they run in this order", but the trace sentence does not say it comes after the lock check.
- A bad `run.lock` does trace in every case, because `lock_holder` parses it first.

## Notes (N, wording only)

- **N-1.** Line 8: "a value outside the closed list of a column such as `state`; this list is not complete". `workers.tsv` has exactly one closed column, `state` (`tsv-schemas.json:241-248`). "a column such as" suggests more than one. It changes no action.
- **N-2.** Line 7: "when a worker holds `plan/pairs.tsv` as its stub". It leaves out that the file must exist and the worker's state must be `started` or `filled`. Line 8 gives the full condition (`state.py:640-659`).
- **N-3.** Line 14: "a `config.lock.json` that is not valid JSON". Non-UTF-8 content takes the same path (`UnicodeDecodeError` is a `ValueError`, `iterplan.py:199-204`). The text is correct for what it says.
- **N-4.** Line 8: "(`E-ITER-OVERWRITE-REFUSED` is the only stop code this version sets)". It holds: the only writer of `stopped` is `check_install` (`state.py:696-705`).

## What held (shortened)

- Line 7: `pull --refresh` and `pairs --new` return `not-built`, exit 2, before the config is read; they need `--run` and a held lock; one record line and one receipt with no wave; the `pairs --new --rebuild` backup path through `check_overwrite` and `backup_before`.
- Line 8: the order of the checks, no record line and no receipt for the first four, only `pairs` has `writes`, the fifth refusal and its condition, the `workers.tsv` table refusal (`E-ITER-USAGE`, exit 1, wave 4), a `workers.tsv` not UTF-8 or not openable ends in a trace, `workers.tsv` read only when `plan/pairs.tsv` exists, `Status: incomplete`, `-h` and `--help` exit 0 before `--run`, `--run` with no value gives `E-ITER-USAGE`, an invalid `run.lock` traces in every case.
- Lines 9 to 17: wave R end check and record line, receipts and waves, `status`, `worker --take-over` and the stop, `abandon_started`, `E-ITER-WORKER-STALLED`, the `E-ITER-RUN-LOCKED` message for a stopped run, close path, `live` (all of line 14 and 15), `prepare qa` and `check qa` for `refresh`, wave 13.

## Not verified or not read

- The command flag `--refresh` "answered by the session" (command file not read), and `--resume <run-id>` (not in the driver).
- `intake.py`, `rulings.py`, `planrecord.py`, `render.py`, `review.py`, `keys.py`, `templates/record.md` not read in full; `snapshot.py` only grepped.
- `lock_holder` returning valid JSON of the wrong shape (for example a missing `session` key): it would be a `KeyError` trace; the text does not claim it.
