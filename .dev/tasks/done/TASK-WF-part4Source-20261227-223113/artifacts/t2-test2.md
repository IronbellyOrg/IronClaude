argv: uv run pytest tests/pr_submit -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=58 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/t2-test2-20261227T224453Z-ce5b4137.log sha256=ce5b413705c27414191fd0f79dfdcb3c04c67555b4fca5a404a92bd6b2eb8050 bytes=4704 lines=58 redactions=0
@@ raw 43-49 sha256=9fc0de7d93c9b97668d0b89603b9e4d5374e390e649c1edbce3c2cf37e72a78a
=================================== FAILURES ===================================
_____________________ test_tn50_core_pure_no_gh_git_tokens _____________________
tests/pr_submit/test_static_grep.py:149: in test_tn50_core_pure_no_gh_git_tokens
    assert not offenders, "gh/git tokens in core-pure files:\n" + "\n".join(offenders)
E   AssertionError: gh/git tokens in core-pure files:
E     src/superclaude/pr_submit/fsm.py:56: _VCS_SUFFIX = ".git"
E   assert not ['src/superclaude/pr_submit/fsm.py:56: _VCS_SUFFIX = ".git"']
@@ raw 56-58 sha256=0e1518392e29986c0962ae322d4eb73a3b08746bf06dd68498a85030c1368791
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens
1 failed, 3016 passed, 1 skipped, 6 xfailed, 1 warning in 79.98s (0:01:19)
