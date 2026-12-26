---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan02StopGuardN-20261226-202000
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# The worker stop guard finds Orca under either program name (issue 1775, part 02)

Source: ./source.md
Goal: The worker stop guard `src/superclaude/hooks/scripts/worker-stop-guard.sh` resolves a worker when the Orca program is on the path as `orca`, as `orca-ide`, or as both, inside its existing four-second budget, and no single stop, with the same count of earlier blocks for its dispatch, that is refused today becomes allowed (finding C-0867). Across several stops of one task the limit of two blocks per dispatch is shared by both programs: a block that `orca-ide` causes earlier can use up a block that `orca` alone would have caused later; the number of blocks for a dispatch never drops (M2).

## Constraints

- Order of the two names: `orca` is tried first, with the same call and the same time limits as today; `orca-ide` is tried second, and only when `orca` is absent or did not show an open task for this terminal. This replaces the order in the source's "What changes" list and is the choice recorded in the source section "Notes added before planning". The coordinator may still replace it; no task may switch to `orca-ide` first without that word.
- No change may make the guard refuse less. If a test shows a single stop, with the same count of earlier blocks for its dispatch, that is blocked today with `orca` alone and is allowed after the change, stop and ask; do not adjust the test. Across several stops of one task the limit of two blocks per dispatch is shared by both programs, so a block that `orca-ide` causes earlier can use up a block that `orca` alone would have caused later; the number of blocks for a dispatch never drops (M2).
- The shared limit of two blocks per dispatch is named in the plan approval request with the guard lines 246 to 281, and no script change starts before the coordinator's word on it (M2).
- Only these files change: `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_identity.py`. A further file needs a new line under "Extra files" in the source first.
- No existing test is deleted, loosened or skipped, and no existing expected value changes except the version number pinned at `tests/hooks/test_worker_stop_guard.py:104`.
- Tests start the script only with a temporary home folder, a program path that holds only links and fakes, and made-up input. No installed hook and no real settings file is touched; nothing under `.claude/` is staged.
- The script keeps its limits: one read-only verb (`worker-list`), no retry of the same program, no transcript reading, exit status 0 always, a deadline of 4000 ms from the script start, and at most three pages per program.
- While building, run only the named test files. The full test run happens once, before the commit, and only after asking the coordinator. No commit, push or pull request is part of this plan.
- Each test of new behaviour is run and seen to fail before the script changes.

## Phase 1: Tests that fail today

## Task 1: Add the two-name tests to the identity test file

Change `tests/hooks/test_worker_stop_guard_identity.py` only. The existing helper `_run_raw` (lines 75 to 133) writes one fake program named `orca` from the text `FAKE` (lines 36 to 55) and gives it one canned behaviour through the variables `FAKE_CFG` and `FAKE_LOG`. Add, without changing `FAKE`, `_run_raw`, `_run`, `_one` or any existing test, a second helper that can put a fake under the name `orca`, under the name `orca-ide`, or under both, each with its own behaviour and its own call log, on the same closed path (only links to `cat`, `stat`, `mkdir`, `rm`, `jq`, `timeout`, `head` and the fakes). The fake for the new helper needs one more behaviour than today's: answering its pages with a set delay per call, so that "slow but inside the budget" can be played.

Add these tests, all in enforce mode (`SUPERCLAUDE_WORKER_STOP_GUARD=enforce`) with the handle `OPEN`:

- Only `orca-ide` is present and shows an open task: the guard prints one block object, the row has identity `yes`, reason `open_dispatch`, `orca_on_path` `yes`, and the `orca-ide` fake received exactly the arguments `ARGS_FIRST`.
- Both are present and `orca-ide` shows an open task while `orca`, one case each: exits with status 3; prints text that is not JSON; answers with a page that has no row for the handle; answers with a closed row for the handle; answers three pages slowly (each call delayed about 0.3 s, so that the three calls leave at least two seconds of the budget for `orca-ide` (M4)) with no row for the handle (here the third page of `orca` says there is more and carries a marker, and the test checks that `orca` received three calls and `orca-ide` exactly `ARGS_FIRST`) (M3). Each case must block, and the row must carry identity `yes`, reason `open_dispatch`, the task and dispatch ids of the `orca-ide` row, and `orca_exit` 0.
- Both are present, `orca` ends at once with status 124 (recorded as a timeout) and `orca-ide` shows an open task: the stop blocks and `orca-ide` received exactly one call with the arguments `ARGS_FIRST` (M3).
- Only `orca-ide` is present and exits with status 3: the stop is allowed and the row shows `identity_reason` `orca_exit_nonzero` and `orca_exit` 3 (M3).
- Both are present and neither shows an open task, `orca` exits with status 3 and `orca-ide` has no row: the stop is allowed and the row keeps the first program's result, `identity_reason` `orca_exit_nonzero` and `orca_exit` 3.
- Only `orca-ide` is present, in log mode: `would_block` is true and nothing is printed.
- The three-stop test of the last bullet of Task 3 is written and run here, so that it is seen to fail before the script changes (F1).

Acceptance criteria:
- The new tests exist in `tests/hooks/test_worker_stop_guard_identity.py` and no line of an existing test or of the existing helpers and `FAKE` text is changed (shown by the diff of that file: additions only).
- Run before any script change, `uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q` shows every test that needs `orca-ide` to be called failing (the only-`orca-ide` tests and every both-present block case (M3)) and every test that existed before passing; the summary is saved as `./artifacts/t1-red.md` with `superclaude evidence capture --kind pytest --out THE_PATH_OF_T1_RED --owner TASK-WF-plan02StopGuardN-20261226-192729 -- uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q`. The command is run from the repository root; `THE_PATH_OF_T1_RED` stands for the path of the file `artifacts/t1-red.md` inside this package folder (the folder that holds this plan), written from the repository root, not the bare file name (M1).
- The test "neither shows an open task" may already pass before the script change; `./artifacts/t1-red.md` or a note beside it says which new tests failed and which passed, by name.

## Phase 2: The script tries both names

## Task 2: Make the guard call `orca`, then `orca-ide`, and raise its version line

Depends on: Task 1

Change `src/superclaude/hooks/scripts/worker-stop-guard.sh` and line 104 of `tests/hooks/test_worker_stop_guard.py`.

- The call in `wsg_worker_list` (line 177, `timeout ... orca "${args[@]}"`) takes the program name from a variable instead of the fixed word `orca`. The time arithmetic of lines 167 to 173 is not changed.
- The program-present check in `wsg_resolve_identity` (line 203) accepts either name: the reason `tool_missing` is set only when neither `orca` nor `orca-ide` is found, or `timeout` or `head` is missing.
- `wsg_resolve_identity` runs its page loop (lines 207 to 237, at most three pages) for `orca` first when `orca` is on the path. When that try ends without identity `yes` (any reason: no row, a closed row, a non-zero exit, a timeout, an answer that is not accepted, the deadline) or `orca` is absent, and `orca-ide` is on the path, it runs the same loop for `orca-ide` with a fresh cursor and page count, under the same 4000 ms deadline. When `orca` is present and the second try does not end with identity `yes`, the values `WSG_IDENT_REASON` and `WSG_ORCA_EXIT` of the first try are put back, so the row keeps the first program's reason and exit code. When the second try ends with identity `yes`, the row carries its reason, exit code and ids.
- The logged field at lines 303 and 304 (`WSG_ORCA_ON_PATH`) is `yes` when either name is found.
- Line 10 becomes `# worker-stop-guard-version: 4`, and `tests/hooks/test_worker_stop_guard.py:104` pins 4. The header comment of the script (lines 2 to 9) says in plain words that the program is looked up as `orca` and then as `orca-ide`; it must not put any word other than `worker-list` after the words `orca orchestration`, because `tests/hooks/test_worker_stop_guard.py:108-123` checks that.
- With only `orca` on the path the script makes the same calls with the same arguments and writes the same row as before the change.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_identity.py tests/hooks/test_worker_stop_guard.py -q` passes, including every test added in Task 1 and every test that existed before; the summary is saved as `./artifacts/t2-green.md` with `superclaude evidence capture --kind pytest --out THE_PATH_OF_T2_GREEN --owner TASK-WF-plan02StopGuardN-20261226-192729 -- uv run pytest tests/hooks/test_worker_stop_guard_identity.py tests/hooks/test_worker_stop_guard.py -q`. The command is run from the repository root and `THE_PATH_OF_T2_GREEN` is the path, from there, of `t2-green.md` in the `artifacts` folder of this package (M6).
- `uv run pytest tests/hooks/test_worker_stop_guard_block.py tests/hooks/test_worker_stop_guard_cap.py -q` passes with those two files unchanged (they start the script with a fake `orca` only); the summary is saved as `./artifacts/t2-dependents.md`.
- The diff of `tests/hooks/test_worker_stop_guard.py` is one changed line (line 104, 3 to 4).
- `bash -n src/superclaude/hooks/scripts/worker-stop-guard.sh` exits 0, and the lines 167 to 173 of the script before the change appear unchanged in the script after it.
- No file matching `plugins/superclaude/hooks/scripts/*stop-guard*` exists, so there is no plugin copy to update; the check and its result are written into `./artifacts/t2-green.md` or a note beside it.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/worker-stop-guard.sh:42

## Phase 3: Proof that nothing refused today becomes allowed

## Task 3: Pin the used-up-budget case and the unchanged `orca` path

Depends on: Task 2

Add tests to `tests/hooks/test_worker_stop_guard_identity.py`, using the helper of Task 1. No script change is expected in this task; if one of these tests fails, the script of Task 2 is wrong and is corrected there, or the work stops and asks (see Constraints).

- Unchanged `orca` path: for each of these `orca` behaviours, the calls the `orca` fake receives and the row the guard writes are compared between two runs, one with only `orca` on the path and one with `orca-ide` also on the path. The `orca` behaviours are: an open row on page one; an open row on page two (page one has more and a cursor); a closed row. The compared row fields are every field except `time` and `elapsed_ms`. For the two open cases, the `orca-ide` fake must have received no call at all. In these comparisons `orca-ide` answers with no row for the handle, and in the closed-row case it must have been called once (M5).
- Nothing blocked today is lost: in enforce mode, `orca` shows an open task on page one, and `orca-ide` in turn sleeps for 30 seconds, ignores the stop signal while sleeping, exits with status 3, prints text that is not JSON, and is absent. Every case blocks, and each run ends inside five seconds.
- The written limit: both present, `orca` sleeps for 30 seconds and `orca-ide` would show an open task. The run ends inside five seconds with exit status 0. The test accepts either outcome for the stop (the second try has under one second and may or may not finish) but pins that, when the stop is allowed, the row holds the first program's result (`identity_reason` `orca_timeout`, `orca_exit` 124), and that with only that sleeping `orca` on the path the stop is allowed too, so the case is not worse than today.
- Deadline: both present and both sleep for 30 seconds: the run ends inside five seconds, the stop is allowed, and the row holds `orca_timeout`.
- Neither present: the existing test `test_a_missing_tool_makes_no_call` already covers `tool_missing`; one added assertion-only test checks `orca_on_path` is `no` with neither name and `yes` with only `orca-ide`.
- The shared limit: in enforce mode, three fresh stops in a row with the same home folder and the same dispatch id from both programs. With both present, on the first and second stop `orca` exits with status 3 and `orca-ide` shows the open task, and both are blocked; on the third stop `orca` shows the open task, and the stop is allowed with a row showing `would_block` false, the reason `cap_reached` and 2 blocks. The counterpart with only `orca` on the path and the same `orca` behaviours allows the first two stops and blocks the third (M2).

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q` passes with the added tests; the summary is saved as `./artifacts/t3-budget.md` with `superclaude evidence capture --kind pytest --out THE_PATH_OF_T3_BUDGET --owner TASK-WF-plan02StopGuardN-20261226-192729 -- uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q`. The command is run from the repository root and `THE_PATH_OF_T3_BUDGET` is the path, from there, of `t3-budget.md` in the `artifacts` folder of this package (M6).
- The file `./artifacts/t3-budget.md`, or a note beside it, lists by test name which test shows each of the three statements: the `orca` path makes the same calls and rows whether or not `orca-ide` is present; a single stop blocked with `orca` alone, with the same count of earlier blocks, is still blocked for each `orca-ide` behaviour; the used-up-budget case is allowed today as well. It also names the test of the three-stop shared limit (M2).
- If any of these three statements cannot be shown by a passing test, the task ends without completing and the question goes to the coordinator with the failing case; no test is weakened to pass.
- `make sync-dev`, `make verify-sync` and `make lint` pass, and `uv run ruff format --check src/ tests/` reports no file to change; the results are saved as `./artifacts/t3-checks.md`.

## Phase 4: Notes for the pull request

## Task 4: Write the pull request notes for part 02

Depends on: Task 3

Write `./artifacts/t4-pr-notes.md`. It changes no file outside `./artifacts/`. It holds, in plain words:

- One outcome line for finding C-0867 (the stop guard starts the program under one name only): delivered, with the file and the lines that changed.
- The tests run, with the result before the script change (from `./artifacts/t1-red.md`) and after it (from `./artifacts/t2-green.md` and `./artifacts/t3-budget.md`), with counts.
- Every verdict that changed: the stops that were allowed before and are refused now (enforce mode, only `orca-ide` on the path; both on the path and `orca` not showing the open task that `orca-ide` shows), and the statement that no single stop, with the same count of earlier blocks for its dispatch, that was refused before is allowed now, with the test names that show it. It also lists the three-stop sequence of Task 3 as a changed verdict in both directions: the first two stops were allowed before and are refused now, and the third was refused before and is allowed now (M2).
- The order that was built (`orca` first, `orca-ide` second), why it differs from the part text, and the written limit (an `orca` that uses up the budget leaves under one second for `orca-ide`).
- That the script has no plugin copy, that the version line went from 3 to 4, and that a machine gets the new script only when its hooks are installed again, which is a person's step and not part of this change.
- The one line the pull request body must carry: `Refs IronbellyOrg/IronClaude#1775 (part 02)`, and that no closing word is used with the issue number.
- Follow-up candidates seen while building, as a list; no issue is created.

Acceptance criteria:
- `./artifacts/t4-pr-notes.md` exists and holds each of the seven items above; every count in it equals the count in the evidence file it names.
- `git status --short` shows changes only in `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `tests/hooks/test_worker_stop_guard.py`, `tests/hooks/test_worker_stop_guard_identity.py` and under `.dev/`.
