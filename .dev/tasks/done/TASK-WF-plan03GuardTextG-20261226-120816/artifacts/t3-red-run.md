argv: uv run pytest tests/hooks/test_launch_level_guard.py tests/skills/test_issue_orca_worktree.py -q -p no:cacheprovider -rf --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=74 of=149 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/t3-red-run-20261226T124423Z-38d146d0.log sha256=38d146d0aceed2584c35695dfc12829ca4c3339b3959a6d0ce048da4468ec7b0 bytes=19142 lines=149 redactions=0
@@ raw 70-123 sha256=af93d3279b915e8e71bf05bd470dd62621100846f0e926ecc0c86fec07fde4b1
=================================== FAILURES ===================================
E   AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:291: AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert 0 == 2
     +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:935: AssertionError: assert 0 == 2
E   AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:4963: AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio14/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio15/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio16/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio17/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: assert ('launched' == 'failed'
      
      - failed
      + launched)
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1893: AssertionError: assert ('launched' == 'failed'
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio19/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/test_ir4_each_failing_conditio20/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2743/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   assert 'launch-level-guard-version: 8' in "/tmp/pytest-of-coder/pytest-2743/test_ir4_rejects_pre_integrati0/home/.claude/hooks/launch-level-guard.sh is installed but stale: it lacks the line '# launch-level-guard-version: 7' (run superclaude install --force to replace it)"
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:2508: assert 'launch-level-guard-version: 8' in "/tmp/pytest-of-coder/pytest-2743/test_ir4_rejects_pre_integrati0/home/.claude/hooks/launch-level-guard.sh is installed but stale: it lacks the line '# launch-level-guard-version: 7' (run superclaude install --force to replace it)"
@@ raw 130-149 sha256=d9fca34a666716c7b93ffe72d7a125aba81eeb026f88a21a7a8824dd58854f2b
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard.py::test_script_is_executable_with_version_line
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-0-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-W]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-F]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_word_outside_command_position-1-FS]
FAILED tests/hooks/test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-five]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-four]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-one]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-seven]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-six]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-three]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_rejects_pre_integration_guard_version
18 failed, 4909 passed, 1 warning in 248.12s (0:04:08)
