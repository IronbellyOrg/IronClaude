sha256 of the file the reader was given: 656de1bc55619c3b28b02f3e2af5c57243a11ea947488393bf2a0dbe4a98908d
reader prompt: ./artifacts/reader-prompts/final-handoffs-read-2.md

(The "what held" list is shortened; disagreements, notes and not-verified are verbatim.)

**Result:** I found no place where the text states a wrong value, order, count, exit code, wave, error code or file. I found two small omissions that no reader would act on.

## Disagreements (A and O)

None that change a condition a reader would act on.

## Notes (N)

1. **O, low.** The text says: "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2, but only with a `--run` this session holds that is not stopped. Any other call is refused, and the checks run in this order."
   - This reads as the whole rule, but `-h` and `--help` are a third outcome.
   - `build_parser` (`iterplan.py:245-261`) creates the parser with `add_help=True`. The `_Parser` class (`iterplan.py:176-180`) overrides only `error()`.
   - A `--help` call therefore prints argparse help and exits 0 before `--run` is looked at. It is neither refused nor a not-built call.
   - No one would act on it, since `-h` is not a way to run the verb.

2. **N.** The text says: "Plan files stay in the run folder (`PLAN.md` and `overview/`)."
   - The parenthetical names two of the three places `build map` writes. The third is `plan/map.json` (`iterplan.py:1648`).
   - `plan/` and `cards/` are what the plan hash covers (`state.py:358-360`). `PLAN.md` and `overview/` are not part of it.
   - The text does not claim hash coverage for them, so only the list is short.

## What held (shortened)

Bullet 7 (both verbs go to `not_built`, print the not-built line, exit 2, the line appended only with `--run`, a run that opens and is held, and no line present; `hold` refusals swallowed; no log line and no receipt; `tighten`); bullet 8 (the order of checks: usage, run not found, lock before stop, the stop code, then the not-built result; the wave 8 message; no record line and no receipt on any refusal; one record line and one receipt with no wave on a call that gets through, never the wave 8 line; the only stop code; the exit codes); bullet 9 (`ends_8`, `record_stub`, `ensure_unbuilt_lines` after every step the text names, the byte comparison with an absent `config.lock.json`, `--amend` with no `config.lock.json` giving an error with no `E-ITER` code, branch role waits and the line written first); bullet 10 (`plan_inputs`, `_files_under`, `.tmp-` files, the fenced body rules, a hand-placed file changing the plan code, nothing writes `handoff/`); bullet 11 (the approval brief launch routes); bullet 12 (`values_for`, `escalations`, the divert of wait and no-block codes).

## Not verified

- **Last sentence of bullet 10 and line 14:** "When this wave is built, its files are covered the same way, so the plan code then changes" and "do not call the generators of a later version". Both are about future code.
- **Line 3:** "so that the wave table, the end check and the result block stay complete" is a purpose statement. The reader did not check it against the wave table in `SKILL.md`.
- **Bullet 11, "each story":** `story_routes` takes its keys from the apply-plan rows (`brief.py:150-151`). The reader did not read `writeplan.py` to confirm every story has at least one row.
- **Corrupt `run.lock` or `state.json`:** in `not_built`, only `KNOWN_ERRORS` are swallowed, so a corrupt file would raise a `ValueError`. The reader did not check whether any `KNOWN_ERRORS` class subclasses `ValueError`, so it did not report it.
- **`worker --take-over`:** the reader read it (`iterplan.py:837-848`). It skips the lock check but still refuses a stopped run. The text does not mention it, and it does not change any claim above.

## Not read

`.dev/`, `tests/`, design and planning documents. The reader also skipped the bodies of `rulings.py`, `render.py`, `tables.py`, `keys.py`, `review.py`, `planrecord.py` and `workers.py`, apart from grep hits.
