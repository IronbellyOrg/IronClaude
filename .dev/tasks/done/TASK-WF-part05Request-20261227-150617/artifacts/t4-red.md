argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=90 of=92 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/t4-red-20261227T152705Z-941e52fe.log sha256=941e52fe6f30315ae7855e39486e5cd28342e8d0d1102cc2b50bc6c69611089e bytes=7163 lines=92 redactions=0
@@ raw 3-92 sha256=8f188bc28e6999214a54b7976f6d9352169cbbda5067e4364866ca6a1e381a2f
=================================== FAILURES ===================================
__________________ test_each_command_exits_0_when_it_is_done ___________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:467: in test_each_command_exits_0_when_it_is_done
    assert command(made, "freeze", "--study", STUDY) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
_____ test_a_refused_command_and_a_differing_file_exit_1_and_write_no_file _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:478: in test_a_refused_command_and_a_differing_file_exit_1_and_write_no_file
    assert command(made, "verify", "--study", STUDY) == 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
___________ test_wrong_usage_exits_2_and_writes_no_file[arguments0] ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:495: in test_wrong_usage_exits_2_and_writes_no_file
    assert command(made, *arguments) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
___________ test_wrong_usage_exits_2_and_writes_no_file[arguments1] ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:495: in test_wrong_usage_exits_2_and_writes_no_file
    assert command(made, *arguments) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
___________ test_wrong_usage_exits_2_and_writes_no_file[arguments2] ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:495: in test_wrong_usage_exits_2_and_writes_no_file
    assert command(made, *arguments) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
___________ test_wrong_usage_exits_2_and_writes_no_file[arguments3] ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:495: in test_wrong_usage_exits_2_and_writes_no_file
    assert command(made, *arguments) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
_______________ test_unreadable_input_and_any_other_error_exit_2 _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:501: in test_unreadable_input_and_any_other_error_exit_2
    assert command(made, "markers") == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in command
    return freeze.main(list(arguments), tree.repo, tree.experiment)
           ^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'main'
______________________ test_the_script_starts_the_command ______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:518: in test_the_script_starts_the_command
    assert done.returncode == 0 and "check-start" in done.stdout
E   assert (2 == 0)
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1671/.venv/bin/python', '/home/coder/workspa...Claude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/freeze_study.py': [Errno 2] No such file or directory\n").returncode
__ test_no_new_file_names_a_model_family_and_the_documents_name_the_new_files __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:524: in test_no_new_file_names_a_model_family_and_the_documents_name_the_new_files
    assert {path: named(read(path)) for path in changed} == dict.fromkeys(changed, [])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:524: in <dictcomp>
    assert {path: named(read(path)) for path in changed} == dict.fromkeys(changed, [])
                        ^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_purity.py:20: in read
    return (ROOT / path).read_text(encoding="utf-8")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1058: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/freeze_study.py'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_each_command_exits_0_when_it_is_done
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_refused_command_and_a_differing_file_exit_1_and_write_no_file
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_wrong_usage_exits_2_and_writes_no_file[arguments0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_wrong_usage_exits_2_and_writes_no_file[arguments1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_wrong_usage_exits_2_and_writes_no_file[arguments2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_wrong_usage_exits_2_and_writes_no_file[arguments3]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_unreadable_input_and_any_other_error_exit_2
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_the_script_starts_the_command
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_no_new_file_names_a_model_family_and_the_documents_name_the_new_files
9 failed, 72 passed in 2.27s
