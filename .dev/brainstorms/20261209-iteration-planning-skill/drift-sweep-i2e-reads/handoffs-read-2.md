sha256 of the file the reader was given: 5a01157c7faf3eba15fa933a8a9b2438a5ccc1e7e6fd7c5dc90f72142f776fd4
reader prompt: ./artifacts/reader-prompts/handoffs-read-2.md

**Verdict: no A defects, two O defects, one N. I found nothing in `handoffs.md` that states something the code contradicts.** I read the whole `not_built`, `_main`, `_finish`, `_intake`, `_prepare_qa`, `_check_qa` and `_status` functions, all of `state.py` and `closeout.py`, and both JSON data files. I also read parts of `intake.py` and `qa.py`, and checked `brief.py` and `tables.py` by search.

## Disagreements

**O1. Line 12, "Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped and the call has no `--stop <code>`"**
- Marked COMPLETE-CLAIMING, because it reads as the whole condition.
- The sentence is produced only when `record.md` holds the line `wave 8 not built in this version`.
  - `closeout.py:250-255` builds it from `unbuilt_waves(run)`.
  - `closeout.py:102-103` keeps only waves where `state.has_unbuilt_line(run, w)` is true.
  - `state.py:618-619` is an exact line match against `record.md`.
- Without that line, no "wave 8 is not built" sentence is listed.
- A "wave 8 has not ended" sentence does not appear either. `closeout.py:227` skips any wave in `state.UNBUILT_WAVES` ([8, 12], `vocabulary.json:299-302`).
- The text states only "not stopped" and "no `--stop`", so a reader would not know the line must be present.

**O2. Line 9, "`intake --run` adds it to an older run's when all of these hold: ... and the reads of the intake pass"**
- Marked COMPLETE-CLAIMING, because it says "all of these".
- The line is added at `iterplan.py:609`, after several steps that can stop the call, and the stop is caught at `iterplan.py:610`. Some of these steps are not covered by "the team file loads" or "the reads of the intake pass".
- `iterplan.py:592` calls `intake.load_rulings(existing)`.
  - It reads `rulings.tsv` through `tables.read` (`intake.py:708-710`).
  - `tables.read` raises `TablesError` for a bad header, a wrong column count or an empty file (`tables.py:63-82`).
  - `TablesError` is in `KNOWN_ERRORS` (`iterplan.py:61-71`), so a damaged `rulings.tsv` ends the call before the line is added.
- `iterplan.py:565-566` parses the run's `facts.json`, and `iterplan.py:607` runs `intake.amend`, which also writes a `config-change` ruling per changed key (`intake.py:691-701`).
- The `facts.json` parse is not in the caught list when the JSON is bad, so that case would end the call differently.

## Notes (N)

- **N1. Line 7, "opening the run only takes the group and other permission bits off the run folder".**
  - `state.tighten` (`state.py:91-106`) does this to every folder and file under the run folder, not only the folder itself.
  - It changes no step a reader would take.

## What held (compared and found equal)

- **Line 7, the two verbs.**
  - `build handoffs` and `check handoffs` are in `ALL_VERBS` (`iterplan.py:93-94`) and not registered, so `_main` calls `not_built` (`iterplan.py:382-384`).
  - They print `not-built` and return 2 (`iterplan.py:337-338`).
  - `NOT_BUILT_WAVE` maps both to wave 8 (`iterplan.py:110-112`).
  - The message is `wave 8 not built in this version` (`vocabulary.json:303`).
- **Line 7, the append.**
  - The verb appends only when `--run` is given, `open_run` and `hold` succeed, and `has_unbuilt_line` is false (`iterplan.py:330-334`).
  - `hold` is a lock check plus `refuse_if_stopped` (`state.py:179-192`). A missing run, another session's lock, no lock and a stopped run all raise `StateError`.
  - `StateError` is in `KNOWN_ERRORS` and is swallowed (`iterplan.py:335-336`), so no error and no line.
  - These verbs have no `Verb` entry, so `_finish` never runs (`iterplan.py:418`). That means no record log line and no receipt.
- **Line 8, the order of checks.**
  - `parse_args` errors become `E-ITER-USAGE` (`iterplan.py:176-180`, `404-405`).
  - A missing `--run` is also `E-ITER-USAGE` (`iterplan.py:391-392`).
  - Then `open_run` gives `E-ITER-RUN-NOT-FOUND` for no folder or no `state.json` (`state.py:109-112`).
  - Then `hold` gives `E-ITER-RUN-LOCKED` for another session's lock or no lock, before the stop check (`state.py:181-192`).
  - Then a stopped run gives the stop's own code with exit 4 (`state.py:716-723`).
  - Exit codes match `error-codes.json`: `E-ITER-USAGE` 2, `E-ITER-RUN-NOT-FOUND` 2, `E-ITER-RUN-LOCKED` 4.
  - All four refusal paths leave `held` false, so there is no record line and no receipt.
- **Line 8, the not-built path.**
  - Both verbs return `Result("not-built", 2, ...)` before reading the team file (`iterplan.py:1876-1879`, `2013-2016`).
  - `qa.unbuilt_message("handoffs")` gives the wave 8 line (`qa.py:55-59`).
  - `_finish` adds one record line and one receipt. The wave is None because the exit is 2, and `verb.wave` is None (`iterplan.py:291`).
  - The record line is `<time> prepare qa not-built exit=2 message="..."`, which is not the wave 8 line, so `has_unbuilt_line` stays false.
- **"E-ITER-OVERWRITE-REFUSED is the only stop code this version sets".**
  - The only assignment to `state["stopped"]` is in `state.check_install` (`state.py:696-701`).
  - A search for the string `"stopped"` across `scripts/` found no other setter.
- **Line 9, intake.**
  - `ends_8` is `has_unbuilt_line(run, 8)` (`state.py:842-843`).
  - `write_new_run` writes the lines through `record_stub` (`intake.py:604`, `625-640`).
  - In `intake --run`, `hold` covers "holds and is not stopped" (`iterplan.py:562-563`).
  - A changed team file without `--amend` raises `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`), and `--amend` runs `config_diff` and `amend` (`iterplan.py:586-607`).
  - `ensure_unbuilt_lines` runs at `iterplan.py:609`, before the wait result is built at `iterplan.py:631-639`, so "added before the wait is reported" holds.
- **Line 10, the plan hash.**
  - `plan_inputs` covers every file under `handoff/` except names starting `.tmp-` (`state.py:250-258`, `361-367`).
  - `_fenced_body` has the stated start and end behaviour (`state.py:238-247`):
    - It keeps lines after a `BUILT-START` line.
    - It stops at a `BUILT-END` line.
    - It runs to the end of the file when no `BUILT-END` follows.
    - A later `BUILT-START` reopens a part.
  - A file with no such lines still adds `(path, b"")`.
  - A missing or empty `handoff/` adds nothing.
  - `plan_code` is `plan_hash[:12]` (`state.py:375-376`).
  - No script writes under `handoff/`. A search for "handoff" found only config checks and `brief.py:246` ("no handoff folder exists in this version").
  - `PLAN.md` and `overview/` are written into the run folder by `build map` (`iterplan.py:1628-1634`).
- **Line 11, the approval brief.**
  - It lists each story's launch route, `watcher` or `manual, claim it by hand` (`brief.py:239-249`).
- **Line 12, the stopped case.**
  - `stop_of` returns the forced `--stop` code or the stored stop (`closeout.py:132-136`).
  - `values_for` gives no escalations when there is a stop (`closeout.py:280`).
  - `outcome_of` gives `stopped` or `partial` as described (`closeout.py:260-261`).
  - The sentence text starts `wave {n} is not built` (`closeout.py:253`, `vocabulary.json:304`).
  - `status` does not call `hold`, since it is registered with `needs_run=False` (`iterplan.py:2551`).

## Not verified or not read

- I did not read `workers.py`, `review.py`, `keys.py` or `config.py` in full. `config.py` was only searched and its `load` read. I took `KNOWN_ERRORS` membership from `iterplan.py:61-71`.
- I did not check whether a corrupt `run.lock` or `state.json` (a `ValueError` that `not_built` does not catch) makes line 7's "skipped with no error" untrue. I did not report it as a disagreement.
- Line 10's last sentence, "When this wave is built, its files are covered the same way, so the plan code then changes", is about a future version. I could not check it against code.
- I did not check `--target refresh`. The text does not mention it, though `qa.py:58` handles it with an "R" line.

Files compared (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`): `refs/handoffs.md`, `scripts/iterplan.py`, `scripts/lib/state.py`, `scripts/lib/closeout.py`, `scripts/lib/qa.py`, `scripts/lib/intake.py`, `scripts/lib/brief.py`, `scripts/lib/tables.py`, `data/vocabulary.json`, `data/error-codes.json`.
