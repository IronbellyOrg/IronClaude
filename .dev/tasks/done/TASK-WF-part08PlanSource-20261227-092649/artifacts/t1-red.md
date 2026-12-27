argv: uv run pytest tests/cli/test_install_user_setup.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part08PlanSource-20261227-092649/t1-red-20261227T094118Z-5ed89602.log sha256=5ed89602ba0e07377810a5b04b8e7741fd179129354b234c3055eb6cc9339cc1 bytes=1413 lines=17 redactions=0
@@ raw 3-8 sha256=36a14500da279d4932ccad27f226395984e59d7e37748e65012ce02b144d25e3
=================================== FAILURES ===================================
_________ test_adding_the_skip_prompt_default_warns_with_the_undo_step _________
tests/cli/test_install_user_setup.py:121: in test_adding_the_skip_prompt_default_warns_with_the_undo_step
    (line,) = [part for part in message.splitlines() if _SKIP_PROMPT in part and "⚠️" in part]
    ^^^^^^^
E   ValueError: not enough values to unpack (expected 1, got 0)
@@ raw 15-17 sha256=0edd876e6b2b5a54d899188aec004a1dc1e45c167731b5c6abcd111e6b71cf7f
=========================== short test summary info ============================
FAILED tests/cli/test_install_user_setup.py::test_adding_the_skip_prompt_default_warns_with_the_undo_step
1 failed, 86 passed, 1 warning in 40.58s
