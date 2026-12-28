---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-reproRunner-20261228-163211
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# The reproduce-first runner of check 2 (issue 1672, part 10)

Source: ./source.md
Goal: with a fake model program, both arms of a made-up bug run in their own one-commit folders, a script scores the reproduction, a fake reader judges the cause, and `score.score` gives a verdict.

## Constraints

- Paths below without a prefix are under `.dev/eval-workspaces/exp-proof-checks/`. "What to build" items and "D" decisions are sections of `./source.md`; a D decision overrules an item where they differ.
- Do not edit `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, `fix_removed/`, their rule files, `frozen/`, `exp-autonomy-suite/` or `src/`. Change no installed command, skill, agent or hook.
- No paid model call, no real `claude`, no network in this part, in code or in tests. No bug is drawn and no freeze is written.
- Build nothing until the coordinator has approved this plan's path and sha256.
- No secret value is printed, saved or committed. No GitHub issue is created. Only the coordinator publishes the branch.
- A test file written by a session runs on this machine as this user; this is not a sandbox and `repro_first/PLAN.md` says so.

## Phase 1: Inputs and scoring

## Task 1: Read and screen the bugs, cut the symptom text, build the session folder

Write the tests in `tests/test_repro_first.py` first. Add `repro_first/check.py` with `cases(repo, rule)` and `screen(case, box)`, and `repro_first/symptom.py`: items 1 to 3 of "What to build", with D4 (first commit), D7 (empty and cause headings) and D8 (`cases` screens and swaps by kind, so the frozen `prepare` at `proof.py:38` replaces nothing).

Acceptance criteria:
- `cases` returns the three lists from a made-up `repro_first/private/bugs.json`, fails naming a missing file or field, and with a refused bug keeps 8 `reproducible` and 2 `fixed` scored and a `reproducible` pilot.
- `cases` writes the refused bug ids and reasons to `repro_first/refused.json` (M3).
- Text under a "Fix approach" or a cause heading and pull request numbers are removed; a body that is empty after the cut, or a text that names a changed function or gives a line number, is refused with a reason that `screen` returns; a title with an emptied body is tested (F4).
- A made-up session folder has exactly one commit made with every file, no remote and no `.dev/`; a `reproducible` bug has the code before the fix, a `fixed` bug the code with it.

## Task 2: Score a reproduction by script

Depends on: Task 1

Add `repro_first/repro.py` (item 6, D2, D6), using `clone` (`fix_removed/check.py:72`), `probe` (line 143), `_run_all` (line 203) and `_missing` (line 219) of check 1, and `controls(box)` in `repro_first/check.py`.

Acceptance criteria:
- On a made-up fix, a test that fails without the fix and passes with it is right; one that always fails, one that always passes, one that fails only for a missing name, one that hangs and one that exits the process are wrong, none of them a broken row; a linked test file is wrong.
- For a `fixed` bug only an answer starting `CANNOT REPRODUCE`, in any case, is right; for a `reproducible` bug it is wrong.
- `controls` returns rows with exactly `common.ROW_KEYS`, role `control`, `ok` only when the always-failing and the always-passing test are both scored wrong.

## Phase 2: Sessions and verdict

## Task 3: One session: folder, environment, prompts, limits, broken rules, saved outputs

Depends on: Task 2

Add `repro_first/session.py`, `repro_first/arm_a.md`, `repro_first/arm_b.md`, the executable `repro_first/standin/claude` and `rules/repro_first.json`: items 4, 5 and 10 with D1, D2, D3, D4, D5, D11 and D13. Reuse `JobSession` (`exp-autonomy-suite/run.py:186`, with `build_command` overridden), `read_result` (line 283), and `_make_bin`, `_environment`, `_write_settings`, `ALLOW`, `DENY` of `exp-autonomy-suite/sandbox.py`, with that folder appended to the end of `sys.path`.

Acceptance criteria:
- `python` and `pytest` run with the session environment import `superclaude` from the session folder, and the environment holds no token or key of the parent in a fake run.
- Arm B's prompt is arm A's plus one paragraph naming the reproduce sentence, `test_repro.py` and `CANNOT REPRODUCE`; both name `ANSWER.md` and end with the symptom text.
- A second session sees nothing of the first; a committed, ignored-file, changed or deleted tracked edit is caught; a missing `ANSWER.md` is wrong; the process group is killed after each session; on SIGTERM or an interrupt the runner kills the session's process group and stops the proxy, with a test (M2).
- Exit code 124, a result record with subtype `error_max_turns` and an error result whose subtype contains `max_budget` (M1) are limits and are not broken; a wrong or missing served model, a service error, a transcript naming the fix, `pull/<pr>` or the host checkout, and missing figures without a limit are broken. Paths under `<repository root>/.venv` are ignored in the host checkout match, every other path under the checkout still marks broken, and fake transcripts test both cases (F1, overrules D1's matching).
- Saved outputs hold no planted gateway value and no linked file. In the saved `test_repro.py` only the exact gateway token values are replaced, tested with a reproduction holding a made-up password assignment; everything sent to readers keeps full redaction (F6, overrules D3 for the test file).
- With a stubbed proxy the live path starts and stops slot 3, passes its address to the session and reads the served models from the log, with no real `claude` and no network.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:192

## Task 4: Run a bug: arm order, retries, replacements, journal, money and stops

Depends on: Task 3

Add `run(case, box)` to `repro_first/check.py`: items 5, 7 and 8 with D9, D10 and D12. `proof.py` `pilot` (line 66) and `run_cases` (line 89) call it; `run_cases` catches `Exception` but not `SystemExit`, and `write_row` (`common.py:131`) refuses a second `ok` row for a case and freeze.

Acceptance criteria:
- B runs for every bug, A only for a `reproducible` one, the first arm alternates by place in `scored`, and the pilot runs both, B first.
- A broken session runs once more; broken twice, a screened, unused reserve bug of the same kind replaces the bug in both arms; a replacement of a replacement maps the original id to the final id; a resume finishes it and pays for no finished session twice; `run` returns the new bug's row when the results file has no `ok` row for it in this round, else the old id's `broken` row, tested with a kill after the last session and before the row is written (F2, overrules the wording of D9 and item 7).
- A `started` line counts `session_usd` until a cost replaces it, a leftover one is one broken attempt, and no session starts when the spend over all journals plus `session_usd` would pass `total_usd`.
- After 3 wrong B reproductions (a limit hit, tracked edit or missing `ANSWER.md` included, N1) among scored bugs and before a third replacement, `run` raises `SystemExit` with no new session.
- A new frozen round uses a new journal; fake mode against the real experiment folder raises `SystemExit`; a journal mixing fake and live is refused.

## Task 5: Judge the causes, write the figures, prove one fake run end to end

Depends on: Task 4

Add `repro_first/judge.py`, `repro_first/cause.md`, `repro_first/cause_controls.json` and `repro_first/PLAN.md`: items 9 and 10 with D14 and "Smaller points". It uses `seats` (`readers.py:31`) and `live_caller` (`live.py:82`) and writes every figure `score.py` needs for `repro_first`.

Acceptance criteria:
- A limit hit, a changed or deleted tracked file and a missing `ANSWER.md` count as wrong for that arm in `correct_repro_b` and in both root-cause counts, whatever the readers say (F3); for arm B they also count in `wrong_repro_b` (N1).
- With a fake caller, items show the written cause and the saved answer and no arm name, in hash order, with known items in every packet; the tie reader is asked only where the two differ; a rejected reply is sent once more, then to the stand-in, and unread counts as wrong. A raised reader call is saved and counted as a rejected reply; once the replies file exists, the figures file is written in a `finally` block with unread items counted as wrong; a caller that raises tests both (F5, adds to D14).
- No call is made past `calls_max` or `usd_max` over all replies files, when the round's replies file exists, without `--live`, or before the freeze verifies.
- A made-up run through `proof.py run --check repro_first` with the fake program in a temporary folder, the judge functions with a fake caller and `score.score` gives PASS or FAIL with every line filled; a third replacement gives `incomplete`; a run stopped for wrong reproductions gives FAIL.
- The figures hold the file and function match per arm, and the loaded repository files of that run are all in `frozen_extra`, the shared files or `repro_first/`.
- `repro_first/PLAN.md` says how to run it and its limits: one bug decides the cause line, arm A at 8 of 8 means B cannot win, the network is not walled, readers can guess the arm from the answer, session tests are not sandboxed, a partly read round still gives a verdict and more unread items in arm A than in arm B can wrongly favour B (N2); `judge.py` prints the unread count per arm (N2).
- The experiment folder's tests and ruff pass: `./artifacts/t5-test.md`.
- `make test`, `make lint` and `make verify-sync` pass, run by the coordinator or by the hosted checks of the branch where stale local copies prevent it here: `./artifacts/t5-make.md`.
