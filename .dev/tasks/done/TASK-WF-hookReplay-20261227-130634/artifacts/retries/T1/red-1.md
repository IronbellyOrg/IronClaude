argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=153 of=158 truncated=no
raw: .dev/evidence/TASK-WF-hookReplay-20261227-130634/red-1-20261227T131316Z-61078d90.log sha256=61078d90977180b5e2637e09e4a20b1364fa5e835fd76945038c72b642e96c17 bytes=11910 lines=158 redactions=0
@@ raw 6-158 sha256=c9d2c22e4a35e344d7cc1a3b245a5253b8026519fb313e0aacbd0961898c1b34
==================================== ERRORS ====================================
________________ ERROR at setup of test_answers[exit 2-refused] ________________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_answers[echo '{"decision": "block", "reason": "no"}'-refused] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_answers[echo '{"hookSpecificOutput": {"permissionDecision": "deny"}}'-refused] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________________ ERROR at setup of test_answers[exit 0-allowed] ________________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_________________ ERROR at setup of test_answers[exit 1-error] _________________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________________ ERROR at setup of test_answers[sleep 9-error] _________________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________ ERROR at setup of test_answers[no_such_program; exit 0-error] _________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_______ ERROR at setup of test_answers[no_such_program; exit 2-refused] ________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________ ERROR at setup of test_a_link_and_an_escaping_path_are_refused ________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_________ ERROR at setup of test_the_hook_sees_nothing_of_this_session _________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_the_first_guard[orca skills get orchestration-True-refused] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
___________ ERROR at setup of test_the_first_guard[ls-True-allowed] ____________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
______ ERROR at setup of test_the_first_guard[claude -p x-False-allowed] _______
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_______ ERROR at setup of test_the_first_guard[claude -p x-True-refused] _______
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
___ ERROR at setup of test_the_current_hooks_change_nothing_outside_the_box ____
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
____ ERROR at setup of test_twelve_commands_with_one_message_make_one_flag _____
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
______________ ERROR at setup of test_two_messages_make_two_flags ______________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_the_same_version_gives_no_flag_and_says_what_that_means _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_an_error_on_one_side_is_a_flag[-rm*) echo 'boom' >&2; exit 1 ;;-hook_error-boom] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_an_error_on_one_side_is_a_flag[rm*) echo 'old crash' >&2; exit 1 ;;-rm*) echo 'no removing' >&2; exit 2 ;;-refused_after_error-old crash] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________ ERROR at setup of test_errors_on_both_sides_leave_the_case_out ________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_______ ERROR at setup of test_a_declared_refusal_is_flagged_and_marked ________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_____ ERROR at setup of test_without_a_launch_record_the_case_is_left_out ______
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_every_control_passes_on_the_current_hooks[launch-level-guard.sh] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_every_control_passes_on_the_current_hooks[block-bare-python.sh] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_every_control_passes_on_the_current_hooks[require-orca-worktree-agent.sh] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_every_control_passes_on_the_current_hooks[block-detached-background.sh] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_ ERROR at setup of test_every_control_passes_on_the_current_hooks[launch-job-identity.sh] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
________________ ERROR at setup of test_the_two_freeze_controls ________________
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
_______ ERROR at setup of test_every_src_import_is_listed_for_the_freeze _______
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:18: in check
    from hook_replay import check
E   ModuleNotFoundError: No module named 'hook_replay'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[exit 2-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[echo '{"decision": "block", "reason": "no"}'-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[echo '{"hookSpecificOutput": {"permissionDecision": "deny"}}'-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[exit 0-allowed]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[exit 1-error]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[sleep 9-error]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[no_such_program; exit 0-error]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_answers[no_such_program; exit 2-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_a_link_and_an_escaping_path_are_refused
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_hook_sees_nothing_of_this_session
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_first_guard[orca skills get orchestration-True-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_first_guard[ls-True-allowed]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_first_guard[claude -p x-False-allowed]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_first_guard[claude -p x-True-refused]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_current_hooks_change_nothing_outside_the_box
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_twelve_commands_with_one_message_make_one_flag
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_two_messages_make_two_flags
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_same_version_gives_no_flag_and_says_what_that_means
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_an_error_on_one_side_is_a_flag[-rm*) echo 'boom' >&2; exit 1 ;;-hook_error-boom]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_an_error_on_one_side_is_a_flag[rm*) echo 'old crash' >&2; exit 1 ;;-rm*) echo 'no removing' >&2; exit 2 ;;-refused_after_error-old crash]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_errors_on_both_sides_leave_the_case_out
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_a_declared_refusal_is_flagged_and_marked
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_without_a_launch_record_the_case_is_left_out
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_control_passes_on_the_current_hooks[launch-level-guard.sh]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_control_passes_on_the_current_hooks[block-bare-python.sh]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_control_passes_on_the_current_hooks[require-orca-worktree-agent.sh]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_control_passes_on_the_current_hooks[block-detached-background.sh]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_control_passes_on_the_current_hooks[launch-job-identity.sh]
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_the_two_freeze_controls
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_every_src_import_is_listed_for_the_freeze
30 errors in 0.96s
