argv: uv run pytest tests/pr_submit -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=60 truncated=no
raw: .dev/evidence/TASK-WF-part4Source-20261227-223113/t2-test-20261227T224313Z-e28e98d2.log sha256=e28e98d2f8fd3d3a7384848f3445331e724988decafcd9d738f3af7e428278e5 bytes=5125 lines=60 redactions=0
@@ raw 43-51 sha256=fb73e041b5749d9f47b66ac0aabfdb5249394070dd46cb156d1b68bec63e76e0
=================================== FAILURES ===================================
_____________________ test_tn50_core_pure_no_gh_git_tokens _____________________
tests/pr_submit/test_static_grep.py:149: in test_tn50_core_pure_no_gh_git_tokens
    assert not offenders, "gh/git tokens in core-pure files:\n" + "\n".join(offenders)
E   AssertionError: gh/git tokens in core-pure files:
E     src/superclaude/pr_submit/fsm.py:659: and ssh remote URLs, with or without a trailing ``.git``. The host name is not
E     src/superclaude/pr_submit/fsm.py:663: separator, and ``repo`` must be followed by end-of-string or ``.git``
E     src/superclaude/pr_submit/fsm.py:681: if rest in ("", ".git"):
E   assert not ['src/superclaude/pr_submit/fsm.py:659: and ssh remote URLs, with or without a trailing ``.git``. The host name is not...epo`` must be followed by end-of-string or ``.git``', 'src/superclaude/pr_submit/fsm.py:681: if rest in ("", ".git"):']
@@ raw 58-60 sha256=1608311eeb7bc2d1590b69814ba4d2c3678c50136e4e9c1a77f1f339f4fd3af7
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens
1 failed, 3016 passed, 1 skipped, 6 xfailed, 1 warning in 83.11s (0:01:23)
