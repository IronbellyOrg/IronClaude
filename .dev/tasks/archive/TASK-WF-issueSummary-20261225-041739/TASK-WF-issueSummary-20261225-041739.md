---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-041739
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Make `asks decide build` return the existing run folder of a question (issue 1646)

Source: ./source.md
Goal: A second `superclaude asks decide build <ask id>` before `route` has recorded a result prints the run folder the first build made and creates no new folder; a run folder of that question that is damaged or half-written is refused with its path; a build after a recorded result is refused `already_decided` exactly as today.

## Constraints

- Product code changes only in `src/superclaude/cli/asks/decide_commands.py` (the body of `build_command`, lines 257-324, plus one small helper beside `_read_json`). Tests change only in `tests/asks/test_decision_decide_commands.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155), because that row would otherwise say something false.
- No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its nine tokens, and no new refusal token is added. A run folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text that names the folder and the reason.
- No change to `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` or any other skill, agent or command file (coordinator direction of 2026-12-25: keep the change to `decide_commands.py` and its tests, because pull request 1761 rewrites `watch.md`). Its line 31 already tells the coordinator to reuse the printed folder and not to build again. What this plan adds for the caller is in the command's own output: `reused` and `result_present`. A returned folder that already holds a result is routed, and the Decide skill refuses to write over an existing result file, so a finished run is not run again. Telling a still-running helper from an abandoned one is not decided here: a wording change in `watch.md` that makes the coordinator act on `reused` is left as follow-up work and is named in the pull request.
- A limit on the number of Decide runs in one coordinator wake is separate work and is left out: the issue comment that proposes it chooses no number, and the choice belongs to the owner.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved result files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder, and never follows a symbolic link: an entry that is a link, or is not a folder, is refused.
- Overlap, as of 2026-12-25 when this plan was made: pull request 1761 (issue 1685) is open and not merged, and it changes `decide_commands.py`, `tests/asks/test_decision_decide_commands.py` and `docs/reference/decision-ledger.md`; the change for issue 1758 is being built and has no merged pull request. Neither is in `origin/integration` at `46dd933c7`. Before the commit, `origin/integration` is merged into the branch and `tests/asks` is run; when either change has merged by then, `tests/sweep` is run as well.
- While building, run only the affected test file. The full test run happens once, right before the commit, outside this plan.

## Phase 1: Show the fault with a failing test

## Task 1: Add the failing-first regression test for a repeated build

Add one test function, `test_a_second_build_before_route_returns_the_first_run_folder`, to `tests/asks/test_decision_decide_commands.py`, placed after `test_build_never_follows_an_existing_run_folder` (line 371). It uses the module's existing helpers (`seeded`, `dispatch_ask`, `classified`, `build`, `ask_id`) and its pinned clock (`monkeypatch.setattr(dcm, "utc_now", ...)`).

The test seeds one ask, builds it once, then moves the pinned clock forward by two seconds and builds again with the same `--out-root`. It asserts that the second call exits 0, that its `run_dir` and `request` equal the first call's, that `request.json` holds the same bytes as before, and that the out-root holds exactly one run folder. It then builds a third time without moving the clock (the same-second case) and asserts the same folder again with exit 0.

Change no product code in this task. Run only this test and save the output to `./artifacts/t1-red.log`.

Covers: REQ-1646001

Acceptance criteria:
- `tests/asks/test_decision_decide_commands.py` holds the new test and no other test of the file is changed.
- `./artifacts/t1-red.log` shows the new test failing on unchanged product code because the second build before `route` printed a different run folder (a second folder exists), which is the test that fails before the fix.
- The test makes no Decide run and no model call.

## Phase 2: Return the existing run folder

## Task 2: Make `build` find, check and return the run folder of the question

Depends on: Task 1

Change `build_command` in `src/superclaude/cli/asks/decide_commands.py` (lines 257-324). Keep the order of today's checks unchanged up to and including `_worktree_path(row)`: `depth_not_ready`, then `dd.build_refusal(...)` (which still refuses `already_decided` after a recorded result), then the worktree check. After the out-root is chosen and before a new folder is made, look for earlier run folders of the same question and depth:

- A candidate is an entry directly under the out-root whose name is a UTC stamp of the form `make_run_id` writes (`dd.make_run_id`, `decision_decide.py:209-211`: eight digits, `T`, six digits, `Z`) followed by `-<ledger code>-<depth>` for this ask's code and the wanted depth. Other names are ignored, so folders of other questions and other depths are never read.
- No candidate: make the new folder and write `request.json` exactly as today.
- Exactly one candidate that is a real folder (not a symbolic link) and whose `request.json`, read with the existing `_read_json` (lines 155-171, which refuses links and non-regular files), equals the request `dd.build_request` gives today for this ask with that folder's name as `run_id` and that folder's resolved path as `output_dir`: return it. The output keeps the keys of a fresh build (`status: built`, `run_dir`, `worktree`, `request`) and adds `reused: true` and `result_present` (true when the folder already holds a `result.json`), so the caller can route a finished result without starting Decide again. Nothing is written.
- Any other case is refused with exit 2, the existing token `run_dir_exists` and a `detail` that names the folder path and the reason: the entry is a link or not a folder, `request.json` is missing or not readable JSON (a half-written folder), the request differs from the one this ask gives today (another question, another checkout, a changed question text, a wrong `run_id` or `output_dir`), or more than one candidate exists. Nothing is written and no new folder is made.

Hold an exclusive lock for the scan, the folder creation and the request write, with the existing `locked` helper of `src/superclaude/cli/engine/state.py` (lines 32-62) on a `build.lock` file in the out-root, so two builds cannot both find no folder and make one each; `_finish` (lines 214-237) already reports `LockTimeout` as `lock_timeout`. Take the lock only after every refusal that must write nothing has passed, so a refused build still leaves no out-root behind. Keep the existing `FileExistsError` refusal for the new-folder path.

Update the docstring of `build_command` (the CLI help text) to say that an existing run folder of the question is returned and when `run_dir_exists` is given.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t2-green.log`.

Covers: REQ-1646001, REQ-1646003

Acceptance criteria:
- The test of Task 1 passes: a second build before `route`, in a later second and in the same second, returns the first run folder with exit 0, `reused` true, unchanged `request.json` bytes, and the out-root holds one run folder.
- Every existing test of `tests/asks/test_decision_decide_commands.py` passes in `./artifacts/t2-green.log`, including `test_build_never_follows_an_existing_run_folder` (a planted link is still refused `run_dir_exists` and nothing is written through it), `test_one_second_holds_two_run_folders_of_two_depths`, `test_a_second_build_of_another_pipeline_is_accepted_and_of_the_same_is_not` and the three `test_as_shipped_*` tests.
- A fresh build prints the same JSON keys and values as before the change.
- `git diff --stat` for this task names only `src/superclaude/cli/asks/decide_commands.py`; `decision_decide.py` and `watch.md` are unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:283

## Phase 3: Report damaged folders and keep the refusal after a result

## Task 3: Add tests for damaged run folders, a waiting result and the refusal after `route`

Depends on: Task 2

Add tests to `tests/asks/test_decision_decide_commands.py`, next to the test of Task 1, with the module's existing helpers (`build`, `build_at`, `route_at`, `write_result`, `result_at`, `as_shipped`):

- One parametrized test for a run folder of the question that must be reported, not reused. Each case builds once, damages the folder, moves the pinned clock forward and builds again. The cases: `request.json` removed (a half-written folder); `request.json` cut to half its bytes; `request.json` whose `origin.ask_id` names another ask; `request.json` whose `output_dir` names another folder; the folder replaced by a symbolic link to a folder elsewhere; a second intact folder of the same question and depth with another stamp. Each case asserts exit 2, reason `run_dir_exists`, a `detail` that names the folder, that no new folder was made, and that the bytes of every file already present are unchanged.
- One test that a folder holding a `result.json` that was never routed is returned with `result_present` true and `reused` true, and that the following `route` records one `decided` line from that saved result.
- One test that a folder of another question and a folder of another depth in the same out-root do not stop a fresh build of this question.
- One test with the shipped switches (`as_shipped(monkeypatch)`): build, build again in a later second (same folder, config `v0`), write a saved `v0` result, `route`, then build again and get exit 2 with reason `already_decided`.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t3-tests.log`.

Covers: REQ-1646002, REQ-1646003

Acceptance criteria:
- Each damaged or half-written case is reported with exit 2 and `run_dir_exists`, is not reused, and leaves the old files byte-identical with no new folder.
- With the shipped single-model setting, a build after `route` recorded a result is still refused `already_decided`, as before this change.
- A saved, unrouted result is found through the returned folder and routed once; the test starts no Decide run and calls no model.
- `./artifacts/t3-tests.log` shows the whole file passing, and `git diff --stat` for this task names only `tests/asks/test_decision_decide_commands.py`.

## Phase 4: Make the reference say what the command does

## Task 4: Correct the `build` row of the decision-ledger reference

Depends on: Task 2

Edit only the `build` row of the subcommand table in `docs/reference/decision-ledger.md` (line 155). Today it says the request is written "in a new run folder" and that "the folder must not exist yet". Reword it to say: when the question already has a run folder of that depth under the out-root and no recorded result, `build` returns that folder (with `reused` and `result_present` in its output) and writes nothing; a folder that is a link, half-written, built for another question or one of several is refused `run_dir_exists` with the folder named in `detail`; a planted link is never followed. Keep the row's other sentences and its last cell (the refusal list) as they are. Add one sentence that a limit on the number of runs per coordinator wake is not part of this command.

Run `uv run pytest tests/asks/test_decision_decide_docs.py -q` and save the output to `./artifacts/t4-docs.log`.

Acceptance criteria:
- The `build` row of `docs/reference/decision-ledger.md` describes the reuse, the two added output keys and the `run_dir_exists` cases, and matches the behaviour of `build_command` after Task 2.
- `tests/asks/test_decision_decide_docs.py` passes in `./artifacts/t4-docs.log` (the nine build refusals, the route tokens and the reserved words are still named in the section).
- `git diff --stat` for this task names only `docs/reference/decision-ledger.md`.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decide_commands.py:257
