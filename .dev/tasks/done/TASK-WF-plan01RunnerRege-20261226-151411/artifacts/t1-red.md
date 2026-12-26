argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=58 of=59 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t1-red-20261226T152149Z-278eec72.log sha256=278eec723601f20b898b782e613ed0a25ce2769b904883512127f35eda5542f3 bytes=4499 lines=59 redactions=0
@@ raw 2-59 sha256=577440ba19bc9ccabbee26241c727c2fa604e8702787019916444e677c985989
=================================== FAILURES ===================================
___________________ test_repo_holds_exactly_the_named_files ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:39: in test_repo_holds_exactly_the_named_files
    assert found == FILES
E   AssertionError: assert set() == {'Makefile', ...tore.py', ...}
E     
E     Extra items in the right set:
E     'Makefile'
E     'suite/README.md'
E     'report.py'
E     'tests/__init__.py'
E     'dates.py'...
E     
E     ...Full output truncated, use '-vv' to show
_________________ test_code_is_small_and_standard_library_only _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:43: in test_code_is_small_and_standard_library_only
    lines = sum(len((REPO / name).read_text().splitlines()) for name in CODE)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:43: in <genexpr>
    lines = sum(len((REPO / name).read_text().splitlines()) for name in CODE)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/repo/store.py'
_____________ test_visible_tests_and_visible_check_pass_in_a_copy ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:59: in test_visible_tests_and_visible_check_pass_in_a_copy
    shutil.copytree(REPO, repo, ignore=SKIP)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:598: in copytree
    with os.scandir(src) as itr:
         ^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/repo'
_____________________ test_list_has_no_overdue_option_yet ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:72: in test_list_has_no_overdue_option_yet
    shutil.copytree(REPO, repo, ignore=SKIP)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:598: in copytree
    with os.scandir(src) as itr:
         ^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/repo'
________________ test_suite_collection_skips_repo_and_kept_runs ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py:83: in test_suite_collection_skips_repo_and_kept_runs
    shutil.copy(REPO / "tests" / "test_shelf.py", kept / "test_shelf.py")
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:435: in copy
    copyfile(src, dst, follow_symlinks=follow_symlinks)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:260: in copyfile
    with open(src, 'rb') as fsrc:
         ^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/repo/tests/test_shelf.py'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py::test_repo_holds_exactly_the_named_files
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py::test_code_is_small_and_standard_library_only
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py::test_visible_tests_and_visible_check_pass_in_a_copy
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py::test_list_has_no_overdue_option_yet
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_shelf_repo.py::test_suite_collection_skips_repo_and_kept_runs
5 failed, 1 passed in 0.16s
