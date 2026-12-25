---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-regenSource-20261225-060608
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Make `asks decide build` return the untouched run folder of a question and report every other one (issue 1646)

Source: ./source.md
Goal: A second `superclaude asks decide build <ask id>` before `route` has recorded a result prints the run folder the first build made and creates no new folder, when that folder is intact: either no helper has touched it (it holds only `request.json`) or it holds a readable result. Every other run folder of that question (damaged, half-written, started and not finished, a link, one of several) is refused with its path and with what the person does next. A build after a recorded result is refused `already_decided` exactly as today. With a result already present the coordinator starts no helper.

## Constraints

- Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.

## Phase 1: Show the fault with a failing test

## Task 1: Add the failing-first regression test for a repeated build

Add one test function, `test_a_second_build_before_route_returns_the_first_run_folder`, to `tests/asks/test_decision_decide_commands.py`, placed after `test_build_never_follows_an_existing_run_folder` (line 440). It uses the module's helpers (`seeded`, `dispatch_ask`, `classified`, `build`) and overrides the pinned clock with `monkeypatch.setattr(dcm, "utc_now", ...)`.

The test seeds one ask and builds it once. It then moves the pinned clock forward by two seconds and builds again with the same out-root. It asserts that the second call exits 0, that its `run_dir` and `request` equal the first call's, that `request.json` holds the same bytes as before, and that the out-root holds exactly one entry whose name ends in `-q-000001-standard`. It then sets the pinned clock back to the first build's time (the same-second case, review finding M1) and builds a third time, asserting the same folder and exit 0 again. After the folder assertions, the second and third calls also assert `reused` true and `result_present` false (review finding M1). The test does not count all entries of the out-root.

Change no product code in this task. Run only this test and save the output to `./artifacts/t1-red.log`.

Covers: REQ-1646001

Acceptance criteria:
- `tests/asks/test_decision_decide_commands.py` holds the new test and no other test of the file is changed.
- `./artifacts/t1-red.log` shows the new test failing on unchanged product code because the second build printed a different run folder.
- The test makes no Decide run and no model call.

## Phase 2: Return the untouched folder, refuse every other one

## Task 2: Make `build` find, check and return the run folder of the question

Depends on: Task 1

Change `build_command` in `src/superclaude/cli/asks/decide_commands.py` (lines 282-335). Keep today's checks and their order up to and including `_worktree_path(row)` (line 305): `depth_not_ready`, then `dd.build_refusal(...)`, which still refuses `already_decided` after a recorded result, then the worktree check. After the out-root is chosen (line 308):

- Out-root and lock file first. When the out-root or `<out-root>/build.lock` is a symbolic link (tested with `os.path.islink`, so a dangling link counts), when the out-root exists and is not a folder, or when `build.lock` exists and is not a regular file, refuse with exit 2, `run_dir_exists` and a `detail` that names that path (review finding M3 of the second plan review). No lock is taken, no run folder and no request is written. The `detail` of each refusal in this bullet ends with the exact words `Remove or rename that path, then run build again.` (review finding M4 of the second plan review).
- Lock. Take an exclusive lock with the existing `locked` helper of `src/superclaude/cli/engine/state.py` (lines 32-62), called as `locked(Path(root) / "build.lock", "build.lock")`. The helper opens `Path(path).parent / lock_name`, so this call opens exactly `<out-root>/build.lock`, the file the link check looked at; it also creates the out-root. Hold the lock for the search, the folder creation and the request write, so two builds cannot both find no folder and make one each. `_finish` (lines 224-247) already reports `LockTimeout` as `lock_timeout`. The build takes no other lock while it holds this one.
- Search. A candidate is an entry directly under the out-root whose whole name is a UTC stamp as `dd.make_run_id` writes it (`src/superclaude/cli/asks/decision_decide.py:211-213`: eight digits, `T`, six digits, `Z`), then `-`, this row's ledger code, `-`, the wanted depth. Other names are ignored, so folders of other questions and other depths are never opened. When the row has no ledger code, the search is skipped and a new folder is made as today under the fallback name `ask`: such folders are not told apart by question, so none is reused. The ledger fold gives every row its code (`src/superclaude/cli/asks/decision_fold.py:456`), so this is a guard, and no test is added for it.
- No candidate: make the new folder and write `request.json` exactly as today (lines 309-333), inside the lock. The output of a fresh build keeps today's keys and values.
- Exactly one candidate, checked in this order. It is a real folder, not a symbolic link. Its `request.json`, read with `_read_json` (lines 165-181, which refuses links and non-regular files), equals the request `dd.build_request` gives now for this ask with the folder's name as `run_id` and the folder's resolved path as `output_dir`. Then one of two states is intact. Untouched: the folder holds `request.json` and no other entry; return it with `result_present` false. Finished: something is at `result.json`, tested with `os.path.lexists` so a link is seen without being followed, and `_read_json` returns a JSON object for it; return it with `result_present` true. The returned output has the keys of a fresh build (`status: built`, `run_dir`, `worktree`, `request`) plus `reused: true` and `result_present`. No run folder and no request is written.
- Every other case is refused with exit 2 and `run_dir_exists`: the entry is a link or not a folder; `request.json` is missing, is not readable JSON or differs from the request this ask gives now; something is at `result.json` that is a link or is not a JSON object; the folder holds another entry and no readable result (a Decide run started there and recorded no result, or something else wrote into it); or more than one candidate exists. No new folder is made and no existing file is changed.
- The `detail` of each refusal of a run folder (review finding M4 of the second plan review) names the folder path, or every candidate path when there are several, gives the reason in plain words, and ends with what the person does: check whether a Decide run is still working in the folder; when none is and nothing in it is needed, move the folder out of the out-root and run build again. The `detail` holds `run build again` exactly so, with no code marks around `build`, because Task 3 asserts that string (review finding M5 of the second plan review). A question whose folder is refused goes to the person, as `refs/watch.md` line 25 already says for every refusal.

Update the docstring of `build_command` (the CLI help text) to say when an existing run folder is returned, the two added output keys, and the cases of `run_dir_exists`.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t2-green.log`.

Covers: REQ-1646001, REQ-1646003

Acceptance criteria:
- The test of Task 1 passes: a second build before `route`, in a later second and in the same second, returns the first run folder with exit 0, `reused` true, `result_present` false and unchanged `request.json` bytes.
- Every existing test of `tests/asks/test_decision_decide_commands.py` passes in `./artifacts/t2-green.log`, including `test_build_never_follows_an_existing_run_folder` (a planted link under a run-folder name is still refused `run_dir_exists` and its target stays empty), `test_one_second_holds_two_run_folders_of_two_depths`, `test_a_second_build_of_another_pipeline_is_accepted_and_of_the_same_is_not` and the `test_as_shipped_*` tests.
- The lock call is `locked(Path(root) / "build.lock", "build.lock")` and the link check before it tests the same path, `<out-root>/build.lock`.
- The trial's folder scan `_built` (lines 1085-1095) still works with `build.lock` in the out-root: it skips an entry that has no readable `request.json`.
- `git diff --stat` for this task names only `src/superclaude/cli/asks/decide_commands.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:282

## Phase 3: Test the refusals, the finished folder and the refusal after a result

## Task 3: Add tests for folders that must be reported, for a waiting result and for the build after `route`

Depends on: Task 2

Add tests to `tests/asks/test_decision_decide_commands.py`, next to the test of Task 1, with the module's helpers (`build`, `build_at`, `route_at`, `write_result`, `result_at`, `as_shipped`, `decided_of`). Each test that builds twice moves the pinned clock forward between the builds. No test counts all entries of the out-root; "no new folder" is checked on the names that end in `-q-000001-standard`.

- One parametrized test for a run folder that must be reported, not reused. Each case builds once, changes the folder, and builds again. The cases: `request.json` removed; `request.json` cut to half its bytes; `request.json` whose `origin.ask_id` names another ask; `request.json` whose `output_dir` names another folder; the folder replaced by a symbolic link to a folder elsewhere; a second intact folder of the same question and depth under another stamp; `result.json` cut to half its bytes; `result.json` holding a JSON list; `result.json` as a symbolic link to a file that does not exist; a `run-clock.json` beside the request and no result (a run that started and did not finish); a `models.jsonl` beside the request and no result. Each case asserts exit 2, reason `run_dir_exists`, a `detail` that names the folder and holds the words `run build again`, that no new run folder of the question was made, and that the bytes of every file already present are unchanged.
- One test for the lock file: `<out-root>/build.lock` is a symbolic link to a path outside the out-root that does not exist. The build is refused `run_dir_exists`, the link's target still does not exist, and no run folder was made.
- One test for the out-root: the out-root is a symbolic link to an empty folder elsewhere. The build is refused `run_dir_exists` and that folder is still empty. This test, the lock-file test and the dangling out-root case also assert that `detail` ends with `Remove or rename that path, then run build again.` (review finding M4 of the second plan review).
- One test each for three more unusable states: the out-root is a dangling link, the out-root is a plain file, and `<out-root>/build.lock` is a folder. Each build is refused exit 2 `run_dir_exists`, the dangling link's target still does not exist, the plain file keeps its bytes and no run folder was made (review finding M3 of the second plan review).
- One test that a folder holding a saved, unrouted `result.json` is returned with `reused` true and `result_present` true, and that the following `route` on the returned folder records exactly one `decided` line.
- One test that a folder of another question and a folder of another depth in the same out-root do not stop a fresh build of this question.
- One test with the shipped switches (`as_shipped(monkeypatch)`): build, build again in a later second (same folder, config `v0`), write a saved `v0` result, `route`, then build again and get exit 2 with reason `already_decided`.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t3-tests.log`.

Covers: REQ-1646002, REQ-1646003

Acceptance criteria:
- Each case of the parametrized test, the lock-file test, the out-root test and the three unusable-state cases (review finding M3 of the second plan review) is refused with exit 2 and `run_dir_exists`, leaves the old files byte-identical and makes no new run folder; the link tests leave their targets as they were.
- With the shipped single-model setting, a build after `route` recorded a result is still refused `already_decided`, as before this change.
- A saved, unrouted result is found through the returned folder and routed once; no test starts a Decide run or calls a model.
- `./artifacts/t3-tests.log` shows the whole file passing, and `git diff --stat` for this task names only `tests/asks/test_decision_decide_commands.py`.

## Phase 4: Tell the coordinator not to start a helper on a finished folder

## Task 4: Add the result-present rule to the coordinator's Decide step and pin it

Depends on: Task 2

Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. Line 26 starts "Otherwise start one one-shot subagent (general-purpose)." Put one new bullet directly before it, word for word: "When `build` prints `result_present` true, the run folder already holds a result: start no subagent and go straight to `route` with that folder." Also change the end of the bullet that starts "Never run Decide twice" (line 34 before the new bullet is added): replace the words "reuse the run folder `build` printed and do not build again." with "run `build` again: it returns that run folder or refuses." Change nothing else in the file (review finding M2 of the second plan review).

In `tests/skills/test_coordinator_decide_step.py`, add one entry to the `PINNED` dictionary (lines 26-73), named `a present result is routed, not run again`, whose words are "start no subagent and go straight to `route` with that folder". The existing tests of the file then check that `refs/watch.md` holds it and that removing it fails the check.

Run `make sync-dev` so the development copy under `.claude/` matches (that copy is ignored by git and is never staged), then `make verify-sync`. Run `uv run pytest tests/skills/test_coordinator_decide_step.py tests/skills/test_coordinator_decide_depth.py -q` and save the output to `./artifacts/t4-watch.log`.

Acceptance criteria:
- `refs/watch.md` holds the new bullet between line 25 (run `build`; on a refusal stop) and the bullet that starts the subagent. Apart from it, only the end of the bullet that starts "Never run Decide twice" changed, and it now reads "run `build` again: it returns that run folder or refuses." (review finding M2 of the second plan review)
- `./artifacts/t4-watch.log` shows both test files passing, with the new pinned entry checked, and `make verify-sync` reports no difference.
- `git diff --stat` for this task names only `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_decide_step.py`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:26

## Phase 5: Make the reference say what the command does

## Task 5: Correct the `build` row of the decision-ledger reference

Depends on: Task 2

Edit only the `build` row of the subcommand table in `docs/reference/decision-ledger.md` (line 155). Today it says the request is written "in a new run folder" and that "The folder must not exist yet, so a planted link is never followed". Reword those two statements to say (the wrong-kind cases answer review finding M3 of the second plan review): when the question already has one run folder of that depth under the out-root and no recorded result, `build` returns it (with `reused` and `result_present` in its output) if it holds only its request or a readable result, and writes no run folder and no request; a folder that is a link, half-written, built for another question, started and not finished, holding a damaged result, or one of several is refused `run_dir_exists` with the folder and the next step named in `detail`; a link is never followed, and a linked out-root or lock file is refused the same way, as is an out-root that is not a folder or a lock file that is not a regular file; a build takes the lock file `build.lock` in the out-root. Keep the row's other sentences and its last cell as they are. Add one sentence that a limit on the number of runs per coordinator wake is not part of this command.

Run `uv run pytest tests/asks/test_decision_decide_docs.py -q` and save the output to `./artifacts/t5-docs.log`.

Acceptance criteria:
- The `build` row describes the reuse, the two added output keys, the lock file and the `run_dir_exists` cases, and matches the behaviour of `build_command` after Task 2.
- `tests/asks/test_decision_decide_docs.py` passes in `./artifacts/t5-docs.log`.
- `git diff --stat` for this task names only `docs/reference/decision-ledger.md`.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decide_commands.py:282
