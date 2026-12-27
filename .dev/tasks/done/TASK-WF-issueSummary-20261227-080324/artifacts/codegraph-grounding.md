# Codegraph grounding

## Run state

- index_state: unknown (status reports the change measurement failed); every graph row below was confirmed with Grep and Read
- checked_at: 2026-12-27T07:46Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1966
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1966

## Resolved symbols

- `error_time` at tests/skills/test_api_error_recovery_run.py:35, raising line 37
- `incident_id` at tests/skills/test_api_error_recovery_run.py:221
- `load_transcript` at tests/skills/api_error_coordinator_sim.py:288
- `HALT_JSONL` at tests/skills/api_error_fake_worker.py:38

## Dependents

- `error_time`: `clock_file` (line 45), the first worker test (line 75), `session` (line 160)
- `incident_id`: call at line 230
- `load_transcript` is also used by tests/skills/test_api_error_detection_run.py; the plan does not change it

## Pre-check

- 1 task; files and symbols named by it exist; no unnamed dependent of the touched symbols.

## What was tried to find the writer of the empty read

- Original attempt log (run 52057226368, attempt 1): the two earlier tests of the same file passed on the same xdist worker, the busy test failed 117 ms after it started, and the later tests of the file passed. So the read was empty for a short time only.
- Ran the shard's 102 test files locally under `strace -f`, filtered to paths holding `api_error_halt`, up to 99 percent of the tests (the last few hung under strace and the run was stopped). All 36 matching calls opened read-only. No write, rename or truncate was seen.
- Limits: local Python and timing differ from the hosted runner; a path opened relative to a directory handle would not match the filter.
- Searched tests for patches of `Path.read_text`, `load_transcript`, `HALT_JSONL` and `ERROR_RECORD_LINE`; none explains it.
- Result: why the read was empty is NOT established.
