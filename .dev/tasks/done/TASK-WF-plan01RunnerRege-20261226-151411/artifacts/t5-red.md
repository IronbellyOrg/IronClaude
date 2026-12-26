argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=74 of=75 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t5-red-20261226T154229Z-ddbd1ecf.log sha256=ddbd1ecf22c57ca9b8b8694c7c2c670a7632739ec263e9c2875a0aee910bbe94 bytes=5501 lines=75 redactions=0
@@ raw 2-75 sha256=6fc2331cd9771c81113b6ace0a7b54d27545120a085558a46acb402a3208214e
==================================== ERRORS ====================================
__ ERROR at setup of test_commands_and_skills_are_laid_out_as_an_install_does __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
___ ERROR at setup of test_every_agent_inherits_its_model_except_the_grader ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
___________ ERROR at setup of test_no_skill_or_command_grants_tools ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
_____ ERROR at setup of test_the_fault_patch_reaches_the_installed_command _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
_________ ERROR at setup of test_the_starter_runs_the_code_of_the_copy _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
___ ERROR at setup of test_the_interpreter_imports_superclaude_from_the_copy ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
_ ERROR at setup of test_a_session_file_quotes_the_marker_of_the_patched_copy __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:37: in patched
    world.box = build(world, fault_patch=write_patch(tmp))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
=================================== FAILURES ===================================
_______________ test_a_patch_that_does_not_apply_stops_the_build _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:75: in test_a_patch_that_does_not_apply_stops_the_build
    build(world, fault_patch=write_patch(tmp_path, "a line the file does not hold\n"))
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
________________________ test_a_second_patch_is_refused ________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:84: in test_a_second_patch_is_refused
    build(world, fault_patch=[patch, patch])
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:54: in build
    return sandbox.build(
E   TypeError: build() got multiple values for argument 'fault_patch'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_patch_that_does_not_apply_stops_the_build
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_second_patch_is_refused
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_commands_and_skills_are_laid_out_as_an_install_does
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_every_agent_inherits_its_model_except_the_grader
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_no_skill_or_command_grants_tools
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_the_fault_patch_reaches_the_installed_command
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_the_starter_runs_the_code_of_the_copy
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_the_interpreter_imports_superclaude_from_the_copy
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_session_file_quotes_the_marker_of_the_patched_copy
2 failed, 7 errors in 1.87s
