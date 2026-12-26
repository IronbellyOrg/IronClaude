review: 2 of 4

## In plain words

Background: This is the second review of the plan for issue 1775 part 08 (let a session with no launch record end the job identity hook without starting Python). It checks only the repair of the two blocking problems from review 1.
What each answer does: No answer needed. Verdict PASS: both blocking problems are fixed. Three minor points are listed and none stops the work.
Risks: One planned test (a NUL byte on a machine without `uv`, the tool that starts Python) may fail before any change, depending on the installed `jq` (the JSON reading program). I could not run it. If it fails, the worker stops and asks, and nothing is let through that is refused today.

## Evidence block

### BEFORE (baseline)

```
< slug: TASK-WF-plan08JobIdentit-20261225-235526
< - Lines 20-24 (hook mode with no launch store exits 0 before anything is read) stay as they are and stay first.
< - While building, run only the test files a task names. After Task 4 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log` (a log over 1000 lines is kept out of git and listed with its sha256 in `./artifacts/raw-records.md`). The nine session-settings failures the owner accepted on 2026-12-25 are named in the pull request text under "Not covered"; any other failure, a lint failure or a sync failure goes to the coordinator before any commit.
< - Handoff to the pull request: one outcome for finding C-0753; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log`); every changed verdict, or the sentence that none changed; the written limits; the line "Refs #1775 (part 08)" with no closing word (the coordinator's tracking rule of 2026-12-25 folded the sub-issues into parts of issue 1775, so this is the "Refs" line the source asks for). A governed worker writes this text to a file and passes the file.
< ## Task 1: Write the new tests for the hook front and save one run before any script change
< Then run `uv run pytest tests/hooks/test_launch_job_identity.py -v` once, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of new tests that pass today.
< ## Task 2: Read the hook input once and hand the same bytes to both readers
< - After lines 20-24 and before the `uv` test at line 25, in hook mode only (`$# == 0`, or one argument `hook`), the script reads standard input once with bash builtins, at most 1048577 bytes (1 MiB plus one, the number the Python code reads at line 441; the Python code never looks at a later byte, so it sees the same input as today), and keeps what it read so that the exact bytes can be written out again: every byte in order, NUL bytes included, with no line break added or removed at the end. One way that does this, tried in a throwaway shell while this plan was written (same checksums for text, NUL bytes, line breaks at the end and random bytes; about 0.6 seconds for the full 1048577 bytes, about 25 milliseconds for 64 KiB): read NUL-separated pieces in a loop with `IFS= read -r -d '' -n <bytes still allowed>` under `LC_ALL=C`, keep the pieces in an array and the last piece apart, and write them back with `printf '%s\0'` for the pieces and `printf '%s'` for the last one. Another way is acceptable only if the byte tests of Task 1 pass with it and it keeps the cap.
< - The branch for a missing `uv` (lines 25-54) reads those kept bytes with its `jq` call (lines 31-36) and no longer standard input. Its `jq` program, its tests of the home folder and the record, its message and its exit statuses stay as they are. When `jq` is missing it still exits 0 as today.
< - `git diff` shows no changed line between the `<<'PY'` line and the closing `PY` line, and lines 20-24 unchanged.
< ## Task 3: End an ordinary session's hook call before uv is looked for or started
< - In hook mode, after the input is read (Task 2) and before the `uv` test, the script exits 0 with nothing printed when all of these hold: `jq` is on the path; the kept input holds no NUL byte; the raw text holds the letters `session_id` exactly once and holds no backslash followed by `u`; `jq` reads the kept bytes as exactly one JSON document that is an object whose `session_id` is a string that matches the id pattern of the existing `jq` program at line 35 (the same pattern as `ID` in the Python text); `HOME` starts with `/`; and neither a file nor a link exists at `$HOME/.claude/state/launch-level/sessions/<id>` (tested with `-e` and `-L`, as line 21 does for the store, which is what `os.path.lexists` at line 460 tests).
< - In every other case (no `jq`, input that `jq` cannot read, an invalid id, a record, a link that points nowhere, a NUL byte, `session_id` twice or not at all, a `\u` escape, a `HOME` that is not absolute) nothing changes from Task 2: the missing-`uv` branch or the Python start gets the kept bytes.
```

### AFTER (candidate)

```
> slug: TASK-WF-plan08JobIdentit-20261226-003804
> - Lines 20-24 (hook mode with no launch store exits 0 before anything is read) stay as they are and stay first. Lines 25-54 (the branch for a missing `uv`) are not changed either: they keep reading standard input themselves, with no size limit (M1).
> - While building, run only the test files a task names. After Task 4 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log` (a log over 1000 lines is kept out of git and listed with its sha256 in `./artifacts/raw-records.md`). The full run stays this one run, so it has an after result only, and the pull request text says so (M2). The nine session-settings failures the owner accepted on 2026-12-25 are named in the pull request text under "Not covered"; any other failure, a lint failure or a sync failure goes to the coordinator before any commit.
> - Handoff to the pull request: one outcome for finding C-0753; the tests run with before and after results (from `./artifacts/t1-red.log`, `./artifacts/t1-before.log`, the coordinator's before result in `./artifacts/t1-before-note.md` (M2) and `./artifacts/t4-acceptance.log`); every changed verdict, or the sentence that none changed; the written limits; the line "Refs #1775 (part 08)" with no closing word (the coordinator's tracking rule of 2026-12-25 folded the sub-issues into parts of issue 1775, so this is the "Refs" line the source asks for). A governed worker writes this text to a file and passes the file.
> ## Task 1: Write the new tests for the hook front before any script change
> - Missing `uv` over the read limit (M1): on the path made by `jq_only_path`, the hook with no argument gets a bound event for the session `old` whose command is long enough that the event is over 1048577 bytes and byte 1048577 falls inside the command string; the test asserts both properties of the event it sends. Expected: exit status 2, empty standard output, standard error exactly `launch job: UV is required for this invocation` and a line break, and no `requests` folder.
> Then run `uv run pytest tests/hooks/test_launch_job_identity.py -v`, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of new tests that pass today.
> 
> Also before any script change (M2), run both commands of Task 4's acceptance set (its test files and the speed test) and save the output as `./artifacts/t1-before.log`. Write the exact command for the plugin equality test and for the whole hook installer test file to `./artifacts/t4-coordinator-commands.md`, ask the coordinator for their before result, and save it in `./artifacts/t1-before-note.md`. If a test that is not a test of new behaviour already fails, stop and ask, with the test name and its output.
> - `./artifacts/t1-before.log` holds the output of both commands and `./artifacts/t1-before-note.md` holds the coordinator's before result, both taken before any script change; no test fails in either except tests of new behaviour (M2).
> ## Task 2: Read the hook input once
> - After the missing-`uv` branch (after line 54) and before line 55, which starts the Python text (M1), in hook mode only (`$# == 0`, or one argument `hook`), the script reads standard input once with bash builtins, at most 1048577 bytes (1 MiB plus one, the number the Python code reads at line 441; the Python code never looks at a later byte, so it sees the same input as today), and keeps what it read so that the exact bytes can be written out again: every byte in order, NUL bytes included, with no line break added or removed at the end. One way that does this, tried in a throwaway shell while this plan was written (same checksums for text, NUL bytes, line breaks at the end and random bytes; about 0.6 seconds for the full 1048577 bytes, about 25 milliseconds for 64 KiB): read NUL-separated pieces in a loop with `IFS= read -r -d '' -n <bytes still allowed>` under `LC_ALL=C`, keep the pieces in an array and the last piece apart, and write them back with `printf '%s\0'` for the pieces and `printf '%s'` for the last one. Another way is acceptable only if the byte tests of Task 1 pass with it and it keeps the cap.
> - Lines 25-54 are not changed. The branch for a missing `uv` keeps reading standard input itself, with no size limit (M1).
> - `git diff` shows no changed line between the `<<'PY'` line and the closing `PY` line, and lines 20-24 and 25-54 (M1) unchanged.
> ## Task 3: End an ordinary session's hook call before uv is started
> - In hook mode, after the input is read (Task 2) and before the Python text (M1), the script exits 0 with nothing printed when all of these hold: `jq` is on the path; the kept input holds no NUL byte; the raw text holds the letters `session_id` exactly once and holds no backslash followed by `u`; `jq` reads the kept bytes as exactly one JSON document that is an object whose `session_id` is a string that matches the id pattern of the existing `jq` program at line 35 (the same pattern as `ID` in the Python text); `HOME` starts with `/`; and neither a file nor a link exists at `$HOME/.claude/state/launch-level/sessions/<id>` (tested with `-e` and `-L`, as line 21 does for the store, which is what `os.path.lexists` at line 460 tests).
> - In every other case (no `jq`, input that `jq` cannot read, an invalid id, a record, a link that points nowhere, a NUL byte, `session_id` twice or not at all, a `\u` escape, a `HOME` that is not absolute) nothing changes from Task 2: the Python start gets the kept bytes.
```

## Prior blocking findings

**M1 (the read limit would let through a call that is refused today): resolved.**
Deciding text: "After the missing-`uv` branch (after line 54) and before line 55" and "Lines 25-54 are not changed. The branch for a missing `uv` keeps reading standard input itself, with no size limit (M1)." The early exit now also sits "before the Python text", after the read. The last bullet of Task 3 no longer sends kept bytes to the missing-`uv` branch.

The new test "Missing `uv` over the read limit" can pass today and after the change (traced by reading, not run):
- The test harness creates the launch store, so script line 22 does not exit.
- `jq_only_path` leaves no `uv`, and `jq` is present.
- `jq` reads the whole event and returns `old`.
- The harness gives a regular, owned record for `old`, so lines 37-53 end with exit status 2 and the stated message.
- The harness creates no `requests` folder.

The test also fails for a build that cuts or uses up the input before that branch.

**M2 (before and after results do not cover the same tests): resolved.**
Deciding text: "Also before any script change (M2), run both commands of Task 4's acceptance set", the coordinator's before result, the new acceptance line, and the two new files named in the handoff line.
- Both commands exist in Task 4.
- The acceptance line allows the new-behaviour tests to fail, so it can pass as written.
- It does not clash with "run only the test files a task names", because Task 1 now names them.
- The full run has an after result only, and the plan says the pull request states this.
- The nine failures the owner accepted are in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`, which are not in the before set.

## Findings

No blocking finding.

**N1. Medium, origin=changed.** Anchor: "the coordinator's before result in `./artifacts/t1-before-note.md` (M2) and `./artifacts/t4-acceptance.log`".
The handoff line lists where the pull request's before and after results come from, and leaves out `./artifacts/t4-run-note.md`. That file holds the coordinator's after result for the plugin equality test and the installer test file. A worker who follows the list exactly reports those two with a before result only. The sentence still asks for "before and after results" and Task 4 saves the after result, so this needs the worse reading. Fix: add `./artifacts/t4-run-note.md` to the list.

**N2. Note, origin=unchanged.** Anchor: "runs hook mode with a program search path that holds only `awk` and `uv`".
This is false, and the review brief repeats it. The speed test builds its path with `_spd_env`, which calls `_bin` (`tests/hooks/test_launch_level_guard.py:114-124`, `:1071-1078`). That path also holds `cat`, `sed`, `tr`, `mkdir`, `mv`, `ln`, `rm` and `jq`. Nothing goes wrong in the build, because the test passes with or without the early exit. The other test cited beside it exits at script line 22, before the new lines. The "no outside program" rule is still covered by the planned "No `jq`" test and by reading the diff. It is outside the review surface, so it cannot block.

**N3. Unverified, origin=unchanged (the same line is in the baseline).** Anchor: "a bound event followed by a NUL byte and more text ends with exit status 0 and no output, as today."
From memory, not checked here: released `jq` 1.7.1 cuts input at the first NUL byte when the line has no line break. If the installed build (Debian package `1.7.1-6+deb13u4`) still does that, today's script reads the bound event and refuses with exit status 2. This must-pass-today test would then fail, and the worker would stop and ask. No guard would refuse less.

To check: `printf '{"session_id":"old"}\0more' | jq -ers 'length'; echo $?`. Output `1` with status `0` means `jq` cuts at the NUL byte and the expected result in the plan is wrong. Any error means this check found no cut.

## Follow-up candidates

- N1 (Medium): add the coordinator's after-result file to the handoff line.
- N2 (Note): correct the description of the speed test's program search path.
- N3 (unverified): run the one-line `jq` check before Task 1.

## Coverage

Read in full: the candidate, the baseline, review 1, the source text, the fix log, the saved `diff -w` output, the re-review prompt and its core, and `launch-job-identity.sh`. Read in part: `test_launch_job_identity.py` (the harness, the event helpers, lines 1015-1230) and `test_launch_level_guard.py` (the path helpers and the speed test).

Self-check: a search matched all 16 non-blank AFTER lines in the candidate and all 13 BEFORE lines in the baseline. The search used the start and end of each long line, and I also read both files. The one blank AFTER line was not searched.

No sentence left in the candidate says or implies that the capped read or the early exit comes before the test for `uv`, or that the missing-`uv` branch reads the kept bytes. With the new placement, the "No `jq`", direct-mode and speed tests still hold by reading.

Not done: no test, hook or `jq` command was run, and the file hashes were not checked. Review 1's Medium findings and Notes were not re-examined, as instructed.

Delivery: the launch-level guard (a hook that stops this session from messaging other agents) blocked my message to `team-lead`. I did not try another way, so this reply is the only copy of the report.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the coordinator's before result in `./artifacts/t1-before-note.md` (M2) and `./artifacts/t4-acceptance.log`", "refs": [], "claim": "A worker who takes the pull request results only from the listed files reports the coordinator's tests with a before result and no after result."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "runs hook mode with a program search path that holds only `awk` and `uv`", "refs": [], "claim": "The stated reason is false because the speed test's path also holds cat, sed, tr, mkdir, mv, ln, rm and jq, although no test outcome changes."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "a bound event followed by a NUL byte and more text ends with exit status 0 and no output, as today.", "refs": [], "claim": "Unverified: if the installed jq cuts input at a NUL byte, today's script exits 2 for this input and the must-pass-today test fails."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
```
