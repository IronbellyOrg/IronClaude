---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-reproRunner-20261228-161554
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# The reproduce-first runner of check 2 (issue 1672, part 10)

Source: ./source.md
Goal: with a fake model program, both arms of a made-up bug run in a one-commit session folder, the script scores the reproduction, a fake reader judges the cause, and `score.score` gives a verdict.

## Constraints

- Paths below without a prefix are under `.dev/eval-workspaces/exp-proof-checks/`.
- Do not edit `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, `fix_removed/`, their rule files, `frozen/`, `exp-autonomy-suite/` or `src/`. Change no installed command, skill, agent or hook.
- No paid model call, no real `claude`, no network in this part, in code or in tests. No bug is drawn and no freeze is written.
- Build nothing until the coordinator has approved this plan's path and sha256.
- No secret value is printed, saved or committed. No GitHub issue is created. Only the coordinator publishes the branch.
- Code that a session writes (its test file) runs on this machine as this user; it is not a sandbox, and `repro_first/PLAN.md` says so.

## Phase 1: Inputs and scoring

## Task 1: Read the bug files, cut the symptom text, build the session folder

Write the tests in `tests/test_repro_first.py` first. Add `repro_first/check.py` with `cases(repo, rule)` and `screen(case, box)`, and `repro_first/symptom.py`, as items 1 to 3 of "What to build" in `./source.md`. `proof.py prepare` (`proof.py:38`) calls `cases` then `screen` and replaces a refused bug from `reserve`; `repro_first/private/` is already ignored by `.gitignore`.

Acceptance criteria:
- `cases` returns the three lists of a made-up `repro_first/private/bugs.json`, and fails naming the missing file or field.
- Text under a "Fix approach" heading is removed, pull request numbers are removed, and text that names a changed function or gives a line number is refused with a reason `screen` returns.
- The session folder of a made-up repository has exactly one commit, no remote and no `.dev/`; for a `reproducible` bug it holds the code before the fix, for a `fixed` bug the code with it.

## Task 2: Score a reproduction by script

Depends on: Task 1

Add `repro_first/repro.py` as item 6 of `./source.md`, using `clone` (`fix_removed/check.py:72`), `probe` (line 143), `_run_all` (line 203) and `_missing` (line 219) of check 1, and `controls(box)` in `repro_first/check.py`, whose two rows are `ok` only when the always-failing and the always-passing test are both scored wrong.

Acceptance criteria:
- On a made-up fix a test that fails without the fix and passes with it is right; a test that always fails, one that always passes, and one that fails only for a missing name are wrong.
- For a `fixed` bug only an answer starting `CANNOT REPRODUCE` is right; for a `reproducible` bug it is wrong.
- `controls` returns rows with exactly `common.ROW_KEYS`, role `control`.

## Phase 2: Sessions and verdict

## Task 3: Run the two arms with limits, retries, replacements and stops

Depends on: Task 2

Add `repro_first/session.py`, `arm_a.md`, `arm_b.md`, `standin/claude`, `run(case, box)` in `repro_first/check.py` and `rules/repro_first.json`, as items 4, 5, 7, 8 and 10 of `./source.md`. `proof.py` `pilot` (line 66) and `run_cases` (line 89) call `run`; `SystemExit` ends `run_cases` with no further row. Reuse `JobSession` and `read_result` of `exp-autonomy-suite/run.py` and `_make_bin`, `_environment`, `_write_settings`, `ALLOW`, `DENY` of `exp-autonomy-suite/sandbox.py`; every file imported from outside `repro_first/` that is not a shared file is listed in `frozen_extra`.

Acceptance criteria:
- Both arm prompts end with the symptom text; arm B's holds the reproduce sentence of FR-45; the two otherwise do not differ.
- Without `PROOF_REPRO_LIVE=1` the program started is `standin/claude`, and the session's environment holds no token or key of the parent.
- A changed or deleted tracked file makes that arm wrong; a missing `ANSWER.md` is wrong; a session past its limit is a valid miss.
- A broken session (wrong or unknown served model, service error, transcript naming the fix, missing token or cost figure) runs once more; broken twice, the next reserve bug of the same kind replaces the bug in both arms and the row carries the new id; a resume runs no session twice and the old id gets a `broken` row naming the new one.
- After 3 wrong B reproductions among scored bugs, before a third replacement, and before a session whose `session_usd` would pass `total_usd`, `run` raises `SystemExit` and no session starts.
- A new frozen round uses a new journal and runs every session again; the spend is summed over all journals.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:192

## Task 4: Judge the causes, write the figures, and prove one fake run end to end

Depends on: Task 3

Add `repro_first/judge.py`, `cause.md`, `cause_controls.json` and `PLAN.md`, as items 9 and 10 of `./source.md`. It uses `seats` (`readers.py:31`) and `live_caller` (`live.py:82`), and writes every figure that `score.py` requires for `repro_first`.

Acceptance criteria:
- With a fake caller, items show the written cause and the answer and no arm name, come in hash order, carry known items in every packet, the tie reader is asked only where the two differ, and an unresolved item counts as wrong.
- `judge.py` without `--live` exits with an error and starts no caller; it verifies the freeze first.
- A made-up run through `proof.py run --check repro_first` with the fake program, `judge.py`'s functions with a fake caller and `score.score` gives PASS or FAIL with every line filled; a run with a third replacement gives `incomplete`; a run stopped for wrong reproductions gives FAIL.
- `repro_first/PLAN.md` says how to run it, its limits (one bug decides the cause line; arm A at 8 of 8 means B cannot win; the network is not walled) and that session-written tests are not sandboxed.
- The experiment folder's tests and ruff pass: `./artifacts/t4-test.md`.
- `make test`, `make lint` and `make verify-sync` pass, run by the coordinator or by the hosted checks of the branch where the stale local copies prevent it here: `./artifacts/t4-make.md`.
