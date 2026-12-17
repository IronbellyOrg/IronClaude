sha256 of the file the reader was given: bb2889afa4b643e9b35d191c9b9c23a9f9f062c8881927f6adfad8e83f989c25
reader prompt: ./artifacts/reader-prompts/final-refresh-read-2.md

(Reader report, verbatim for the disagreements, notes and not-verified list; the long "what held" list is shortened.)

## Disagreements (A and O)

**O-1. Record lines of a call that is not refused (minor, a reader could still act correctly).**
- Text, line 7: "A call that is not refused prints a not-built line and exits 2. It changes no plan file, but the driver adds one line to `record.md` and one receipt (with no wave)."
- Code: `iterplan.py:401-402` runs `state.check_overwrite` for every file in `verb.writes`, and `pairs` registers `writes=("plan/pairs.tsv",)` (`iterplan.py:1488`). `state.py:650-659` calls `backup_before` when `plan/pairs.tsv` exists, a worker holds it as started or filled, and `--rebuild` is given. `backup_before` copies the file and appends a backup line to `record.md` (`state.py:633-636`). `_finish` then adds the ordinary line (`iterplan.py:290`).
- So `pairs --new --rebuild` can add two record lines and a `backup/before-pairs-N/` copy while still ending in the not-built exit 2.
- Line 8 describes the backup line, but only inside the fifth-refusal sentence. Line 7 reads as the whole rule for the call that is not refused.
- This is COMPLETE-CLAIMING. The state needs a worker row on `plan/pairs.tsv`, which line 8 says no driver call creates. So it is reachable only with a hand-edited `workers.tsv`.

**O-2. A lock file or `state.json` that cannot be read.**
- Text, line 8, checks 3 and 4: "A run this session does not hold gives `E-ITER-RUN-LOCKED`, exit 4 ... (another session holds it, or it has no lock). A stopped run that this session holds gives the code of its stop, exit 4".
- Code: `state.lock_holder` (`state.py:174-176`) does `json.loads(p.read_text())` and catches nothing. `hold` (`state.py:179-192`) reads `holder["session"]`. `refuse_if_stopped` (`state.py:716-717`) does `load_state`, which is `json.loads` (`state.py:493-494`). `ValueError` and `KeyError` are not in `KNOWN_ERRORS` (`iterplan.py:61-71`), and `_main` catches only `UsageError` and `KNOWN_ERRORS` (`iterplan.py:404-407`).
- A `run.lock` that is not valid JSON, or has no `session` key, or a `state.json` that is not valid JSON, ends in an error trace with no code, no record line and no receipt, not in `E-ITER-RUN-LOCKED` or a stop code.
- `open_run` (`state.py:109-116`) checks only that `state.json` exists.
- The same text lists the trace cases for `workers.tsv` and `facts.json` and omits these two. Checks 3 and 4 read as the whole rule.

## Notes (N)

**N-1.** Text, line 15: "in the steps after it that read the old baseline and the rulings (a damaged `live/plan-facts.tsv` or `rulings.tsv`, for example)".
- A damaged `rulings.tsv` already fails inside `live.read`, at `planned_keys` (`live.py:42`), which is the read step.
- `rulings.read_effective` is also called after the read (`iterplan.py:1763`). So the step exists and the baseline outcome is the same. Only the placement of the example differs.

## What held (shortened)

- Line 3 (no end check, no wave line in `record.md`), line 7 (`--refresh` only on `pull`, `--new` only on `pairs`, both not-built exit 2, receipt with no wave).
- Line 8: the order of the four checks, the codes and exit values, only `pairs` has `writes`, the `check_overwrite` condition, `--rebuild` backup, `Status: incomplete`, `workers.tsv` read only when it exists, the table refusal `E-ITER-USAGE` exit 1 with wave 4, the closed `state` column, a `workers.tsv` not UTF-8 or not openable is not caught (no record line, no receipt), `-h` and `--help` exit 0 before `--run` is looked at with no `ITERPLAN` line, `--run` with no value gives `E-ITER-USAGE`, exit 2.
- Lines 10 to 17: receipts and waves, `status` and the stop, `worker --take-over` and `E-ITER-WORKER-STALLED`, the `E-ITER-RUN-LOCKED` message for a stopped run, the close path, `live` (`--require-fresh`, config and facts reads, `keys.tsv`, waves 2 to 6 files, baseline writing), `prepare qa` and `check qa` for `refresh`, wave 13.

## Not verified, and not read

- The command-level `--refresh` flag, "answered by the session" (the driver has no code for it).
- The `--resume <run-id>` flag (`iterplan.py` has no such argument; only a docstring in `state.py:597` names it).
- The long lines of `error-codes.json`.
- Not read: `intake.py`, `rulings.py`, `planrecord.py`, `render.py`, `review.py`, `keys.py`, `templates/record.md`; `.dev/`, `tests/` and the design documents, as instructed.
