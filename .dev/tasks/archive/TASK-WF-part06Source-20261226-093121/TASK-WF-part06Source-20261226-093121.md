---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part06Source-20261226-093121
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Swarm: job commands hit only their own job, honest merged report, honest readiness check (issue 1765, part 06)

Source: ./source.md
Goal: `swarm attach` and `swarm kill` reach only the tmux session of the job they name and `swarm kill` works when typed inside tmux; `merged.md` never holds the text of a reviewer that did not succeed in this run; `scripts/swarm_env_readiness.sh` says "ready" only when the command's own check `read_env()` agrees, and says what "ready" covers.

## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word. No GitHub issue is created.

## Phase 1: Job commands reach only their own job

## Task 1: Use the exact session name for lookup, attach and kill

In `src/superclaude/cli/swarm/tmux.py`. Source: Section 1, "Job control (C-0470, C-0638)" and the acceptance check "with only `swarm-job10` alive, a lookup for `job1` finds nothing and a kill for `job1` kills nothing. With both alive, killing `job1` leaves only `swarm-job10`"; Section 2, "Job control", first bullet.

The fault: tmux matches a `-t` name by its start when no session has exactly that name, so `-t swarm-job1` reaches `swarm-job10`. A leading `=` asks tmux for the exact name.

- Add a private helper `_exact_target(job_id)` next to `session_name` (lines 108 to 121). It returns `"=" + session_name(job_id)`, so it keeps the character check of `session_name`. It is not added to `__all__`.
- Use it for the three `-t` arguments: `has_session` (line 128 sets `target`, used on line 130), `attach` (line 195) and `kill` (line 213).
- `session_name` is unchanged. `launch_detached` still names the new session with `-s` and the plain name (line 169). The messages that show a session name (`attach` line 192, `launch_detached` line 167, and `kill_cmd` in `commands.py`) keep the plain name.

Write the tests first.

- `tests/swarm/test_kill_cmd.py`, recorded calls: with `shutil.which` patched to return a path and `swarm_tmux.subprocess.run` replaced by a recorder that returns exit 0, `swarm_tmux.kill("job1")` returns True and every recorded call that holds `-t` (the lookup and the kill) has the value `=swarm-job1`; `swarm_tmux.has_session("job1")` alone records `=swarm-job1` too. Fails today (the value is `swarm-job1`).
- `tests/swarm/test_kill_cmd.py`, real tmux (marked with the file's `requires_tmux`, lines 57 to 60, so it is skipped when tmux is missing): the test removes `TMUX` from the environment and points `TMUX_TMPDIR` at a new short folder made with `tempfile.mkdtemp` under the system temporary folder (a socket path has a length limit, so not `tmp_path`), and in its cleanup ends that private server and removes the folder. It starts `job10` with `swarm_tmux.launch_detached("job10", ["sleep", "60"])`. Then: `has_session("job1")` is False, `kill("job1")` returns False, and `list_swarm_sessions()` is still `["swarm-job10"]`. Then it starts `job1` the same way, calls `kill("job1")`, which returns True, and `list_swarm_sessions()` is `["swarm-job10"]`. Fails today at the first step (the lookup for `job1` finds `swarm-job10`).
- `tests/swarm/test_attach_cmd.py`, recorded calls: with the same two patches, `swarm_tmux.attach("job1")` records an `attach-session` call whose `-t` value is `=swarm-job1`. Fails today.
- `tests/swarm/test_attach_cmd.py`, attach inside tmux: with `TMUX` set in the environment and `shutil.which` patched to return a path (the real `is_tmux_available` runs), `swarm attach job-x` exits 2 and the error output holds "tmux is not available". Passes today and is its own case.

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t1-fail.md`, which names the attach-inside-tmux case as passing and says whether the real-tmux case ran or was skipped) and pass after it (`./artifacts/t1-pass.md`, which says the same about the real-tmux case).
- After the change these files pass: `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_attach_cmd.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_non_claude_caller.py`, `tests/swarm/test_contract_surface.py`, `tests/swarm/test_tmux_fallback.py` (the callers of `has_session` and the other users of the tmux module).
- In `src/superclaude/cli/swarm/tmux.py` every `-t` argument comes from `_exact_target`, and the `-s` argument of `launch_detached` is still the plain name.
- A job id with a forbidden character is still refused with the same `ValueError` text by lookup, attach and kill (`test_kill_rejects_tmux_illegal_job_id` and `test_attach_rejects_tmux_illegal_job_id` pass unchanged).
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/tmux.py:124

## Task 2: Let `swarm kill` run inside tmux

Depends on: Task 1

In `src/superclaude/cli/swarm/commands.py`. Source: Section 1, "In `kill_cmd` ... the \"tmux available\" check is deleted; a missing tmux is still reported with exit 2. Launch and attach keep the check", the acceptance check "`swarm kill` works with the `TMUX` variable set", the risk "`swarm kill` typed inside the job's own tmux session can end itself before it writes the final state (a known limit, stated in the help text)" and "Test that pins the old behaviour and must change"; Section 2, "Job control", second to fifth bullets.

- In `kill_cmd` (line 4454) delete the block on lines 4488 to 4495 (`if not swarm_tmux.is_tmux_available(): ...`). Killing a session does not nest sessions, so being inside tmux is no reason to refuse. A missing tmux program is still reported: `swarm_tmux.kill` raises `TmuxUnavailableError("tmux is not installed; cannot kill swarm session")` (`tmux.py` line 209) and the handler on lines 4497 to 4502 turns it into exit 2 with that text.
- The comment on line 4500 ("Race: tmux disappeared between is_tmux_available() and kill()") is replaced by one that says tmux is not installed.
- The docstring of `kill_cmd`: the exit-code entry for 2 (lines 4469 to 4472) no longer names "already nested inside a tmux session". The docstring is the help text of the command, and it gains the known limit in plain words: typed inside the job's own tmux session, the command can be ended together with that session before it writes the final state with `--output`; run it from another terminal.
- The comment block above the command: line 4345 no longer says "nested tmux session".
- `attach_cmd` (check on line 4280) and `_launch_detached_run` (check on line 1469) are not touched.

Write the tests first, in `tests/swarm/test_kill_cmd.py`.

- Kill inside tmux: with `TMUX` set in the environment, `shutil.which` patched to return a path and `swarm_tmux.kill` patched to record its call and return True, `swarm kill job-in` exits 0, the recorded call is `["job-in"]`, and `is_tmux_available` is not patched. Fails today (exit 2).
- The test that pins the old behaviour, `test_kill_tmux_unavailable_exits_usage` (lines 104 to 110): it no longer patches `is_tmux_available`; it patches `shutil.which` to return `None` and expects exit 2 and "tmux is not installed" on the error output. Fails today (the message is "tmux is not available").
- Help text: `swarm kill --help` exits 0 and its output, with runs of white space joined to one space, names the known limit (the words "own tmux session") and no longer holds "nested". Fails today.
- The four patches of `is_tmux_available` that no longer have any effect are removed: lines 121, 139, 155 (in the helper `_patch_tmux_killed`) and 305; the docstring of `test_kill_handles_tmux_unavailable_race` (line 304), which names the availability check, is reworded to match. No assertion of those tests changes.

Acceptance criteria:
- The new and changed tests fail before the change (`./artifacts/t2-fail.md`) and pass after it (`./artifacts/t2-pass.md`).
- After the change these files pass: `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_attach_cmd.py` (attach still refuses inside tmux: `test_attach_tmux_unavailable_exits_usage` and the attach-inside-tmux case of Task 1), `tests/swarm/test_tmux_detached.py` and `tests/swarm/test_tmux_fallback.py` (launch keeps its check).
- `kill_cmd` holds no call of `is_tmux_available`; `commands.py` still calls it on the launch path and the attach path (two calls remain).
- With no tmux program, `swarm kill` exits 2 and prints "tmux is not installed; cannot kill swarm session".
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:4454

## Phase 2: The merged report holds only this run's successful text

## Task 3: Hand the merge an empty path for a reviewer that did not succeed

In `src/superclaude/cli/swarm/reduce.py`. Source: Section 1, "Merged report (C-0468)" and the acceptance check "after a run in a reused folder where one reviewer times out, `merged.md` has that reviewer's heading and none of the old text; the result file still holds the original path"; Section 2, "Merged report".

The fault: in a reused output folder the file a reviewer wrote in an older run is still on disk. When that reviewer fails in this run, its `final_path` still names the old file, and the merge copies the old text into `merged.md`.

- In `_reducer_normalize_merge` (lines 247 to 265) the list handed to the merge function (line 265) holds, for each worker whose `status` is not `success`, a copy made with `dataclasses.replace(worker, final_path="")`, and the worker itself for a successful one. The order is unchanged. The objects in the caller's list are not changed, so the result file, which is built from the caller's list (`output_files=list(worker_results)`, line 709), still holds the original path.
- `mechanical_merge` (`src/superclaude/cli/swarm/merge.py` lines 50 to 57) already prints the heading and an empty body for an empty path; it is not changed. The rule applies to an injected merge function as well as the default one.
- One line of comment says why: a failed worker's file may be from an older run.
- A stated effect, not a fault: a worker with status `parse_error` can have text written in this run; that text leaves `merged.md` and stays in the worker's own file. This matches the count, which treats that worker as failed.

Write the tests first, in `tests/swarm/test_reduce.py`, with real files under `tmp_path` and the default merge (no injected function) through `reduce_wave3(..., mode="normalize+merge", output_dir=tmp_path)`.

- Reused folder: workers 0 and 2 have status `success` and files that hold "fresh-0" and "fresh-2"; worker 1 has status `timeout` and its `final_path` names a file that holds "OLD-REVIEW-TEXT". `merged.md` has three lines that start `## From`, holds "fresh-0" and "fresh-2", and does not hold "OLD-REVIEW-TEXT". The returned result has the original path as `output_files[1].final_path`, and the text of `return-contract.yaml` holds that path. Fails today (the old text is in `merged.md`).
- The same with status `parse_error` and with status `proxy_error` for worker 1 (one parametrized test with the case above).
- Injected merge function: with the file's `_capturing_merge` (line 89), the list the function receives holds an empty `final_path` for the worker that did not succeed and the unchanged path for the others, in slot order, and after the call the caller's worker object still has its original `final_path`. Fails today.

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t3-fail.md`) and pass after it (`./artifacts/t3-pass.md`).
- After the change these pass: `tests/swarm/test_reduce.py`, `tests/swarm/test_amalgamation_modes.py`, `tests/swarm/test_resume_regenerates_merge.py`, `tests/swarm/test_merge_mechanical_only.py`, `tests/swarm/test_merge_no_transforms.py`, `tests/swarm/test_merge_loc_ceiling.py`, and `tests/cli/reflect` (the reflect command calls `reduce_wave3` with `mode="normalize+merge"`, `src/superclaude/cli/reflect/ensemble.py` line 405).
- `git diff --stat -- src/superclaude/cli/swarm/merge.py` is empty, and no code of this task deletes or rewrites a worker's file.
- A run in which every worker succeeded gives a `merged.md` equal, byte for byte, to the one the code before the change gives (`test_normalize_merge_invokes_merge_and_writes_merged_file`, `tests/swarm/test_reduce.py` line 206, and `tests/swarm/test_merge_mechanical_only.py` pass unchanged).

## Phase 3: The readiness script uses the command's own check

## Task 4: Replace the script's own reading of the variables by one call to `read_env()`

In `scripts/swarm_env_readiness.sh`. Source: Section 1, "Readiness script (C-1152)" and the acceptance check "with only skipped models set, blank credentials, or slots holding only white space, it exits 1 and does not print \"environment ready\". Its verdict equals that of `read_env()` for the same environment. It never prints the key"; Section 2, "Readiness script".

The fault: the script counts model slots by its own rule (lines 126 to 142). The command skips some models (`without_skipped_models`, `src/superclaude/cli/swarm/transports/openai_compat.py` lines 201 to 203), the script does not, so the script says "ready" for an environment in which the command refuses to start.

- Lines 103 to 148 (section 7 of the script) are replaced by one Python call that imports `read_env` and `TransportEnvError` from `superclaude.cli.swarm.transports.openai_compat` and calls `read_env()` with no argument (it reads the process environment). It is started the way `check_dep` (lines 76 to 90) starts Python: `uv run python` first when `uv` is on the path, then the plain interpreter `$python_bin` when the first way could not import the package.
- The three outcomes, each reported through the script's `ok` and `bad` helpers so the counts and the exit code at lines 150 to 163 stay as they are: `read_env()` returns, and the script reports the number of usable models (`len` of its `models`); `read_env()` raises `TransportEnvError`, and the script reports the text of that error (it holds variable names only) as a failure; the package cannot be imported by either way of starting Python, and the script reports a failure that says the environment contract could not be checked because the `superclaude` package could not be imported.
- The Python call prints only the count or the error text. It never prints the address or the key. The script never echoes `T2ProxyKey`.
- The summary says what "ready" covers: the line after "environment ready for swarm run." states that it covers the default variable names (`T2ProxyUrl`, `T2ProxyKey`, `T2Model01` to `T2Model09`) and the environment's model slots only, and that a lens or a job that names other variables or its own models is not checked.
- The two constants that only the removed code used (`T2_MODEL_MAX_SLOTS` and `T2_MODEL_ENV_PREFIX`, lines 38 to 40) are removed, and the header comment (item 7 on lines 14 to 15 and the sentence on lines 17 to 20) says the check is the command's own `read_env()`.
- The script keeps `set -euo pipefail`; the exit status of the Python call is read in an `if` or with `|| rc=$?`, so a failing call does not end the script before the summary.

Write the tests first, in `tests/swarm/test_t2_env_contract.py`. Each test runs the script with `bash` in a clean environment (`env` holds only the listed variables and a `PATH` whose first entry is a temporary folder). That folder holds a stand-in `uv` and a stand-in `python3`, both small shell scripts that start the test's own Python (`sys.executable`): the stand-in `uv` answers `--version` and passes the arguments after `run python` on. The key is a made-up marker value in every case except blank credentials, whose key holds only spaces (review finding F1).

- Skipped models only (`T2ProxyUrl`, the key and `T2Model01=glm-5.4`): exit 1, "environment ready" not printed. Fails today (the script says ready).
- Sparse slots (slot 1 white space, slot 3 a model, slot 5 a skipped model, slot 7 a model): exit 0 and the output reports 2 usable models. Fails today (it reports 3).
- Enough models (three plain model names): exit 0, "environment ready" printed, and the sentence that says what "ready" covers is printed. Fails today (the sentence is not there).
- Blank credentials (the key holds only spaces): exit 1 and the output names `T2ProxyKey`. Passes today and is its own case.
- Slots that hold only white space: exit 1. Passes today and is its own case.
- Missing address: exit 1 and the output names `T2ProxyUrl`. Passes today and is its own case.
- Each of the six environment cases above also asserts that the script exits 0 exactly when `read_env(env)` returns without raising and, except blank credentials, that the marker value of the key appears neither in the standard output nor in the error output; neither check is a separate test (review finding F1).
- Package cannot be imported: with stand-ins that start Python with `-S` (no installed packages are loaded), the script exits 1, does not print "environment ready", the output says the environment contract could not be checked, and the marker value appears in neither output (review finding F1). Fails today (the script never imports the package).

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t4-fail.md`, which names the three cases that pass today) and pass after it (`./artifacts/t4-pass.md`).
- After the change `tests/swarm/test_t2_env_contract.py` passes, and `bash -n scripts/swarm_env_readiness.sh` exits 0.
- The script holds no loop over model slots and no reading of `T2Model0` variables of its own; `grep -n -E 'T2Model0|resolved_slots' scripts/swarm_env_readiness.sh` shows only comment or message lines.
- No test of this task uses a real key or calls a model; the script makes no network call.
- Start state: none, reads no runtime id at start: scripts/swarm_env_readiness.sh:103

## Phase 4: Documents and notes

## Task 5: Correct the listed document lines

Depends on: Task 4

Source: Section 1, "Document lines to correct"; Section 2, "Document lines". Each passage is read at its current line number before it is edited, and is edited only when this plan's code change makes it wrong.

- `docs/swarm/command-reference.md` lines 251 to 252 (exit line of `swarm kill`; the source lists 248 to 249): "nested tmux" is removed from the reasons for exit 2, and one sentence states the known limit of Task 2 (typed inside the job's own tmux session the command can end before it writes the final state).
- `docs/swarm/command-reference.md` line 270 (the `merged.md` row of the artifact table; the source lists line 267, which is now the `manifest.json` row): the row gains that a worker that did not succeed keeps its heading with no text. The `manifest.json` row on line 267 is not changed; `./artifacts/pr-notes.md` records this reading of the source's line number.
- `docs/swarm/operator-runbook.md` lines 254 to 255 (exit codes of kill): "nested tmux" is removed.
- `docs/swarm/env-readiness.md` lines 154 to 157 (the source lists 155 to 156): the sentence that the script "mirrors this contract" is replaced by one that says the script calls `read_env()` itself, so its verdict is the command's own, and that "ready" covers the default variable names and the environment's model slots only.
- The attach lines (`docs/swarm/command-reference.md` lines 231 to 234, `docs/swarm/operator-runbook.md` line 282) stay as they are: attach still refuses inside tmux.

Acceptance criteria:
- `git diff --stat -- docs/swarm` shows only `command-reference.md`, `operator-runbook.md` and `env-readiness.md`, and the diff touches only the four passages above.
- After the edit no line about `swarm kill` under `docs/swarm` gives "nested tmux" as a reason for exit 2 (`grep -n -i 'nested' docs/swarm/*.md` shows only the attach and launch lines: `command-reference.md` attach, `operator-runbook.md` attach, `runbook.md` line 189, `user-guide.md` line 540).
- The test that follows the user guide passes: `tests/swarm/test_e2e_user_guide.py`.

## Task 6: Write the pull request notes, and check the ledger and the long records

Depends on: Task 5

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Section 1, "Risks"; Section 2, "Standing limits for this part".

`./artifacts/pr-notes.md` holds:

- What is not proven: attach with the exact name form is checked only through recorded calls and needs one check by hand against a real tmux session; whether the real-tmux test of Task 1 ran or was skipped on the building machine.
- The stated effects: the text of a `parse_error` reviewer leaves `merged.md` but stays in its own file; old files in a reused folder are not deleted; `merge.py` is not changed; `swarm kill` typed inside the job's own tmux session can end before it writes the final state.
- Every existing test changed, by file and test name, with the reason: `test_kill_tmux_unavailable_exits_usage` (the check it patched is deleted) and the four removed patches of `is_tmux_available` in `tests/swarm/test_kill_cmd.py`.
- The reading of the source's document line numbers (Task 5), and the follow-up list: each passage under `docs/swarm`, or in the script's companion document, that is wrong but outside the listed lines, found with `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` and read one by one. One is known at planning time: `docs/swarm/env-readiness.md` lines 134 to 135 quote the error text without its last words "(GLM slots are not used)"; this was wrong before this change and is not edited.
- The index of the failing and passing evidence files of Tasks 1 to 4.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py`. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- `./artifacts/raw-records.md` exists, and no file it lists is staged.
