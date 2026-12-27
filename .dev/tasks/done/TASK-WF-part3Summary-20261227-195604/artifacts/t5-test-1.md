argv: uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py tests/skills/test_issue_handoff_agreement.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=22 truncated=no
raw: .dev/evidence/TASK-WF-part3Summary-20261227-195604/t5-test-1-20261227T202123Z-9e2a378c.log sha256=9e2a378ce4f0d85e2fdc01993bac2268ecf2eeab20813e72670ee880dc1432f7 bytes=1965 lines=22 redactions=0
@@ raw 7-13 sha256=eb833aeccd95e22f6770717a5e28b38ba11e17b91a5f1f5138f6a637930f0b0d
=================================== FAILURES ===================================
______ test_the_owned_l2_line_names_the_version_and_every_refused_branch _______
tests/skills/test_issue_orca_worktree.py:3763: in test_the_owned_l2_line_names_the_version_and_every_refused_branch
    assert line.startswith("L2 pre-push: owned ")
E   AssertionError: assert False
E    +  where False = <built-in method startswith of str object at 0x7cd2dcaa6b30>('L2 pre-push: owned ')
E    +    where <built-in method startswith of str object at 0x7cd2dcaa6b30> = 'L2 pre-push: absent (no pre-push hook; the limits are enforced by the L1 guard only)'.startswith
@@ raw 20-22 sha256=c1f32f6d63efbe258f042e3c13d32220e44be97e73406c7edf8badc54662e66d
=========================== short test summary info ============================
FAILED tests/skills/test_issue_orca_worktree.py::test_the_owned_l2_line_names_the_version_and_every_refused_branch
1 failed, 366 passed, 2 skipped, 1 warning in 85.63s (0:01:25)
