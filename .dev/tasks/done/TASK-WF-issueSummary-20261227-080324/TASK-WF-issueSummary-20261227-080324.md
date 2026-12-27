---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-080324
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Make an empty retained-transcript read name itself in the recovery tests

Source: ./source.md
Goal: When the retained halt transcript reads as empty, the recovery test fails with a message that names the file and its state, instead of a bare IndexError.

## Constraints

- Do not skip, loosen or retry any test, do not lengthen any wait, and do not substitute a default timestamp.
- Do not edit the retained fixtures under tests/skills/fixtures/api_error_halt/.
- Why the hosted read was empty is not established (see ./artifacts/codegraph-grounding.md). Do not claim it is, in code, tests or the pull request. The pull request refers to the issue and does not close it. Both criteria are only partly met: the raising line is named but not why the read was empty, and the new test checks the clearer message, not a fix for that cause, so the intermittent failure can still happen (R1:M1).
- Change only tests/skills/test_api_error_recovery_run.py.

## Phase 1: Name the empty read

## Task 1: Fail loudly, with file state, when the retained transcript has no entries

Covers: REQ-1966001, REQ-1966002

In tests/skills/test_api_error_recovery_run.py, the IndexError is raised at line 37: `error_time()` takes the last item of the list `sim.load_transcript` returns, and the list was empty. `incident_id()` (line 221) does the same read. Add one helper that both use. It returns the last entry, and when there is none it raises AssertionError naming the path of `fw.HALT_JSONL`, its size in bytes and its modification time, so a repeat on a hosted shard shows its state just after the read; a non-zero size does not rule out that it was briefly empty or held only blank lines (R1:M2). Read once: no retry, no fallback. Add one regression test that points `fw.HALT_JSONL` at an empty temporary file with monkeypatch and expects that message from `clock_file`.

Acceptance criteria:
- With the retained transcript empty, `clock_file` raises AssertionError whose message holds the file path, the size 0 and the modification time.
- The new regression test fails on the unchanged helper code with IndexError and passes after the change.
- `error_time()` still returns the same value for its callers: `clock_file`, `session` and the first worker test. `incident_id()` still returns the incident id.
- `uv run pytest tests/skills/test_api_error_recovery_run.py -q` passes, and `test_busy_stand_in_worker_never_reads_input` keeps its assertions unchanged.
