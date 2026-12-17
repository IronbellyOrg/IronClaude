sha256 of the file the reader was given: 870697e73fbf1f4f1950d1382f0771701025605ef05ef0bca34452a302be7207
reader prompt: ./artifacts/reader-prompts/handoffs-read-3.md

**Disagreements (A and O)**

I found none. Every sentence that names a value, order, count, exit code, wave, error code or file matched the code. The two places where the text is thinner than the code are listed as N notes below.

**Notes (N)**

N1. Line 9: "The run must be one this session holds and is not stopped."
- `iterplan.py:562-563` calls `state.open_run` and then `state.hold`.
- `open_run` (`state.py:109-116`) also refuses a folder with no `state.json` (`E-ITER-RUN-NOT-FOUND`, exit 2) before the lock is looked at.
- The text never names this first step. Nobody can hold a run that does not exist, so it changes nothing a reader would do.

N2. Line 9: "holds the one line `wave 8 not built in this version`".
- `has_unbuilt_line` (`state.py:618-619`) is true for one or more exact whole-line matches.
- `ends_8` (`state.py:842-843`) only tests that. The word "one" is loose, but no condition changes.

N3. Lines 9 and 7: the text speaks only of the wave 8 line.
- `record_stub` (`intake.py:602-616`) and `ensure_unbuilt_lines` (`intake.py:643-646`) write or add the lines for every unbuilt wave, which are 8 and 12 (`vocabulary.json:299-302`).
- The text never says wave 8 is the only line added, so it is not wrong.

**What held (compared and equal)**

Line 7, the two not-built verbs
- `build handoffs` and `check handoffs` are not registered. They appear only in `ALL_VERBS` (`iterplan.py:93-94`) and `NOT_BUILT_WAVE` (`iterplan.py:111-112`, wave 8).
- They go through `not_built` (`iterplan.py:320-338`). It prints `ITERPLAN <verb> not-built message=...` and returns 2.
- They bypass `_finish` (`iterplan.py:281-306`), so they add no record log line and no receipt.
- The only write is `state.append_record` of `wave 8 not built in this version`.
  - It happens only if `--run` is given and `open_run` and `hold` succeed.
  - It happens only if `has_unbuilt_line` is false.
- `hold` (`state.py:179-192`) raises for a run with no lock, a lock held by another session, or a stopped run. `not_built` catches all of these (`KNOWN_ERRORS`, `iterplan.py:335-336`). So the verb is skipped with no error and no line, as the text says.
- `open_run` calls `tighten` (`state.py:91-116`). It removes only the group and other bits, skips links, and keeps the owner bits. This matches the parenthetical. `tighten` runs before `hold`, and the text says so ("as every call that opens a run does").

Line 8, `prepare qa` and `check qa` with `--target handoffs`
- Both are registered with wave None and no `writes`, so there is no overwrite check.
- `_prepare_qa` (`iterplan.py:1872-1880`) and `_check_qa` (`iterplan.py:2010-2016`) return `Result("not-built", 2, ...)` before `ctx.config()` and before any file work.
  - The message comes from `qa.unbuilt_message` (`qa.py:55-59`) and `review_targets_unbuilt` (`vocabulary.json:373-376`).
  - For `handoffs` it is `unbuilt_wave_line` with n=8.
- The order of refusals in `_main` (`iterplan.py:387-403`) matches the text:
  1. `parse_args`, then the `--run` check: `UsageError`, so `E-ITER-USAGE`, exit 2.
  2. `open_run`: `E-ITER-RUN-NOT-FOUND`, exit 2.
  3. `hold`, which checks the lock before the stop: `E-ITER-RUN-LOCKED`, exit 4. This is true whether or not the run is stopped.
  4. `refuse_if_stopped`: raises the stop's own code, exit 4.
- Refused calls leave no record line or receipt. `_finish` returns early when `run` is None or `held` is False.
- A call that is not refused:
  - It reaches `_finish`, so `_record` adds one line and `write_receipt` adds one receipt.
  - The wave is None, because the verb wave is None and the exit code is 2. The receipt status is "error".
  - The logged line is `<time> prepare qa not-built exit=2 message=...`. It is not an exact-line match, so it is never the wave 8 line.
- The only code that sets `state["stopped"]` is `check_install` (`state.py:696`), with `E-ITER-OVERWRITE-REFUSED`. A grep of all `scripts/*.py` found no other writer. `workers.end_check` raises that code and writes a STOP record line without setting `stopped`.
- Exit codes match `error-codes.json`: `E-ITER-USAGE` 2, `E-ITER-RUN-NOT-FOUND` 2, `E-ITER-RUN-LOCKED` 4, `E-ITER-OVERWRITE-REFUSED` 4.

Line 9, `ends_8` and intake
- `ends_8` is `has_unbuilt_line(run, 8)` (`state.py:842-843`).
- A new run gets the line from `write_new_run` and `record_stub` (`intake.py:602-640`, template `record.md:10-11`). This happens before any wait is returned (`iterplan.py:597-603`, `632-639`).
- For `intake --run` the steps before `ensure_unbuilt_lines` (`iterplan.py:609`) are the ones the text lists:
  - `open_run` and `hold`, including the stopped check.
  - `config.load`.
  - The hash check against `config.lock.json` (`iterplan.py:576-585`) unless `--amend`.
  - `config_diff` (`iterplan.py:586-590`), then `gather`, then `intake.amend` (`iterplan.py:606-607`), reading `facts.json` and `rulings.tsv` along the way.
- `gather` returns branch-role waits as a list instead of raising. `ensure_unbuilt_lines` runs, and only then is the wait returned. So "A branch role wait does not prevent the line: it is added before the wait is reported" holds.

Line 10, the plan hash
- `plan_inputs` (`state.py:334-368`) covers `config.lock.json`, `rulings.tsv`, `keys.tsv`, `apply-plan.tsv`, `cards/`, `plan/`, and every file under `handoff/` by its fenced body.
- `_files_under` (`state.py:250-258`) returns [] for a missing or empty `handoff/`. It skips names starting with `.tmp-`.
- `_fenced_body` (`state.py:238-247`) matches the text:
  - It uses a substring test on each line.
  - It starts after a `BUILT-START` line and ends before the next `BUILT-END` line, or runs to end of file.
  - A later `BUILT-START` reopens a part.
- A file with no such lines still contributes `(path, b"")`, and `hash_pairs` hashes the name.
- `plan_code` is `plan_hash[:12]`.
- No script writes under `handoff/`. A grep of `scripts/*.py` found only `state.py:361` and the config key `handoff`.
- `PLAN.md` and `overview/<person>.md` are written to the run folder at `iterplan.py:1628-1634`.

Line 11, the approval brief
- `brief.py:239-249` prints "Launch route of each story". A watcher story prints `watcher`; any other route prints `manual, claim it by hand`.

Line 12, wave 13
- `values_for` (`closeout.py:264-300`) sets `items = []` when a stop is in force, either from state or from `--stop`. Otherwise `escalations` runs.
- `escalations` appends `wave {n} is not built: ...` for each unbuilt wave that has its line (`closeout.py:250-256`).
- `outcome_of` gives "stopped" when there is a stop and "partial" when there are items (`closeout.py:260-261`).
- `status` with `--stop <code>`:
  - A wait code returns exit 5 with no block.
  - A code that does not print the block returns "stopped" with exit 2 and no block.
  - Only the remaining codes print the block with outcome "stopped" and no escalations. This matches the parenthetical.
- `result.md` has `outcome:` and `escalations:` keys.

**Not verified**

- Line 11 says "each story". `brief.py` builds routes from the apply-plan rows (`story_routes`, `brief.py:150-151`). I did not trace whether every story always has at least one row.
- Line 10 says "When this wave is built, its files are covered the same way, so the plan code then changes." This is about a future version, so there is no code to compare.
- Line 14 ("Do not write owner files...") is an instruction, not a statement the code can confirm.
- I did not run anything. Uncaught errors such as a malformed `run.lock` or `facts.json` would raise `ValueError` or `OSError`, which is outside `KNOWN_ERRORS`. I did not test those paths, and the text makes no claim about them.
- I read `brief.py`, `intake.py`, `writeplan.py` (rows only) and `templates/` beyond your list, only to check the sentences that name them. I did not read `tables.py`, `keys.py` or `review.py` closely, apart from a grep showing they hold nothing about handoffs or unbuilt waves (`review.TARGETS` is `("links", "plan")`).

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `refs/handoffs.md`, `scripts/iterplan.py`, `scripts/lib/state.py`, `qa.py`, `closeout.py`, `config.py`, `intake.py`, `brief.py`, `writeplan.py`, `data/vocabulary.json`, `data/error-codes.json`, `templates/record.md`, `templates/build/result.md`.
