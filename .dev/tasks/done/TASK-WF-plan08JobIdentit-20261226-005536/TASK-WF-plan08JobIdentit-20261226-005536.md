---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan08JobIdentit-20261226-005536
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Ordinary sessions skip the Python start of the job identity hook (issue 1775, part 08)

Source: ./source.md
Goal: A Bash call in a session that has no launch record starts neither `uv` nor Python in `launch-job-identity.sh` (the hook that ties a Bash call to its launch record), and every other call reaches the unchanged Python code with exactly the bytes Claude Code sent.

## Constraints

- No change may make a guard refuse less. The rule this plan is built on: the bash part may end a hook call early (exit 0, nothing printed) only in a case where the Python code would also end with exit 0 and nothing printed (`src/superclaude/hooks/scripts/launch-job-identity.sh:441-461`). If any test or reading shows a case where the bash part ends early and the Python code would have wrapped or blocked the call, stop and ask the coordinator; do not ship it.
- Why the early exit refuses nothing less: the Python code returns 0 for a valid session id with no file or link at `sessions/<id>` (lines 453-461), whatever the other fields hold, and it returns 0 for every input it cannot parse (lines 444-449). So an early exit is wrong only if `jq` and Python read different session ids from the same bytes. That can only come from a key written twice or a key or value written with a `\u` escape. The early exit is therefore not taken when the raw text holds the letters `session_id` more or less than once, or holds a backslash followed by `u` anywhere, or holds a NUL byte; those calls go to Python.
- Change only these files: `src/superclaude/hooks/scripts/launch-job-identity.sh`, `plugins/superclaude/hooks/scripts/launch-job-identity.sh` (a byte copy of the first, made in Task 4) and `tests/hooks/test_launch_job_identity.py` (tests added). A further file needs the coordinator's yes first, written into the part's text under "Extra files"; stop and ask, naming the file.
- In `launch-job-identity.sh` the Python text between the line that ends with `<<'PY'` and the closing `PY` line stays byte-identical, and no earlier line of the file may hold the text `<<'PY'` (`tests/hooks/test_launch_job_identity.py:1026` and `:1124` cut the Python text at the first such line). `tests/skills/test_decide_pipeline_suite.py:605-606` reads two pieces of that Python text; they stay.
- Lines 20-24 (hook mode with no launch store exits 0 before anything is read) stay as they are and stay first. Lines 25-54 (the branch for a missing `uv`) are not changed either: they keep reading standard input themselves, with no size limit (M1).
- The direct modes (`prepare`, `run`, `identify`, `execute`) read nothing early: for them the script reaches the unchanged line `exec uv run --no-project python -I -c "$launch_identity_code" "$0" "$@"` with standard input untouched.
- The new bash lines use only bash builtins, `jq` and `uv`. No `cat`, `head`, `wc`, `base64` or other outside program: `tests/hooks/test_launch_level_guard.py:1412-1441` runs hook mode with a program search path that holds only `awk` and `uv`, and `tests/hooks/test_launch_job_identity.py:755-766` with an empty one. No temporary file is written.
- In `tests/hooks/test_launch_job_identity.py` tests are only added. No existing test or helper is edited, deleted, loosened or skipped, and no existing expected result changes.
- All new tests are written in Task 1, before the script changes, and their run is saved there. Tasks 2 to 4 add no new test expectation; if a Task 1 test turns out to be wrong, stop and ask.
- Tests start the script only with a temporary home folder and made-up input. Never edit, disable, move or reinstall an installed hook, never change a real settings file, and never run `superclaude install` on this machine.
- The worker's launch guard refuses every Bash command that names the hook installer or its test file. The plugin equality test lives in that test file (`test_launch_identity_script_is_packaged_listed_executable_and_mirrored`, lines 1030-1039). The worker does not respell such a command: it writes the exact command to `./artifacts/t4-coordinator-commands.md`, asks the coordinator to run it, and saves the coordinator's result in `./artifacts/t4-run-note.md`.
- Written limits, to be repeated in the pull request text: governed sessions still pay for the Python start; an ordinary call whose input holds `session_id` twice, a `\u` escape or a NUL byte, or that runs where `jq` is not installed, still starts Python; what Claude Code does when the hook runs out of its 5 seconds (`src/superclaude/hooks/hooks.json:161`) was not tested; bash reads a pipe one byte at a time, so the read costs time that grows with the size of the hook input up to the cap of 1048577 bytes (about 0.6 seconds at the cap on this machine; measured again in Task 4, not limited by a test).
- While building, run only the test files a task names. After Task 4 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log` (a log over 1000 lines is kept out of git and listed with its sha256 in `./artifacts/raw-records.md`). The full run stays this one run, so it has an after result only, and the pull request text says so (M2). The nine session-settings failures the owner accepted on 2026-12-25 are named in the pull request text under "Not covered"; any other failure, a lint failure or a sync failure goes to the coordinator before any commit.
- The worker never merges and never rebases. After the commit and before the push the worker reports to the coordinator and pushes only on the coordinator's word.
- Only the coordinator writes to an issue, and no new GitHub issue is created; a follow-up goes on the list in the worker's report.
- Handoff to the pull request: one outcome for finding C-0753; the tests run with before and after results (from `./artifacts/t1-red.log`, `./artifacts/t1-before.log`, the coordinator's before result in `./artifacts/t1-before-note.md` (M2) and `./artifacts/t4-acceptance.log`); every changed verdict, or the sentence that none changed; the written limits; the line "Refs #1775 (part 08)" with no closing word (the coordinator's tracking rule of 2026-12-25 folded the sub-issues into parts of issue 1775, so this is the "Refs" line the source asks for). A governed worker writes this text to a file and passes the file.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.

## Phase 1: Tests first, seen failing

## Task 1: Write the new tests for the hook front before any script change

File: `tests/hooks/test_launch_job_identity.py` (tests and test helpers added at the end of the hook section or of the file; nothing existing is edited). No script is changed in this task.

The tests use the existing `Harness` (lines 31-108, a temporary home with a launch store and a record for the session `old`), `hook_event` (line 663) and `adapt` (line 676). Two stand-ins for `uv` are needed, each a small executable file in a temporary folder that is put first on the program search path of `job.env`, so `jq` and the real programs stay reachable behind it. Each stand-in is a Python file whose first line names `sys.executable`, so it needs no other program.

- The marker stand-in creates a marker file and exits 0.
- The recording stand-in writes every byte of its standard input to one file, writes its arguments to a second file, prints `stand-in out` to standard output, and exits with status 7.

Tests of new behaviour (must fail today):

- With the launch store present and no record for the session `ordinary`, the hook is run with the marker stand-in first on the path, once with no argument and once with the argument `hook`. Expected: exit status 0, nothing on standard output or standard error, the marker file does not exist, and the files under the launch store are the same before and after.
- Read limit (M3): with the recording stand-in first on the path, the hook gets a bound event for the session `old` of 1 MiB plus 5000 bytes. Expected: the recorded bytes are exactly the first 1048577 bytes sent and the exit status is 7.

Tests that must pass before and after (each must pass today):

- Bytes reach Python unchanged. With the recording stand-in first on the path, for each input below: the stand-in is called once, the recorded bytes equal the bytes sent, the exit status is 7 and the standard output is `stand-in out` plus a line break. Inputs: the JSON of `hook_event()` for the bound session `old` with no line break at the end; the same with one line break at the end; the same with two; an event for a session whose record is replaced by a link that points nowhere; an event with the id `../old`; the text `{`; a bound event followed by a NUL byte and more text; a bound event with a NUL byte and a line break in the middle of the command text; bytes that are not valid UTF-8; two JSON documents one after the other; an event that holds `session_id` twice, first `unbound` then `old`; the same with `old` first and `unbound` second; an event with the key written as `session\u005fid` and the value `old`, after a plain `session_id` with the value `unbound`; an unbound event whose command holds the text `\u0041`; a bound event with a padding field that brings it over 64 KiB.
- No `jq`: with a program search path that holds only the recording stand-in, an event for the unbound session `ordinary` reaches the stand-in with its bytes unchanged.
- A record, or a broken link in its place, still starts `uv`: named on its own, the two cases above (the bound session `old`; the link that points nowhere) call the marker stand-in.
- Same result as the Python text alone. A helper runs the Python text of the script directly, the way `tests/hooks/test_launch_job_identity.py:1026-1048` does (`uv run --no-project python -I -c <the text> <the script path>`), with the same input and environment. For each input below the script run through bash gives the same exit status, standard output and standard error as that direct run, and the launch store is unchanged: every input of the first bullet; a bound event that starts with a UTF-8 byte order mark; a bound event encoded as UTF-16; an event for the unbound session `ordinary`; an event with the value written as `\u006fld`; an event for the tool `Monitor`; a text of 1 MiB plus one space; a bound event for the session `old` with its record in turn replaced by a folder, by an empty file, and set to mode 000 (M5).
- Fixed results, with the real `uv`: the event that holds `session_id` first `unbound` then `old` ends with exit status 2 and the line `launch job: governed Bash call cannot be wrapped safely` on standard error; the event with `old` first and `unbound` second ends with exit status 0 and no output.
- A direct mode reads nothing early: `identify` run with the recording stand-in and the standard input `keep` records exactly `keep`.
- Missing `uv` with a NUL byte: on the path made by `jq_only_path` (line 1162), a bound event followed by a NUL byte and more text ends with exit status 0 and no output, as today.
- Missing `uv` over the read limit (M1): on the path made by `jq_only_path`, the hook with no argument gets a bound event for the session `old` whose command is long enough that the event is over 1048577 bytes and byte 1048577 falls inside the command string; the test asserts both properties of the event it sends. Expected: exit status 2, empty standard output, standard error exactly `launch job: UV is required for this invocation` and a line break, and no `requests` folder.

Then run `uv run pytest tests/hooks/test_launch_job_identity.py -v`, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of new tests that pass today.

Also before any script change (M2), run both commands of Task 4's acceptance set (its test files and the speed test) and save the output as `./artifacts/t1-before.log`. Write the exact command for the plugin equality test and for the whole hook installer test file to `./artifacts/t4-coordinator-commands.md`, ask the coordinator for their before result, and save it in `./artifacts/t1-before-note.md`. If a test that is not a test of new behaviour already fails, stop and ask, with the test name and its output.

Acceptance criteria:
- The test file holds a test for every bullet above; `uv run ruff check tests/hooks/test_launch_job_identity.py` and `uv run ruff format --check tests/hooks/test_launch_job_identity.py` pass.
- `./artifacts/t1-red.log` shows failing tests for exactly the three cases of the tests of new behaviour (no argument, `hook`, and the read limit (M3)). A test of new behaviour that passes today is a reason to stop and ask.
- Every test of the "must pass before and after" group and every test that existed before this task passes in `./artifacts/t1-red.log`. One of them failing today is a reason to stop and ask, with the test name and its output.
- `git diff` of the test file shows only added lines; no file under `src/` or `plugins/` is changed.
- Every new test uses the temporary home of `Harness`; none reads or writes the real home folder, and every stand-in lives under the test's temporary folder.
- `./artifacts/t1-before.log` holds the output of both commands and `./artifacts/t1-before-note.md` holds the coordinator's before result, both taken before any script change; no test fails in either except tests of new behaviour (M2).

## Phase 2: Read the hook input once

## Task 2: Read the hook input once

Depends on: Task 1

File: `src/superclaude/hooks/scripts/launch-job-identity.sh`. Finding C-0753 (FR-16), first half. This task changes how the input travels and adds no early exit.

- After the missing-`uv` branch (after line 54) and before line 55, which starts the Python text (M1), in hook mode only (`$# == 0`, or one argument `hook`), the script reads standard input once with bash builtins, at most 1048577 bytes (1 MiB plus one, the number the Python code reads at line 441; the Python code never looks at a later byte, so it sees the same input as today), and keeps what it read so that the exact bytes can be written out again: every byte in order, NUL bytes included, with no line break added or removed at the end. One way that does this, tried in a throwaway shell while this plan was written (same checksums for text, NUL bytes, line breaks at the end and random bytes; about 0.6 seconds for the full 1048577 bytes, about 25 milliseconds for 64 KiB): read NUL-separated pieces in a loop with `IFS= read -r -d '' -n <bytes still allowed>` under `LC_ALL=C`, keep the pieces in an array and the last piece apart, and write them back with `printf '%s\0'` for the pieces and `printf '%s'` for the last one. Another way is acceptable only if the byte tests of Task 1 pass with it and it keeps the cap.
- Lines 25-54 are not changed. The branch for a missing `uv` keeps reading standard input itself, with no size limit (M1).
- When `uv` is present, hook mode starts the same command as line 590 (`uv run --no-project python -I -c "$launch_identity_code" "$0" "$@"`) with the kept bytes as its standard input, and the script ends with that command's exit status, standard output and standard error. The direct modes keep line 590 unchanged with standard input untouched.
- The header comment (lines 2-19) gains one or two lines that say the hook input is read once and passed on unchanged. No line of it is removed.

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_job_identity.py -v` gives: every test that passed in `./artifacts/t1-red.log` passes, the read-limit test passes (M3), and the two cases of the first test of new behaviour still fail (the early exit comes in Task 3). Output saved as `./artifacts/t2-tests.log`.
- The "bytes reach Python unchanged" tests pass for every input, the NUL cases and the three line-break cases included.
- `git diff` shows no changed line between the `<<'PY'` line and the closing `PY` line, and lines 20-24 and 25-54 (M1) unchanged.
- `bash -n src/superclaude/hooks/scripts/launch-job-identity.sh` exits 0, and the new lines call no program other than bash builtins, `jq` and `uv` (shown by reading the diff).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:160

## Phase 3: The early exit

## Task 3: End an ordinary session's hook call before uv is started

Depends on: Task 2

File: `src/superclaude/hooks/scripts/launch-job-identity.sh`. Finding C-0753 (FR-16), second half.

- In hook mode, after the input is read (Task 2) and before the Python text (M1), the script exits 0 with nothing printed when all of these hold: `jq` is on the path; the kept input holds no NUL byte; the raw text holds the letters `session_id` exactly once and holds no backslash followed by `u`; `jq` reads the kept bytes as exactly one JSON document that is an object whose `session_id` is a string that matches the id pattern of the existing `jq` program at line 35 (the same pattern as `ID` in the Python text); `HOME` starts with `/`; and neither a file nor a link exists at `$HOME/.claude/state/launch-level/sessions/<id>` (tested with `-e` and `-L`, as line 21 does for the store, which is what `os.path.lexists` at line 460 tests).
- In every other case (no `jq`, input that `jq` cannot read, an invalid id, a record, a link that points nowhere, a NUL byte, `session_id` twice or not at all, a `\u` escape, a `HOME` that is not absolute) nothing changes from Task 2: the Python start gets the kept bytes.
- The early exit does not look at `tool_name`: the Python code returns 0 for a valid id with no record whatever the tool is (lines 450-461).
- A short comment above the new lines states the rule of the first constraint in one or two lines.

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_job_identity.py -v` passes in full, the three cases of the tests of new behaviour (M3) included, with no edit to the test file since Task 1. Output saved as `./artifacts/t3-tests.log`.
- For the session `ordinary` with the store present the marker stand-in is not called; for the bound session `old` and for the link that points nowhere it is called.
- Every "same result as the Python text alone" case passes, so no input of that list gets a different exit status or output than the Python code alone gives.
- The two fixed results hold: `session_id` first `unbound` then `old` still ends with exit status 2; `old` first and `unbound` second still ends with exit status 0 and no output.
- `git diff` shows no changed line between the `<<'PY'` line and the closing `PY` line.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:160

## Phase 4: Plugin copy and closing checks

## Task 4: Copy the script over its plugin copy and run the closing checks

Depends on: Task 3

Files: `plugins/superclaude/hooks/scripts/launch-job-identity.sh` (byte copy of `src/superclaude/hooks/scripts/launch-job-identity.sh`). No other file changes.

- Copy the changed script unchanged over its plugin copy and keep the plugin copy executable.
- Run `make sync-dev`, `make verify-sync` and `make lint`, saved as `./artifacts/t4-sync.log`.
- Run the acceptance set and save the output as `./artifacts/t4-acceptance.log`: `uv run pytest tests/hooks/test_launch_job_identity.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_records.py tests/hooks/test_launch_level_guard_registration.py tests/hooks/test_ob_ctx_check.py tests/hooks/test_require_orca_worktree_agent_governed.py tests/skills/test_issue_l2_install.py tests/skills/test_decide_pipeline_suite.py -v`, and after it `uv run pytest tests/hooks/test_launch_level_guard.py -k test_speed_identity_hook_with_pending_only_store -v` appended to the same file.
- Write the exact command for the plugin equality test and for the whole hook installer test file to `./artifacts/t4-coordinator-commands.md` and ask the coordinator to run them; save the coordinator's result in `./artifacts/t4-run-note.md`.
- Measure, without a pass or fail limit, the time of one hook call for an unbound event of about 2 KiB, one of about 64 KiB and the text of 1 MiB plus one space, and of three JSON events of exactly 1048576 bytes that hold `session_id` once (for an unrecorded session, for a recorded session, and for an unrecorded session with `session_id` after the padding) (M4), each five times with the temporary home of the tests, with `jq` and the real `uv`, for the script before this plan (`git show HEAD:src/superclaude/hooks/scripts/launch-job-identity.sh` written to a file under the system temporary folder) and after it. Save the numbers, and the exit status of each run of those three events, as `./artifacts/t4-timing.md`; if any time reaches 5 seconds, tell the coordinator before the commit (M4).

Acceptance criteria:
- `cmp src/superclaude/hooks/scripts/launch-job-identity.sh plugins/superclaude/hooks/scripts/launch-job-identity.sh` exits 0 and both files are executable.
- `./artifacts/t4-sync.log` shows `make sync-dev`, `make verify-sync` and `make lint` ending without an error; `./artifacts/t4-acceptance.log` shows every named test file and the named speed test passing with no failure and no error.
- `./artifacts/t4-run-note.md` holds the coordinator's result for the plugin equality test (`test_launch_identity_script_is_packaged_listed_executable_and_mirrored`) and the hook installer test file: passed, with the counts the coordinator reports.
- `./artifacts/t4-timing.md` holds the thirty numbers before and the thirty after, the exit statuses of the three full-size events (M4), and one sentence on what they show for the ordinary call.
- `git status` shows as changed files of the whole plan exactly the three files named in the Constraints (plus this package).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:160
