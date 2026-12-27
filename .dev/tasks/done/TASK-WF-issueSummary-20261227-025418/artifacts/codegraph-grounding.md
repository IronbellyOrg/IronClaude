# Codegraph grounding

## Run state

- index_state: stale
- checked_at: 2026-12-27T02:55:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1953
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1953
- access: mcp (lookup tools listed), not used because the index is not fresh
- token: graph:stale (status reported "Changes since index: unknown" and 127938 pending references from an interrupted index run)
- Floor used for every lookup: Grep, Glob and Read.

## Resolved symbols

- `tests/hooks/test_launch_job_identity.py:21-28` `wait_for(check, timeout=8)`: polls every 0.03 s and returns the first truthy result of `check()`. Read.
- `tests/hooks/test_launch_job_identity.py:489-506` `test_signal_cancellation_cleans_ordinary_descendants_only`: three cases (SIGTERM, SIGINT, SIGHUP). Line 493 starts `sleep 30 & printf '%s' $! > {ready}; wait`; line 495 is `wait_for(ready.exists)`; line 496 is `child = int(ready.read_text())`. Read.
- `tests/hooks/test_launch_job_identity.py:14-17` `SCRIPT`: the production hook `src/superclaude/hooks/scripts/launch-job-identity.sh`, reference only.

## Dependents

Number reads of files written by a redirected printf in the same file (Grep for `printf`, each site Read):

- writer line 342, read line 347 `int(wait_for(lambda: ready.read_text()))`: waits for text (line 344 waits for existence first). Safe.
- writer line 493, read line 496 `int(ready.read_text())`: no wait for text. The fault.
- writer line 1370 (two status files), reads lines 1399 and 1405: both wait for text. Safe.
- writer line 1534 (process number and status), reads lines 1538 and 1545: both wait for text. Safe.
- line 322 `printf x >> {marker}`, read line 335: read after both processes ended; not a number and not a readiness signal.
- line 525 writes with `echo $$ > {detached_pid}` before `touch {ready}`; read line 540 follows `wait_for(ready.exists)` at line 530. Not a printf writer; ordering safe.

Files that name the test file (Grep for `test_launch_job_identity`, outside `.dev/`):

- `tests/hooks/test_launch_job_identity_stdin.py:19` imports names from it; no name changes.
- `tests/ci_support/timings.json` keys carry its test ids; no test id changes.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1558` cites lines 318-355; the edit sits below line 355, so the citation stays true.
- `tests/ci_support/trials/S-01.txt:8`, `docs/testing/release/G16-guard-hooks.md:75`, `docs/designs/sc-issue-launch-level-hook.md:605`, `tests/hooks/test_launch_level_guard.py:1439`, `tests/hooks/test_launch_level_guard_with_identity.py:7`: name the file only, no line range.

Repeat plugin: no match for `pytest-repeat`, `pytest_repeat` or `--count` in `pyproject.toml`, `uv.lock` or `Makefile`, so the 20 runs use a shell loop.

## Pre-check

Floor only (graph:stale); no new readiness check.

- Task 1, Task 2: `tests/hooks/test_launch_job_identity.py` exists; `wait_for` (lines 21-28) and `test_signal_cancellation_cleans_ordinary_descendants_only` (lines 489-506) resolve; the cited lines 493, 495, 496 and the assertions at 500-503 match the file.
- Task 3: writers at lines 342, 493, 1370 and 1534 and the look-alikes at lines 322 and 525 exist; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1558` cites lines 318-355 as the task says.
- Task 4: no `pytest-repeat` in `pyproject.toml` or `uv.lock`; `superclaude evidence capture` exists (help text read).
- Dependents no task names: `tests/hooks/test_launch_job_identity_stdin.py:19` (imports names from the file) and `tests/ci_support/timings.json` (test ids). Neither is affected: no name or test id changes.
- Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 2 unnamed dependents (unaffected).
