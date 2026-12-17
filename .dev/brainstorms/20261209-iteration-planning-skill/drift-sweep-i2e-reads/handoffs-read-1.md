sha256 of the file the reader was given: 03986f082c8d3bce7715a46fe0cf08eea6ce62aaf44d9328c5b1114abc3b8cfe
reader prompt: ./artifacts/reader-prompts/handoffs-read-1.md

I found no A-grade disagreements (the text stating something wrong) and one O-grade omission, which is minor. I also found one N-grade wording point.

## Disagreements (A and O)

**O1 (omission, low impact): the "partial" statement reads as the whole rule.**
- Text, line 12: "Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation)."
- Code: `closeout.py:132-136`, `closeout.py:279-280` and `closeout.py:260-261`. `stop_of` returns a forced stop code before it looks at `state.json`, so `status --stop <code>` marks the outcome stopped. In that case `items = []`, and `outcome_of` gives `stopped` with no escalations. `iterplan.py:2528` and `iterplan.py:2533` pass `a.stop` through to `values_for`.
- What is wrong: the text ties `stopped` to the run being stopped. A run that `state.json` does not mark stopped also reports `stopped` with no escalation sentence when `--stop` is passed. The parenthesis reads as the complete set of stopped cases, so this is COMPLETE-CLAIMING. The text never mentions the `--stop` case.

## Notes (N)

**N1:** Line 8 lists "no `--run`" among "An argument the parser refuses". The parser does not refuse a missing `--run` (`iterplan.py:247-251`, no `required`). The driver raises `UsageError("--run <run dir> is required")` after parsing (`iterplan.py:390-392`). The code, exit code and order are the same: both give E-ITER-USAGE, exit 2, before any run is opened. Nothing a reader would act on changes.

## What held

All of these were compared against the code and agree.

- **Unbuilt verbs and wave 8 line (line 7):**
  - `build handoffs` and `check handoffs` are in `ALL_VERBS` but have no registration. They go to `not_built` (`iterplan.py:383-384`), which prints `not-built` with the message and returns 2 (`iterplan.py:337-338`).
  - The wave is 8 for both verbs (`iterplan.py:110-112`). The message is `wave 8 not built in this version` (`vocabulary.json:303`).
- **Run opening and appending the line (line 7):**
  - The `--run` is only opened when it is given and the wave is not None. `open_run` tightens the permissions (`state.py:91-116`).
  - `hold` checks the lock and then refuses a stopped run (`state.py:179-192`). The line is appended only when `has_unbuilt_line` is false, and that check compares whole lines (`state.py:618-619`).
  - A missing run, another session's lock, no lock and a stopped run all raise `StateError`, which `KNOWN_ERRORS` catches and skips silently (`iterplan.py:335-336`).
- **No record line or receipt from the not-built verbs (line 7):** `not_built` never calls `_finish`, so there is no record log line and no receipt.
- **`prepare qa` and `check qa` with `--target handoffs` (line 8):**
  - `unbuilt_message("handoffs")` returns the wave 8 line (`qa.py:55-59`).
  - Both verbs return `Result("not-built", 2, ...)` before anything else is read, and `check qa` does this before `ctx.config()` (`iterplan.py:1876-1879`, `2013-2016`).
  - The parser runs first and can raise E-ITER-USAGE (`iterplan.py:388`). Then `open_run` raises E-ITER-RUN-NOT-FOUND, exit 2, for a missing folder or missing `state.json` (`state.py:109-112`; `error-codes.json:11-15`). Then `hold` raises E-ITER-RUN-LOCKED, exit 4, for no lock or another session, before it checks for a stop (`state.py:179-192`; `error-codes.json:102-107`). Then `refuse_if_stopped` raises the stored stop code with exit 4 (`state.py:716-723`). The order and exit codes in the text match.
- **Calls that are refused (line 8):** `held` is false when any of these checks raises, so `_finish` returns without writing (`iterplan.py:281-288`).
- **Calls that are not refused (line 8):**
  - `_finish` writes one `_record` line and one receipt (`iterplan.py:290-306`).
  - The wave is None for exit 2 (`iterplan.py:291`), and `verb.wave` is None for these two verbs.
  - The record line is `<time> <verb> not-built exit=2 message=...`. It is not an exact line equal to the wave 8 line, so `has_unbuilt_line` does not count it. "Never the wave 8 line" is correct.
- **Only stop code (line 8):** `state.check_install` (`state.py:687-705`) is the only place that sets `state["stopped"]`, and its code is `E-ITER-OVERWRITE-REFUSED`. The other raise of that code (`workers.py:531`) does not set a stop.
- **When the wave ends (line 9):**
  - `ends_8` is `has_unbuilt_line(run, 8)` (`state.py:842-843`).
  - A new run gets the line from the `unbuilt_lines` placeholder in the `record.md` template (`intake.py:602-616`, `write_new_run` at `625-640`, `templates/record.md:11`).
  - For `intake --run`, the code does `open_run` and `hold` (so held and not stopped), then `config.load`, then the config-changed refusal unless `--amend` is given. After that it runs `amend` (which can refuse), `gather`, `write_facts` and `ensure_unbuilt_lines` (`iterplan.py:561-609`).
  - `gather` returns waits instead of raising, and the wait is reported afterwards (`iterplan.py:631-639`). So "the line is added before the wait is reported" is correct.
- **Plan hash and `handoff/` (line 10):**
  - `plan_inputs` adds every file under `handoff/`, ordered by path, using `_fenced_body` (`state.py:361-367`).
  - `_files_under` skips files whose name starts with `.tmp-`, and a missing `handoff/` gives an empty list (`state.py:250-258`).
  - `_fenced_body` is correct for a START to the next END, to end of file when no END follows, and for a later START reopening a part (`state.py:238-247`).
  - A file with no fence lines contributes an empty body but its path still goes into `hash_pairs`. `plan_code` is `plan_hash[:12]` (`state.py:375-376`).
  - My search of the scripts for `handoff` found no code that writes into a run's `handoff/`.
- **`PLAN.md` and `overview/` (line 10):** these are written into the run folder by wave 7 (`iterplan.py:1628-1634`).
- **Approval brief (line 11):** it lists each story's route, and any non-`watcher` story reads `manual, claim it by hand` (`brief.py:239-249`).
- **Wave 13 wording (line 12):**
  - Each unbuilt wave with its line present adds the sentence `wave {n} is not built: ...` (`closeout.py:250-256`), and the template gives `outcome: {{OUTCOME}}`.
  - `outcome_of` gives `partial` when there are items and no stop (`closeout.py:260-261`).
  - A stop in `state.json` gives `stopped` with no escalations (`closeout.py:278-280`).

## Not verified

- The last sentence of line 10, "When this wave is built, its files are covered the same way, so the plan code then changes," is about a future build. Code cannot confirm it.
- "No verb of this version makes one" rests only on a text search for `handoff` in `scripts/`. I did not trace every writer, so a path built dynamically would not show up in that search.
- I read `workers.py` only near the install check and the stop. I did not read `tables.py`, `keys.py`, `review.py` or `config.py` in full. A search found no sentence of the text that depends on them beyond the handoff config keys (`config.py:244-279`, `464-475`), which the text does not mention.
- A malformed `run.lock` (a JSON error in `lock_holder`) is not caught by `KNOWN_ERRORS`. The text does not cover it, and I did not trace it.
- `--help` (argparse exit 0) is not covered by the text. I did not trace it.

Files read (absolute paths):
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`

Skipped or only searched: `workers.py` (partly read), `config.py`, `review.py`, `tables.py` and `keys.py` (searched only).
