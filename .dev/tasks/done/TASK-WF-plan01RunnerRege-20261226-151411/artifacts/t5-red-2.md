argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=81 of=82 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t5-red-2-20261226T154241Z-ab4ef353.log sha256=ab4ef353cf92eb04f1a2c95b857983d4398587ec5c359e1a95cdedb21f0955a2 bytes=7043 lines=82 redactions=0
@@ raw 2-82 sha256=227b46fd2948fd17e7b1babd967970377108206b6fb84603192e23b1be6a30bc
=================================== FAILURES ===================================
___________ test_commands_and_skills_are_laid_out_as_an_install_does ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:43: in test_commands_and_skills_are_laid_out_as_an_install_does
    assert (claude / "commands/sc/workflow.md").is_file()
E   AssertionError: assert False
E    +  where False = is_file()
E    +    where is_file = (PosixPath('/tmp/pytest-of-coder/pytest-2860/copy0/base/job-05ef6183/home/.claude') / 'commands/sc/workflow.md').is_file
____________ test_every_agent_inherits_its_model_except_the_grader _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:54: in test_every_agent_inherits_its_model_except_the_grader
    assert len(with_header) > 50
E   assert 0 > 50
E    +  where 0 = len([])
____________________ test_no_skill_or_command_grants_tools _____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:64: in test_no_skill_or_command_grants_tools
    assert len(files) > 100
E   assert 0 > 100
E    +  where 0 = len([])
______________ test_the_fault_patch_reaches_the_installed_command ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:69: in test_the_fault_patch_reaches_the_installed_command
    assert SENTENCE in (patched.box.home / ".claude/commands/sc/workflow.md").read_text()
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2860/copy0/base/job-05ef6183/home/.claude/commands/sc/workflow.md'
_______________ test_a_patch_that_does_not_apply_stops_the_build _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:74: in test_a_patch_that_does_not_apply_stops_the_build
    with pytest.raises(sandbox.SandboxError) as caught:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE SandboxError
________________________ test_a_second_patch_is_refused ________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:83: in test_a_second_patch_is_refused
    with pytest.raises(sandbox.SandboxError) as caught:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE SandboxError
____________ test_the_interpreter_imports_superclaude_from_the_copy ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:99: in test_the_interpreter_imports_superclaude_from_the_copy
    assert f'PYTHONPATH="{source}"' in (box.bin / "superclaude").read_text()
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2860/copy0/base/job-05ef6183/bin/superclaude'
__________ test_a_session_file_quotes_the_marker_of_the_patched_copy ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py:117: in test_a_session_file_quotes_the_marker_of_the_patched_copy
    assert done.returncode == 0, done.stderr
E   AssertionError: Traceback (most recent call last):
E       File "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude", line 139, in <module>
E         sys.exit(main())
E                  ^^^^^^
E       File "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude", line 124, in main
E         write_marker_session()
E       File "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude", line 102, in write_marker_session
E         lines = (home / "commands/sc/workflow.md").read_text(encoding="utf-8").splitlines()
E                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       File "/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py", line 1027, in read_text
E         with self.open(mode='r', encoding=encoding, errors=errors) as f:
E              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       File "/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py", line 1013, in open
E         return io.open(self, mode, buffering, encoding, errors, newline)
E                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E     FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-2860/copy0/base/job-05ef6183/home/.claude/commands/sc/workflow.md'
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite...ile or directory: \'/tmp/pytest-of-coder/pytest-2860/copy0/base/job-05ef6183/home/.claude/commands/sc/workflow.md\'\n').returncode
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_commands_and_skills_are_laid_out_as_an_install_does
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_every_agent_inherits_its_model_except_the_grader
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_no_skill_or_command_grants_tools
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_the_fault_patch_reaches_the_installed_command
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_patch_that_does_not_apply_stops_the_build
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_second_patch_is_refused
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_the_interpreter_imports_superclaude_from_the_copy
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py::test_a_session_file_quotes_the_marker_of_the_patched_copy
8 failed, 1 passed in 2.52s
