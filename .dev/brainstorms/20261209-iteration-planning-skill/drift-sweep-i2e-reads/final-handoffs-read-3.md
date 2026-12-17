sha256 of the file the reader was given: f22206df2045557742501dd6896fbcc6baf9c05851fb20c57ee5bc03ea04009a
reader prompt: ./artifacts/reader-prompts/final-handoffs-read-3.md

(Reader report, verbatim for the disagreements, notes and not-verified list; the long "what held" list is shortened. The text line numbers below are the reader's, for the text as it was given.)

## Disagreements (A and O)

**O1. Line 11: "the approval brief names each story's launch route"** (reads as complete)
- Code: `lib/brief.py:150-151` builds the routes from `r.rows` only. `r.rows` is `plan.rows` (`brief.py:96`), and `lib/writeplan.py:551-558` fills it in `build()`.
- Stories that are open and not moved get their `story_rows`.
- Moved stories get `move_rows`, with route `manual` (`writeplan.py:486`).
- A closed issue gets no row, and the comment at `writeplan.py:554` says so. A closed story therefore has no launch-route line at `brief.py:239-242`.
- The text says "each story". The code lists the open stories with plan rows, and it adds moved stories, which are outside the plan.
- The part about a manual story is right. `brief.py:240` prints `manual, claim it by hand`.

**O2. Lines 7 and 8: the list of cases that are skipped or refused reads as the whole rule**
- Line 7: "A run that is missing, held by another session, without a lock or stopped is skipped with no error and no line."
- Line 8: "Any other call is refused, and the checks run in this order." The five checks follow.
- Both lists omit one case: a run whose `run.lock` or `state.json` is not valid JSON.
- In `lib/state.py:174-176`, `lock_holder` does `json.loads(p.read_text())`. In `state.py:716-717`, `refuse_if_stopped` calls `load_state` (`state.py:493-494`), which does the same.
- A bad file raises `JSONDecodeError`, which is a `ValueError`. `KNOWN_ERRORS` (`iterplan.py:61-71`) has no `ValueError`.
- `not_built` catches only `KNOWN_ERRORS` (`iterplan.py:335`), so the skip fails with a traceback. For `prepare qa` and `check qa`, `_main` catches only `UsageError` and `KNOWN_ERRORS` (`iterplan.py:404-407`), so the call also ends in a traceback and not in one of the listed codes.
- This is a corner case, and the same pattern already appears in line 9 for `facts.json`.

## Notes (N)

- **Line 7: "takes the group and other permission bits off the run folder and everything in it".** `state.tighten` (`state.py:91-106`) skips symlinks, so it does not change them. No condition a reader acts on changes.
- **Line 9: "`intake --run` adds it".** `ensure_unbuilt_lines` (`intake.py:643-646`) adds every missing unbuilt-wave line, wave 12's as well as wave 8's. The text names only wave 8. Wording only.

## What I compared and found equal (shortened)

- Line 7, `build handoffs` and `check handoffs`: both go to `not_built` (`iterplan.py:383-384`, `320-338`), the wave 8 line, the append rules (`state.py:618-619`), the skip of a missing, other-session, no-lock or stopped run, no record log line and no receipt.
- Line 8, `prepare qa` and `check qa`: `qa.TARGET_WAVE`, `review_targets_unbuilt`, the not-built return before any config or state read, the order of the five checks against `_main` (`iterplan.py:387-403`), the one record line and receipt of an accepted call with no wave, and `-h` and `--help` (exit 0 inside `parse_args`, before the `--run` check, with no `ITERPLAN` line, no record line and no receipt), and `--run` with no value giving `E-ITER-USAGE`, exit 2, the only stop code, the codes and exit values against `error-codes.json`.
- Line 9: `ends_8`, `record_stub`, `ensure_unbuilt_lines` last, every step before it ends the call, a branch role wait returned and not raised; a `facts.json` not valid JSON, a `rulings.tsv` not valid UTF-8 or not openable, and a `config.lock.json` with `--amend` that is not valid JSON or is missing, are not caught (trace, no `E-ITER` code); a damaged `rulings.tsv` table gives `E-ITER-USAGE`, exit 1.
- Line 10: `PLAN.md` and `overview/`, `_files_under`, `.tmp-` skipped, `_fenced_body` rules, nothing writes `handoff/`.
- Line 12: `escalations`, `outcome_of`, `values_for`, `status --stop` early return.
- Line 11, the manual-story part: `brief.py:240`.

## Not verified

- Line 10, "when this wave is built, its files are covered the same way" (a future version).
- `lib/workers.py` and `worker --take-over` (only the call sites and the `lock_skip` branch were read; the text does not mention them).
- `rulings.py`, `render.py`, `keys.py`, `review.py`, `planrecord.py` (reached only through grep hits).
- Whether every story of a real run produces at least one row in the write plan beyond the closed and moved cases seen in `writeplan.build`.
- `SKILL.md` (not read, as instructed).
