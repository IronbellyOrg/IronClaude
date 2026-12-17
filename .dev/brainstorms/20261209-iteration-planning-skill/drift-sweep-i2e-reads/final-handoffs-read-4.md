sha256 of the file the reader was given: d483194b23282eb5f6b262ec89d92019b7a010bc0a4e20764acfaab6fff84ad0
reader prompt: ./artifacts/reader-prompts/final-handoffs-read-4.md

(Reader report, verbatim for the disagreements, notes and not-verified list; the long "what held" list is shortened.)

## Disagreements (A and O)

**1. Label A, Medium. A bad `state.json` is not always "not skipped" (line 7, and the same sentence on line 8).**
- Text, line 7: "A run that is missing, held by another session, without a lock or stopped is skipped with no error and no line. A `run.lock` or `state.json` that is not valid JSON, or cannot be opened, is not skipped: the call ends in an error trace with no code."
- Text, line 8: "A `run.lock` or `state.json` that is not valid JSON, or cannot be opened, is not covered by these checks: the call ends in an error trace with no code."
- Code: `lib/state.py:179-192` (`hold`) reads `run.lock` first.
  - No lock raises `StateError` (line 183).
  - A lock held by another session raises `StateError` (line 186).
  - Only a lock this session holds reaches `refuse_if_stopped` (line 192), which calls `load_state` (`state.py:493`, `716-717`) and so reads `state.json`.
- `open_run` (`state.py:109-116`) only calls `exists()` on `state.json`. It does not parse it.
- Result: a run with an unparseable or unopenable `state.json` and no lock, or another session's lock, is skipped by `not_built` (`iterplan.py:335-336`). `StateError` is caught there. On line 8 it gives `E-ITER-RUN-LOCKED`, exit 4.
- The trace happens for `state.json` only when `run.lock` is valid and held by this session. For `run.lock` the text is right, because it is read first.
- I counted this as one defect, because lines 7 and 8 describe the same read order.

**2. Label O, Medium. The lists of causes of an error trace read as complete but are not (line 7, line 8, line 9).**
- Text, line 7 and 8: "not valid JSON, or cannot be opened". Text, line 9: "A `facts.json` that is not valid JSON, or a `rulings.tsv` that is not valid UTF-8 or cannot be opened ... With `--amend`, a `config.lock.json` that is not valid JSON ends in the same way."
- Code, other inputs that end in a trace with no code, in the same places:
  - `run.lock` that is valid JSON but not an object or without `session`: `holder["session"]` at `state.py:186` raises `KeyError` or `TypeError`.
  - `state.json` that is valid JSON but not an object: `.get("stopped")` at `state.py:717` raises `AttributeError`.
  - A truthy `stopped` without `code` or `reason`: `state.py:719-720` raises `KeyError`.
  - `facts.json` that is not valid UTF-8 or cannot be opened: `iterplan.py:566`. Line 9 names only "not valid JSON" for this file.
  - `config.lock.json` that is not valid UTF-8 or cannot be opened, with `--amend`: `iterplan.py:588`.
  - `config.lock.json` that cannot be opened, without `--amend`: `state.sha256_file` at `iterplan.py:579` raises `OSError`. A missing file is handled (it returns "absent"), but an unreadable one is not.
- The text never says its lists are the whole set, so I rate this Medium, not COMPLETE-CLAIMING.

## Notes (N)

- **Line 9, order.** The text lists the conditions as if the team file loads before the other inputs are read. The code reads `facts.json` first (`iterplan.py:565-566`), then loads the team file (line 575). With a bad `facts.json` and a bad team file, the trace wins over the config error. This changes nothing a reader would act on.
- **Line 9, "the same bytes".** The comparison is the hash of the resolved team file (`config.py:147`, a pointer is followed) against `config.lock.json`. Consistent with the text.
- **Line 9, other lines.** `ensure_unbuilt_lines` (`intake.py:643-646`) and `record_stub` (`intake.py:602-616`) add one line per unbuilt wave, which also covers the wave 12 line. The text talks only about the wave 8 line. True and not wrong.
- **Line 8, "Any other call is refused".** It is scoped to `--target handoffs`. A held run with another bad `--target` is not refused; it raises `UsageError` after the hold (`iterplan.py:1880`, `2017`), so it writes a record line and a receipt. The text does not claim otherwise.
- **Line 12, "wave 13 reports".** The `status` verb is registered with no wave (`iterplan.py:2551`). The text uses "wave 13" as the name of the close-out step, and the behaviour matches.

## What held (shortened)

- Line 7: both verbs go to `not_built`; message, append rules, skip of a missing, other-session, no-lock or stopped run, no record log line and no receipt.
- Line 8: the order of the checks against `_main`, the codes and exits, the only stop code, no record line and no receipt for a refusal, one record line and one receipt with no wave for an accepted call, `-h` and `--help`, `--run` with no value.
- Line 9: `ends_8`, `record_stub`, the order of the steps of `intake --run`, the missing `config.lock.json` with and without `--amend`, `config_diff`, the branch role wait, `TablesError` giving `E-ITER-USAGE` exit 1, the untrapped `facts.json` and `rulings.tsv` cases.
- Line 10: `plan_inputs`, `_files_under`, `_fenced_body`, no verb writes `handoff/`, `PLAN.md` and `overview/`.
- Line 11: `what_yes_writes` lists the launch route from every row of the write plan; a closed issue gets no row; a moved story gets rows with route `manual`.
- Line 12: `values_for`, `escalations`, `outcome_of`, `_status` with `--stop`.

## Not read, and not verified

- Not read: `workers.py`, `rulings.py` (except as called from `intake.amend`), `planrecord.py`, `render.py`, `review.py`, `keys.py`, `qa.py` (only `TARGET_WAVE` and `unbuilt_message`), `config.py` only at lines 85-153, `error-codes.json` only by grep.
- The `worker --take-over` path is not in the text.
- Whether a `worker --stub handoff/...` call could create a file under `handoff/` (bears on "no verb of this version makes one").
- Whether `intake.amend` and `rulings.add` can raise for a case the text does not list.
- The prospective sentence "When this wave is built, its files are covered the same way".
