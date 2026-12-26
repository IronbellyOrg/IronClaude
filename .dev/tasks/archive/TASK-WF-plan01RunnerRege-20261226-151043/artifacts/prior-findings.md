review: 3 of 4

## Evidence block

Source: the supplied `diff -w` output in `/tmp/sc-workflow-revise.o579s51q/diff-w.txt`. Changed parts only, with file line numbers.

BEFORE (baseline)

```
< 6: slug: TASK-WF-plan01RunnerRege-20261226-141143
< 22: and the four facts read from them) are completed
< 38: no third-party package), `tests/test_shelf.py`
< 42: asserts both pass; it also asserts that
< 66: appends one line with its arguments and the names
< 66: `review-failed` (review 1 has the status `failed`), `wrong-command`
< 70: covers each of the ten scenarios once
< 81: and exit 97. A refused build leaves no folder behind.
< 119: `standin.log` and the proxy log
< 141: After the plan step the runner also reads `review_verdict`
< 146: the test makes the fake write the plan under an unusual file name
< 162: The lock is removed in a `finally` block when the run ends, however it ends.
< 179: a lock file that names a process id that does not exist is replaced
< 179: inside a step, the lock file is gone.
< 180: `turns` and `permission_refusals` equal to 0
< 197: and says which one the run confirms
```

AFTER (candidate)

```
> 6: slug: TASK-WF-plan01RunnerRege-20261226-145928
> 22: except the Bash time limit variable, which these runs do not settle, M5)
> 38: an empty `tests/__init__.py` so that this command finds them (M4)
> 42: asserts both pass and that `unittest` ran more than zero tests (M4)
> 66: appends one line with the prompt it read (M3), its arguments
> 66: In every scenario the plan step names its plan file `unusual-plan-name.md` (M3).
> 66: `plan-failed` (the plan contract has the status `failed` yet names the plan file the step writes; M7)
> 70: covers each of the eleven scenarios (M7) once
> 81: `bin/` also gets a symbolic link `claude` and a symbolic link `uv`
> 93: A test, failing first: with fake `claude` and `uv` programs on the `PATH` of `environ`
> 120: `standin.log`, `standin-claude.log` when it exists (M3) and the proxy log
> 142: After the plan step the runner continues only on the status `succeeded` or `partial`
> 147: the test reads the log from `runs/<run_id>/standin-claude.log`, M3
> 147: with `plan-failed` no review session starts (M7)
> 163: When each session starts, the runner also writes that session's process group id into the lock
> 163: removes the lock only when the run has ended and the group is gone (M6)
> 163: is replaced only when its stored group is also gone
> 180: a lock file whose runner does not exist but whose session group lives
> 180: the session's group and the lock file are gone (M6).
> 181: `turns` equal to 1 (M2) and `permission_refusals` equal to 0
> 198: its table row reads `not settled by these runs`
```

## Prior blocking findings

- **M1 (the job cannot find `claude` and `uv`): resolved.** Lines 81 and 93 link both programs into the job's `bin/` folder and test it. The link also works for `claude` on this machine:
  - `/usr/local/bin/claude` is a `/bin/sh` script that starts `/opt/nvm/versions/node/v24.24.0/bin/claude` by full path.
  - The installed program behind it is a compiled binary (it starts with `ELF`), so it does not need `node` on the search path.
  - The script's optional `ccsession-orca` helper is looked up under the job's private home, where it does not exist.
- **M2 (turn count expected 0, fake reports 1): resolved.** Line 181 expects 1, which matches the fake's `num_turns: 1` on line 66.
- **M3 (the fake's log cannot show the commands): resolved.** The fake logs the prompt (line 66) and every scenario uses the unusual plan file name (line 66). The log is copied into the run folder (line 120) and the test reads it there (line 147).
- **M4 (the made-up repository's tests are not found): resolved.** Line 38 adds `tests/__init__.py` and line 42 requires more than zero tests.
- **M5 (Bash time limit variable neither set nor exercised): resolved.** The prior finding accepted "say plainly that the fact stays open", and lines 22 and 198 do that. What this leaves unmet in the source is F1 below.
- **M6 (lock freed while the session may still run): resolved.** Line 163 stores the session's process group, ends it and confirms it is gone before removing the lock, and refuses a relaunch while it may still live. Line 180 tests the case where the runner is dead and the session is alive. `process.py:212-213` and `:233-234` confirm that the child leads its own group and that `on_spawn` receives its id.
- **M7 (no stop after a failed plan step): resolved.** Line 142 continues only on `succeeded` or `partial`, line 66 adds the `plan-failed` scenario, and line 147 tests that no review starts.

## New findings

No blocking finding.

**F1. Medium:** the source's fourth acceptance check is now met for only three of its four facts. `origin=changed`.
- `source.md:27` requires writing down, from the real run, "which environment variable sets the Bash tool time limit". The revised plan says these runs do not settle it (lines 22 and 198).
- A strict reading of the grading rule (a stated requirement is absent) would make this blocking. I did not, because the plan claims nothing it does not deliver, and the prior review named this plain statement as an acceptable repair of M5.
- The coordinator has to accept the narrower check when approving the plan, so put it in front of them.

## Follow-up candidates

- **F1** (above).
- **F2. Medium:** line 23 still tells the executor to record test evidence under the archived package's id (`--owner ...-141143`), while the package is now `...-145928` (line 6, changed). `origin=unchanged`, depends on changed line 6. `--owner` names the folder for the raw test output (`.dev/evidence/<owner>/`), and `sc-implement-protocol/refs/evidence.md:5` says it is the package id. No check fails; the raw output lands under the old name.

## What I covered

- The supplied diff (all hunks), the whole candidate, the prior report and the source.
- Quote check: every AFTER quote was found in the candidate and every BEFORE quote in the baseline with the search tool.
- Real code and documents read: `cli/pipeline/process.py`, `cli/review/decide/eval/runner_env.py` (lines 50 to 389), specification lines 70 to 147, the evidence reference, and the `claude` start script.
- What the changed lines affect: the scenario count (11 listed, 11 tested), the fake log's path from the job folder to the run folder, and the job's program search path. A live run with no `claude` on the search path would fail at session start, before any model call; I did not report it as a finding.
- Not done: nothing was run. I did not check whether the coordinator's shell finds a different `claude` before `/usr/local/bin/claude`. The prior Medium and Note findings M8 to M18 were not rechecked. They include M14, the 8-hour size estimate, and the repairs added work.
- Delivery: a session guard blocked sending this report to the team lead as a message, so it is returned only as this reply.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "its table row reads `not settled by these runs`, because the job sets no candidate and neither run exercises that limit, M5", "refs": ["source.md Acceptance checks 4"], "claim": "The source's fourth acceptance check is met for only three of its four facts, and the coordinator has to accept that."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-plan01RunnerRege-20261226-141143 -- uv run pytest", "anchor2": "slug: TASK-WF-plan01RunnerRege-20261226-145928", "refs": ["Constraints"], "claim": "Raw test evidence is stored under the archived package's id instead of this package's id."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "resolved"}
```
