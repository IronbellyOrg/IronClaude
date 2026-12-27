argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=94 of=95 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t1-red-20261227T110934Z-b530f2b4.log sha256=b530f2b455a8b9d82ec95eee24fe5036144fb7e9153517b864612c44ad7b06ea bytes=7296 lines=95 redactions=0
@@ raw 2-95 sha256=0783c10cee2d310a67ca7685297fff83537189f6e4c007c10537d4dedb3b1c7b
==================================== ERRORS ====================================
_ ERROR at setup of test_the_confined_command_has_no_network_the_mounts_and_no_variable_of_this_machine _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_tree_inside_this_checkout_is_refused_and_nothing_starts _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
________ ERROR at setup of test_without_a_docker_program_nothing_starts ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
__ ERROR at setup of test_a_container_that_cannot_start_raises_and_is_removed __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_time_limit_removes_the_container_and_gives_no_result _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_result_that_is_not_a_small_regular_file_is_no_result[a link] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_result_that_is_not_a_small_regular_file_is_no_result[a folder] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_result_that_is_not_a_small_regular_file_is_no_result[over 1 MiB] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_result_that_is_not_a_small_regular_file_is_no_result[a pipe] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
_ ERROR at setup of test_a_result_that_is_not_a_small_regular_file_is_no_result[no file] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:31: in docker
    monkeypatch.setattr(score.shutil, "which", lambda name: "docker")
                        ^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'shutil'
=================================== FAILURES ===================================
________ test_a_host_path_through_a_link_is_refused[a linked test file] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:105: in test_a_host_path_through_a_link_is_refused
    score.unlinked(root, rel)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'unlinked'
_________ test_a_host_path_through_a_link_is_refused[a linked parent] __________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:105: in test_a_host_path_through_a_link_is_refused
    score.unlinked(root, rel)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'unlinked'
____________ test_a_host_path_through_a_link_is_refused[a step out] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:105: in test_a_host_path_through_a_link_is_refused
    score.unlinked(root, rel)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'unlinked'
___________ test_a_host_path_through_a_link_is_refused[a link loop] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:105: in test_a_host_path_through_a_link_is_refused
    score.unlinked(root, rel)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'unlinked'
________ test_the_experiment_collects_nothing_under_frozen_and_private _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:112: in test_the_experiment_collects_nothing_under_frozen_and_private
    assert {"frozen", "private"} <= set(conftest.collect_ignore)
                                        ^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'conftest' has no attribute 'collect_ignore'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_path_through_a_link_is_refused[a linked test file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_path_through_a_link_is_refused[a linked parent]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_path_through_a_link_is_refused[a step out]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_path_through_a_link_is_refused[a link loop]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_experiment_collects_nothing_under_frozen_and_private
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_confined_command_has_no_network_the_mounts_and_no_variable_of_this_machine
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_tree_inside_this_checkout_is_refused_and_nothing_starts
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_without_a_docker_program_nothing_starts
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_container_that_cannot_start_raises_and_is_removed
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_time_limit_removes_the_container_and_gives_no_result
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_result_that_is_not_a_small_regular_file_is_no_result[a link]
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_result_that_is_not_a_small_regular_file_is_no_result[a folder]
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_result_that_is_not_a_small_regular_file_is_no_result[over 1 MiB]
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_result_that_is_not_a_small_regular_file_is_no_result[a pipe]
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_result_that_is_not_a_small_regular_file_is_no_result[no file]
5 failed, 1 skipped, 10 errors in 18.50s
