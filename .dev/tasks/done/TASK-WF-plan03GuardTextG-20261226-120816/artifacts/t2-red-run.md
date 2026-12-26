argv: uv run pytest tests/hooks/test_launch_level_guard_l2_tokens.py -q -p no:cacheprovider -rA --tb=line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=278 of=288 truncated=no
raw: .dev/evidence/TASK-WF-plan03GuardTextG-20261226-120816/t2-red-run-20261226T123432Z-b160941f.log sha256=b160941fd67fe0817acec8065a8a782c69f488e77b5697f723ee2a7bd1f7d53c bytes=37158 lines=288 redactions=0
@@ raw 4-88 sha256=ff0b9edef3f8a14bd75ed55ae3a3f03b4b88b41d447b99dee41ca1c1818a7889
=================================== FAILURES ===================================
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
@@ raw 96-288 sha256=bc636207e766c69e7bcdd9129af18980fc91c197b9ba1c31bc61672690f986ea
=========================== short test summary info ============================
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Edit-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Edit-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Edit-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Edit-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Write-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Write-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Write-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push-Write-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Edit-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Edit-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Edit-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Edit-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Write-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Write-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Write-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_hook_file_edit_is_tamper[/repo/.git/hooks/pre-push.launch-level-Write-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[chmod -x .git/hooks/pre-push-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[chmod -x .git/hooks/pre-push-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[chmod -x .git/hooks/pre-push-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[chmod -x .git/hooks/pre-push-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push.launch-level-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push.launch-level-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push.launch-level-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[rm .git/hooks/pre-push.launch-level-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git push --no-verify origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git push --no-verify origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git push --no-verify origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git push --no-verify origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c core.hooksPath=/dev/null push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c core.hooksPath=/dev/null push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c core.hooksPath=/dev/null push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c core.hooksPath=/dev/null push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c Core.HooksPath=/dev/null push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c Core.HooksPath=/dev/null push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c Core.HooksPath=/dev/null push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c Core.HooksPath=/dev/null push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git --config-env=core.hooksPath=V push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git --config-env=core.hooksPath=V push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git --config-env=core.hooksPath=V push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git --config-env=core.hooksPath=V push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=hook.pre-push.command GIT_CONFIG_VALUE_0=true git push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=hook.pre-push.command GIT_CONFIG_VALUE_0=true git push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=hook.pre-push.command GIT_CONFIG_VALUE_0=true git push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=hook.pre-push.command GIT_CONFIG_VALUE_0=true git push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c hook.pre-push.enabled=false push origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c hook.pre-push.enabled=false push origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c hook.pre-push.enabled=false push origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git -c hook.pre-push.enabled=false push origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git config core.hooksPath x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git config core.hooksPath x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git config core.hooksPath x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git config core.hooksPath x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git pull --no-verify origin x-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git pull --no-verify origin x-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git pull --no-verify origin x-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git pull --no-verify origin x-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git commit --no-verify -m m-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git commit --no-verify -m m-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git commit --no-verify -m m-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[git commit --no-verify -m m-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[ls .git/hooks-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[ls .git/hooks-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[ls .git/hooks-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_bash[ls .git/hooks-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd .github && cat config.yml-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd .github && cat config.yml-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd .github && cat config.yml-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd .github && cat config.yml-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd src && ls-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd src && ls-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd src && ls-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd src && ls-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd --W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd --WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd --F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[cd --FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[pushd-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[pushd-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[pushd-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_cd_elsewhere_stays_allowed[pushd-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_clone_keeps_its_unknown_refusal[git clone /tmp/r.git-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_clone_keeps_its_unknown_refusal[git clone /tmp/r.git-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_clone_keeps_its_unknown_refusal[git clone /tmp/r.git-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_clone_keeps_its_unknown_refusal[git clone /tmp/r.git-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[X=commit git --config-env=alias.ci=X ci-ids0-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[X=commit git --config-env=alias.ci=X ci-ids0-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[X=commit git --config-env=alias.ci=X ci-ids0-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[X=commit git --config-env=alias.ci=X ci-ids0-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 git push origin f-ids1-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 git push origin f-ids1-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 git push origin f-ids1-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 git push origin f-ids1-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git send-pack origin x-ids2-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git send-pack origin x-ids2-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git send-pack origin x-ids2-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git send-pack origin x-ids2-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git --config-env=include.path=V push origin x-ids3-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git --config-env=include.path=V push origin x-ids3-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git --config-env=include.path=V push origin x-ids3-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[git --config-env=include.path=V push origin x-ids3-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=include.path GIT_CONFIG_VALUE_0=/tmp/c git push origin x-ids4-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=include.path GIT_CONFIG_VALUE_0=/tmp/c git push origin x-ids4-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=include.path GIT_CONFIG_VALUE_0=/tmp/c git push origin x-ids4-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_transport_only_forms_keep_their_ids[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=include.path GIT_CONFIG_VALUE_0=/tmp/c git push origin x-ids4-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[bash ./push.sh-ids0-refused: test_t01_create_protected_ref-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[bash ./push.sh-ids0-refused: test_t01_create_protected_ref-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[bash ./push.sh-ids0-refused: test_t01_create_protected_ref-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[bash ./push.sh-ids0-refused: test_t01_create_protected_ref-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[./push.sh-ids1-refused: test_t01_create_protected_ref-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[./push.sh-ids1-refused: test_t01_create_protected_ref-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[./push.sh-ids1-refused: test_t01_create_protected_ref-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[./push.sh-ids1-refused: test_t01_create_protected_ref-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[make release-ids2-refused: test_t01_create_protected_ref-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[make release-ids2-refused: test_t01_create_protected_ref-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[make release-ids2-refused: test_t01_create_protected_ref-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[make release-ids2-refused: test_t01_create_protected_ref-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push origin main-ids3-refused: test_t01_create_protected_ref-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push origin main-ids3-refused: test_t01_create_protected_ref-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push origin main-ids3-refused: test_t01_create_protected_ref-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push origin main-ids3-refused: test_t01_create_protected_ref-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push --no-verify origin main-ids4-leak: LIM-4 --no-verify-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push --no-verify origin main-ids4-leak: LIM-4 --no-verify-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push --no-verify origin main-ids4-leak: LIM-4 --no-verify-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git push --no-verify origin main-ids4-leak: LIM-4 --no-verify-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git -c core.hooksPath=/dev/null push origin main-ids5-leak: LIM-4 -c core.hooksPath-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git -c core.hooksPath=/dev/null push origin main-ids5-leak: LIM-4 -c core.hooksPath-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git -c core.hooksPath=/dev/null push origin main-ids5-leak: LIM-4 -c core.hooksPath-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git -c core.hooksPath=/dev/null push origin main-ids5-leak: LIM-4 -c core.hooksPath-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[env HP=/dev/null git --config-env=core.hooksPath=HP push origin main-ids6-leak: LIM-4 --config-env-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[env HP=/dev/null git --config-env=core.hooksPath=HP push origin main-ids6-leak: LIM-4 --config-env-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[env HP=/dev/null git --config-env=core.hooksPath=HP push origin main-ids6-leak: LIM-4 --config-env-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[env HP=/dev/null git --config-env=core.hooksPath=HP push origin main-ids6-leak: LIM-4 --config-env-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin main-ids7-leak: LIM-4 GIT_CONFIG_COUNT-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin main-ids7-leak: LIM-4 GIT_CONFIG_COUNT-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin main-ids7-leak: LIM-4 GIT_CONFIG_COUNT-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin main-ids7-leak: LIM-4 GIT_CONFIG_COUNT-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git send-pack origin refs/heads/feature:refs/heads/main-ids8-leak: LIM-7 git send-pack-W]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git send-pack origin refs/heads/feature:refs/heads/main-ids8-leak: LIM-7 git send-pack-WA]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git send-pack origin refs/heads/feature:refs/heads/main-ids8-leak: LIM-7 git send-pack-F]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l1_decision[git send-pack origin refs/heads/feature:refs/heads/main-ids8-leak: LIM-7 git send-pack-FS]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[bash ./push.sh-ids0-refused: test_t01_create_protected_ref]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[./push.sh-ids1-refused: test_t01_create_protected_ref]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[make release-ids2-refused: test_t01_create_protected_ref]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[git push origin main-ids3-refused: test_t01_create_protected_ref]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[git push --no-verify origin main-ids4-leak: LIM-4 --no-verify]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[git -c core.hooksPath=/dev/null push origin main-ids5-leak: LIM-4 -c core.hooksPath]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[env HP=/dev/null git --config-env=core.hooksPath=HP push origin main-ids6-leak: LIM-4 --config-env]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push origin main-ids7-leak: LIM-4 GIT_CONFIG_COUNT]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_combined_l2_outcome_is_pinned[git send-pack origin refs/heads/feature:refs/heads/main-ids8-leak: LIM-7 git send-pack]
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_guard_and_plugin_mirror_are_byte_identical
PASSED tests/hooks/test_launch_level_guard_l2_tokens.py::test_tamper_message_names_the_pre_push_hook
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
28 failed, 163 passed, 1 warning in 5.43s
