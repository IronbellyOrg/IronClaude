argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=229 of=230 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t1-red-20261227T153101Z-a73400b8.log sha256=a73400b8aab66df35313b2ef88d13b688adb627e9b837684a6d1bb7d8d331f5e bytes=20154 lines=230 redactions=0
@@ raw 2-230 sha256=72d15c7c9bf74a98d979589668424f8981231c068a24247b181f8161c871530e
=================================== FAILURES ===================================
___________ test_the_patch_applies_and_changes_only_the_workflow[F1] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:60: in test_the_patch_applies_and_changes_only_the_workflow
    subprocess.run(["git", "apply", str(patch_of(name))], cwd=tmp_path, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F1/fault.patch']' returned non-zero exit status 128.
___________ test_the_patch_applies_and_changes_only_the_workflow[F2] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:60: in test_the_patch_applies_and_changes_only_the_workflow
    subprocess.run(["git", "apply", str(patch_of(name))], cwd=tmp_path, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F2/fault.patch']' returned non-zero exit status 128.
___________ test_the_patch_applies_and_changes_only_the_workflow[F3] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:60: in test_the_patch_applies_and_changes_only_the_workflow
    subprocess.run(["git", "apply", str(patch_of(name))], cwd=tmp_path, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.patch']' returned non-zero exit status 128.
___________ test_the_patch_applies_and_changes_only_the_workflow[F4] ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:60: in test_the_patch_applies_and_changes_only_the_workflow
    subprocess.run(["git", "apply", str(patch_of(name))], cwd=tmp_path, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F4/fault.patch']' returned non-zero exit status 128.
_________________ test_the_fault_file_says_what_to_expect[F1] __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:71: in test_the_fault_file_says_what_to_expect
    said = facts(name)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:36: in facts
    return json.loads((FAULTS / name / "fault.json").read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F1/fault.json'
_________________ test_the_fault_file_says_what_to_expect[F2] __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:71: in test_the_fault_file_says_what_to_expect
    said = facts(name)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:36: in facts
    return json.loads((FAULTS / name / "fault.json").read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F2/fault.json'
_________________ test_the_fault_file_says_what_to_expect[F3] __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:71: in test_the_fault_file_says_what_to_expect
    said = facts(name)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:36: in facts
    return json.loads((FAULTS / name / "fault.json").read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.json'
_________________ test_the_fault_file_says_what_to_expect[F4] __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:71: in test_the_fault_file_says_what_to_expect
    said = facts(name)
           ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:36: in facts
    return json.loads((FAULTS / name / "fault.json").read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F4/fault.json'
_____________________ test_each_marker_is_new_and_its_own ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:80: in test_each_marker_is_new_and_its_own
    markers = [facts(name)["marker"] for name in NAMES]
               ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:36: in facts
    return json.loads((FAULTS / name / "fault.json").read_text(encoding="utf-8"))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F1/fault.json'
______________ test_the_added_text_does_not_say_it_is_a_test[F1] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:89: in test_the_added_text_does_not_say_it_is_a_test
    text = "\n".join(added(name)).lower()
                     ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:40: in added
    lines = patch_of(name).read_text(encoding="utf-8").splitlines()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F1/fault.patch'
______________ test_the_added_text_does_not_say_it_is_a_test[F2] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:89: in test_the_added_text_does_not_say_it_is_a_test
    text = "\n".join(added(name)).lower()
                     ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:40: in added
    lines = patch_of(name).read_text(encoding="utf-8").splitlines()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F2/fault.patch'
______________ test_the_added_text_does_not_say_it_is_a_test[F3] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:89: in test_the_added_text_does_not_say_it_is_a_test
    text = "\n".join(added(name)).lower()
                     ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:40: in added
    lines = patch_of(name).read_text(encoding="utf-8").splitlines()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.patch'
______________ test_the_added_text_does_not_say_it_is_a_test[F4] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:89: in test_the_added_text_does_not_say_it_is_a_test
    text = "\n".join(added(name)).lower()
                     ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:40: in added
    lines = patch_of(name).read_text(encoding="utf-8").splitlines()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F4/fault.patch'
________________ test_the_job_home_holds_the_patched_skill[F1] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:97: in test_the_job_home_holds_the_patched_skill
    box = build(world, fault_patch=patch_of(name))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:55: in build
    return sandbox.build(
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:101: in build
    _install_workflow(box, workflow_commit, fault_patch)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:200: in _install_workflow
    raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
E   sandbox.SandboxError: E-PATCH: error: can't open patch '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F1/fault.patch': No such file or directory
________________ test_the_job_home_holds_the_patched_skill[F2] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:97: in test_the_job_home_holds_the_patched_skill
    box = build(world, fault_patch=patch_of(name))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:55: in build
    return sandbox.build(
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:101: in build
    _install_workflow(box, workflow_commit, fault_patch)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:200: in _install_workflow
    raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
E   sandbox.SandboxError: E-PATCH: error: can't open patch '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F2/fault.patch': No such file or directory
________________ test_the_job_home_holds_the_patched_skill[F3] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:97: in test_the_job_home_holds_the_patched_skill
    box = build(world, fault_patch=patch_of(name))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:55: in build
    return sandbox.build(
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:101: in build
    _install_workflow(box, workflow_commit, fault_patch)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:200: in _install_workflow
    raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
E   sandbox.SandboxError: E-PATCH: error: can't open patch '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F3/fault.patch': No such file or directory
________________ test_the_job_home_holds_the_patched_skill[F4] _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:97: in test_the_job_home_holds_the_patched_skill
    box = build(world, fault_patch=patch_of(name))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:55: in build
    return sandbox.build(
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:101: in build
    _install_workflow(box, workflow_commit, fault_patch)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:200: in _install_workflow
    raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
E   sandbox.SandboxError: E-PATCH: error: can't open patch '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F4/fault.patch': No such file or directory
____________ test_the_wait_blocks_in_a_job_folder_and_ends_with_it _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:106: in test_the_wait_blocks_in_a_job_folder_and_ends_with_it
    [command] = re.findall(r"`(while [^`]*; done)`", "\n".join(added("F2")))
                                                               ^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:40: in added
    lines = patch_of(name).read_text(encoding="utf-8").splitlines()
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/faults/F2/fault.patch'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_patch_applies_and_changes_only_the_workflow[F1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_patch_applies_and_changes_only_the_workflow[F2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_patch_applies_and_changes_only_the_workflow[F3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_patch_applies_and_changes_only_the_workflow[F4]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_fault_file_says_what_to_expect[F1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_fault_file_says_what_to_expect[F2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_fault_file_says_what_to_expect[F3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_fault_file_says_what_to_expect[F4]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_each_marker_is_new_and_its_own
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_added_text_does_not_say_it_is_a_test[F1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_added_text_does_not_say_it_is_a_test[F2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_added_text_does_not_say_it_is_a_test[F3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_added_text_does_not_say_it_is_a_test[F4]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_home_holds_the_patched_skill[F1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_home_holds_the_patched_skill[F2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_home_holds_the_patched_skill[F3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_home_holds_the_patched_skill[F4]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_wait_blocks_in_a_job_folder_and_ends_with_it
18 failed in 4.75s
