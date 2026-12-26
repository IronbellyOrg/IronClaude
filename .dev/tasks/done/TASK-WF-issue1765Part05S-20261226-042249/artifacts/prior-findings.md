review: 2 of 4

## In plain words

Background: this re-checks the repaired build plan for part 05 of issue 1765 (`superclaude swarm run` must end with a failure code when a run failed or was only partly done). Review 1 found one blocking fault: the plan's third task expected some tests to fail that the first task already makes pass.
What each answer does: No answer needed.
Risks: the blocking fault is repaired. One small leftover remains: the command that saves test evidence still uses the old plan's name. Everything was checked by reading; no test was run.

## Evidence block

BEFORE (baseline)

```
< slug: TASK-WF-issue1765Part05S-20261226-031152
< In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 items 1 and 2; Reference 2 section D5, design decision items 1 to 3; finding C-0467.
< - The new tests fail before the change (`./artifacts/t1-fail.md`, which names the 3-of-3 case as passing) and pass after it (`./artifacts/t1-pass.md`).
< - After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_tmux_fallback.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_bare_review_parity.py`.
< ## Task 3: The failed-start endings print the line, and a reused folder describes the current attempt only
< In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 2 and the acceptance check "The error line never names a result file that this attempt did not write"; Reference 2 section D5, design decision item 3 and the failing-first rows for `test_commands_run.py` (reused folder) and `test_done_sentinel.py` (order).
< - `tests/swarm/test_commands_run.py`, reused folder: the folder already holds a result file and a `done.json` of an older job (another `job_id`, status `success`). A new run there that ends success, partial or failed exits 0, 3 or 1; for 3 and 1 the error line names the result file in that folder and that file's `job_id` is the new job; for 0 there is no `status=` line; `done.json` afterwards holds the new run's status. The partial and failed cases fail today (exit 0); the success case passes today and is its own case.
< - `tests/swarm/test_done_sentinel.py`, order: for a partial run and a failed run (patched dispatch), the result file is written first, then the `terminal` state, then `done.json`, and the exit code is 3 or 1. The order is recorded by wrapping `emit_contract`, `_write_swarm_state` and `emit_done_sentinel`. The order part holds today; the test fails today on the exit code.
< - The new tests fail before the change (`./artifacts/t3-fail.md`, which names the reused-folder success case as passing) and pass after it (`./artifacts/t3-pass.md`).
```

AFTER (candidate)

```
> slug: TASK-WF-issue1765Part05S-20261226-041617
> In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 items 1 and 2; Reference 2 section D5, design decision items 1 to 3; finding C-0467; the failing-first rows for `test_commands_run.py` (reused folder) and `test_done_sentinel.py` (order) (review finding F1).
> - `tests/swarm/test_commands_run.py`, reused folder: the folder already holds a result file and a `done.json` of an older job (another `job_id`, status `success`). A new run there that ends success, partial or failed exits 0, 3 or 1; for 3 and 1 the error line names the result file in that folder and that file's `job_id` is the new job; for 0 there is no `status=` line; `done.json` afterwards holds the new run's status. The partial and failed cases fail today (exit 0); the success case passes today and is its own case. (review finding F1)
> - `tests/swarm/test_done_sentinel.py`, order: for a partial run and a failed run (patched dispatch), the result file is written first, then the `terminal` state, then `done.json`, and the exit code is 3 or 1. The order is recorded by wrapping `emit_contract`, `_write_swarm_state` and `emit_done_sentinel`. The order part holds today; the test fails today on the exit code. (review finding F1)
> - The new tests fail before the change (`./artifacts/t1-fail.md`, which names the 3-of-3 case and the reused-folder success case (review finding F1) as passing) and pass after it (`./artifacts/t1-pass.md`).
> - After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_tmux_fallback.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_bare_review_parity.py`, `tests/swarm/test_done_sentinel.py` (review finding F1).
> ## Task 3: The failed-start endings print the line
> In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 2 and the acceptance check "The error line never names a result file that this attempt did not write"; Reference 2 section D5, design decision item 3.
> - The new tests fail before the change (`./artifacts/t3-fail.md`) and pass after it (`./artifacts/t3-pass.md`).
```

## Prior blocking finding

**F1 (Task 3 said its reused-folder and order tests fail before its change, but Task 1 already makes them pass): resolved.**

- Both tests now sit in Task 1 (plan lines 50 and 51) and are written and run before Task 1's change.
- The failures described can happen then. Today every dispatched run ends with exit 0 (`src/superclaude/cli/swarm/commands.py:2594`), so the partial and failed cases fail on the exit code and on the missing error line.
- The reused-folder success case does pass today: the older `done.json` is removed (`commands.py:2147-2157`) and a new one is written (`commands.py:871-877`). Task 1's fail log names that case as passing (plan line 65).
- The order part does hold today. The result file is written inside the step that builds the result (`src/superclaude/cli/swarm/reduce.py:720`, called at `commands.py:2556`), then the final state, then `done.json` (`commands.py:870-877`).
- Task 1's pass list now includes `tests/swarm/test_done_sentinel.py` (plan line 66). The measurement in `source.md` lines 174 to 183 lists no failure in that file when the success exits follow the status table, so the list can be met.
- Task 3 still has a test that fails before its change (plan line 106). The two failed-start endings do not go through the new exit helper after Tasks 1 and 2, so they print no error line until Task 3. Its fail log (line 109) and pass list (line 110) fit. Keeping `test_commands_run.py` in that list only re-runs a file Task 1 changed.
- No line of the plan still points to the moved tests in Task 3. The requirement that the error line never names a result file this attempt did not write is still tested for dispatched runs by the reused-folder test, now in Task 1.

## New findings

**N1. Note. origin=unchanged, made stale by the changed line `slug: TASK-WF-issue1765Part05S-20261226-041617` (plan line 6).** Plan line 24 still passes `--owner TASK-WF-issue1765Part05S-20261226-031152` to the evidence command, which is the archived plan's name. That value only names the folder under `.dev/evidence/`, ignored by git, where the raw test output is kept (`src/superclaude/cli/evidence/spool.py:3`, `src/superclaude/cli/evidence/cli.py:301`). The command still runs and the summaries still land under `./artifacts/`, so only that folder's name is wrong. The fix is to use the new plan's name.

### Follow-up candidates

- N1 (note, above).

## What I covered

- I read the diff file, the revised plan in full, the review 1 report and `source.md`.
- I read the code and tests the changed lines depend on: `commands.py` lines 815 to 947, 2030 to 2199 and 2440 to 2594; `tests/swarm/test_done_sentinel.py` lines 225 to 503; `tests/swarm/test_commands_run.py` lines 146 to 177 and 940 to 1069.
- Self-check: a text search found all 9 quoted BEFORE lines in the baseline and all 9 quoted AFTER lines in the candidate.
- Task 1's opening sentence names only `test_commands_run.py` as the place for the tests, but the moved order bullet names its own file, so nothing would be built wrongly. This is not a finding.
- Not done: no test or command was run, the diff and file hashes were not recomputed, and the Medium findings and notes of review 1 were not rechecked.
- I also tried to send this report to the team lead as a message. The launch-level guard hook refused it, so the report exists only in this reply.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-issue1765Part05S-20261226-031152", "anchor2": "slug: TASK-WF-issue1765Part05S-20261226-041617", "refs": [], "claim": "The evidence command still names the archived plan as owner, so the git-ignored raw test output is filed under the old plan's name."}
```
