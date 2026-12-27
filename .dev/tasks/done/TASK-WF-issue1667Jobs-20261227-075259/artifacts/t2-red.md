argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=31 of=32 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t2-red-20261227T081613Z-a7124783.log sha256=a71247835413521bef01bfef98c47841805d77bbe64431d44c92777a864a8973 bytes=2609 lines=32 redactions=0
@@ raw 2-32 sha256=1dcfc818814ffc400a4e0853d599c6153709f48f0b74802446bf75a8cdaba7ef
=================================== FAILURES ===================================
______________ test_the_setup_patch_is_in_the_one_commit[J2-True] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:26: in test_the_setup_patch_is_in_the_one_commit
    box = build(tmp_path, JOBS / name)[1]()
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:16: in <lambda>
    return world, lambda: sandbox.build(job_dir, "HEAD", None, "http://127.0.0.1:9", live=False, **keywords)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:97: in build
    _make_repo(box, Path(job_dir))
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:120: in _make_repo
    shutil.copy(job_dir / "ISSUE.md", box.repo / "ISSUE.md")
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:435: in copy
    copyfile(src, dst, follow_symlinks=follow_symlinks)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:260: in copyfile
    with open(src, 'rb') as fsrc:
         ^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md'
___________ test_a_setup_patch_that_does_not_apply_leaves_no_folder ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:39: in test_a_setup_patch_that_does_not_apply_leaves_no_folder
    shutil.copy(JOBS / "J2" / "ISSUE.md", job / "ISSUE.md")
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:435: in copy
    copyfile(src, dst, follow_symlinks=follow_symlinks)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:260: in copyfile
    with open(src, 'rb') as fsrc:
         ^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py::test_the_setup_patch_is_in_the_one_commit[J2-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py::test_a_setup_patch_that_does_not_apply_leaves_no_folder
2 failed, 1 passed in 4.45s
