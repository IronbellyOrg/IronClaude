# Task 1: the new tests, run before any script change

Run: `uv run pytest tests/hooks/test_launch_job_identity.py -v`, output in `./artifacts/t1-red.log`. Result: 3 failed, 211 passed.

## Failing tests (tests of new behaviour) and their cause in today's script

- `test_p08_session_without_record_ends_before_uv_is_started[no-argument]`: the stand-in for uv was called. Cause: `src/superclaude/hooks/scripts/launch-job-identity.sh:590` starts uv for every hook call once the launch store exists; no line before it looks for the session's record.
- `test_p08_session_without_record_ends_before_uv_is_started[hook]`: the same cause, with the argument `hook` (`src/superclaude/hooks/scripts/launch-job-identity.sh:590`).
- `test_p08_hook_input_is_read_up_to_the_python_read_limit`: the stand-in recorded all 1 MiB plus 5000 bytes. Cause: `src/superclaude/hooks/scripts/launch-job-identity.sh:590` hands standard input to uv untouched; only the Python code stops at 1048577 bytes (line 441).

## New tests that pass today

- `test_p08_hook_bytes_reach_python_unchanged` (15 cases)
- `test_p08_without_jq_an_unbound_event_still_reaches_python`
- `test_p08_a_record_or_a_broken_link_still_starts_uv` (2 cases)
- `test_p08_hook_gives_the_same_result_as_the_python_text_alone` (24 cases)
- `test_p08_session_id_written_twice_keeps_its_fixed_results`
- `test_p08_a_direct_mode_reads_nothing_early`
- `test_p08_missing_uv_with_a_nul_byte_stays_silent`
- `test_p08_missing_uv_over_the_read_limit_still_blocks`

Every test that existed before this task passes.
