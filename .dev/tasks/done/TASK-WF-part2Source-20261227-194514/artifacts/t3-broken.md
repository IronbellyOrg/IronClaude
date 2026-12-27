# The two renamed or rewritten tests fail when broken

- With the asserted sentence removed from the skill text: `tests/pr_submit/test_edge_cases.py::test_misrouted_pr_url_halt_documented` exit 1 (1 failed, 1 warning in 0.23s).

- With the rebuild returns a blank state: `tests/pr_submit/test_monitor_arm.py::test_t230_session_close_midpoll_is_resumable` exit 1 (1 failed, 1 warning in 0.08s).

Both product files were restored byte for byte.
