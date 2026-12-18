8803e18db63e490f0bf6ba9c2db793918725fbc5
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family test-matrix-gap
defect form: a cell of the matrix "each mode with a good block, a bad block and `stop_hook_active` true with a bad block" has no test
command: grep -n -F -e "active=True" -e "stop_hook_active" tests/hooks/test_ask_format_check.py
before: tests/hooks/test_ask_format_check.py:157 (the payload builder), :161 (the payload field), :336 (enforce only), :349-355 (subagent-stop); no stop test with `stop_hook_active` true runs in `off`, `log` or `warn`
coupled sites: `test_enforce_never_blocks_a_stop_when_stop_hook_active_is_true` (tests/hooks/test_ask_format_check.py:334), `test_stop_with_a_bad_block_only_logs_in_log_and_warn` (tests/hooks/test_ask_format_check.py:321), `test_stop_with_a_good_block_prints_nothing` (tests/hooks/test_ask_format_check.py:343); the good-block cell for `off` is covered by `test_the_variable_off_ends_the_run_before_anything`
after: tests/hooks/test_ask_format_check.py:161 340 344 368 (a stop test with `stop_hook_active` true and a bad block now runs in off, log, warn and enforce; a stop test with a good block now runs in off too)
