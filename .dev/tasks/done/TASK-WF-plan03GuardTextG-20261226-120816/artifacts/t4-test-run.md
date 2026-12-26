argv: uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_registration.py tests/hooks/test_launch_level_guard_speed.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_worker.py tests/skills/test_issue_orca_worktree.py tests/skills/test_confirmation_channels.py -q -p no:cacheprovider -rf --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=154 of=237 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/t4-test-run-20261226T125535Z-1cbc360a.log sha256=1cbc360a566d402d97397e443e59058007d1563e6b8af92141dd74d6d0771adf bytes=29800 lines=237 redactions=0
@@ raw 78-191 sha256=b36e222b8873086d508375b3af02bd0497d32fca9dd3fda35102a159bb115a68
=================================== FAILURES ===================================
E   AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:291: AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
E   AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py:4963: AssertionError: assert '# launch-level-guard-version: 8' in ['#!/bin/bash', '# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.', '# Design: docs/designs/sc-issue-lau...Failure. Only a session that the', '# claim script launched (a valid top-level session_id bound in the store) is', ...]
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
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio14/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio15/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio16/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio17/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: assert ('launched' == 'failed'
      
      - failed
      + launched)
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1893: AssertionError: assert ('launched' == 'failed'
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio19/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
    assert 'launch-level-guard-version: 8' in 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/test_ir4_each_failing_conditio20/home...s started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)'
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:1899: AssertionError: ('launch-level-guard-version: 8', 'the launch-level guard would not be effective: /tmp/pytest-of-coder/pytest-2745/tes... started; fix each condition named above (most are fixed by running superclaude install), then claim the issue again)')
E   assert 'launch-level-guard-version: 8' in "/tmp/pytest-of-coder/pytest-2745/test_ir4_rejects_pre_integrati0/home/.claude/hooks/launch-level-guard.sh is installed but stale: it lacks the line '# launch-level-guard-version: 7' (run superclaude install --force to replace it)"
/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/skills/test_issue_orca_worktree.py:2508: assert 'launch-level-guard-version: 8' in "/tmp/pytest-of-coder/pytest-2745/test_ir4_rejects_pre_integrati0/home/.claude/hooks/launch-level-guard.sh is installed but stale: it lacks the line '# launch-level-guard-version: 7' (run superclaude install --force to replace it)"
@@ raw 198-237 sha256=cbf278bc0822bc2711dadcc956b3fc187d335d46507b241f0cbf1a721e8183ba
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard.py::test_script_is_executable_with_version_line
FAILED tests/hooks/test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && echo x >> config-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && echo x >> config-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && echo x >> config-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && echo x >> config-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd /repo/.git && mv hooks old-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd /repo/.git && mv hooks old-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd /repo/.git && mv hooks old-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd /repo/.git && mv hooks old-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[pushd .git; cp /tmp/x hooks/-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[pushd .git; cp /tmp/x hooks/-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[pushd .git; cp /tmp/x hooks/-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[pushd .git; cp /tmp/x hooks/-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && ls-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && ls-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && ls-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .git && ls-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd -P .git && ls-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd -P .git && ls-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd -P .git && ls-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd -P .git && ls-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .GIT && ls-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .GIT && ls-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .GIT && ls-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd .GIT && ls-FS]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd sub/.git/info && ls-W]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd sub/.git/info && ls-WA]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd sub/.git/info && ls-F]
FAILED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_into_git_folder_is_tamper[cd sub/.git/info && ls-FS]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-five]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-four]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-one]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-seven]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-six]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-three]
FAILED tests/skills/test_issue_orca_worktree.py::test_ir4_rejects_pre_integration_guard_version
38 failed, 5490 passed, 1 warning in 511.58s (0:08:31)
