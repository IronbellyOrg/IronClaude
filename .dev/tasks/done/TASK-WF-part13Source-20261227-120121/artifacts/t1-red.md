argv: uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k 'deadline or second_copy or long_harmless'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=42 of=49 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t1-red-20261227T121209Z-fab7e150.log sha256=fab7e150d1eba752f8ac77b4fd16a5304809b944f0f78c40df1917dc61e65e88 bytes=4131 lines=49 redactions=0
@@ raw 2-35 sha256=8d9b51750321e4b06d0f5a6f14d12ef5523594695d96aec498699b97b32b7df4
=================================== FAILURES ===================================
_________ test_deadline_refuses_inside_the_hook_limit[quoted-add-five] _________
tests/hooks/test_launch_level_guard.py:3326: in test_deadline_refuses_inside_the_hook_limit
    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
E   AssertionError: 28.96 s, hook limit 5 s
E   assert 28.955272120889276 < 5
___________ test_deadline_refuses_inside_the_hook_limit[long-folder] ___________
tests/hooks/test_launch_level_guard.py:3326: in test_deadline_refuses_inside_the_hook_limit
    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
E   AssertionError: 24.91 s, hook limit 5 s
E   assert 24.914489428978413 < 5
_________ test_deadline_refuses_inside_the_hook_limit[long-first-word] _________
tests/hooks/test_launch_level_guard.py:3326: in test_deadline_refuses_inside_the_hook_limit
    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
E   AssertionError: 26.40 s, hook limit 5 s
E   assert 26.403853385010734 < 5
_________ test_deadline_refuses_inside_the_hook_limit[many-add-words] __________
tests/hooks/test_launch_level_guard.py:3326: in test_deadline_refuses_inside_the_hook_limit
    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
E   AssertionError: 10.62 s, hook limit 5 s
E   assert 10.615125345997512 < 5
_________________ test_deadline_hit_refuses_a_harmless_command _________________
tests/hooks/test_launch_level_guard.py:3340: in test_deadline_hit_refuses_a_harmless_command
    assert text.count("LL_LIMIT_S=3\n") == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x6147f86e5af0>('LL_LIMIT_S=3\n')
E    +    where <built-in method count of str object at 0x6147f86e5af0> = '#!/bin/bash\n# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.\n# Design: docs/designs/sc-issue-launch-l...;;\n        *) ll_deny LL-BROKEN ;;\n        esac\n    done\n    exit 0\nfi\n\n# 10. Default deny\nll_deny LL-BROKEN\n'.count
______________ test_second_copy_that_exits_0_unchecked_is_refused ______________
tests/hooks/test_launch_level_guard.py:3355: in test_second_copy_that_exits_0_unchecked_is_refused
    _assert_could_not_check(_run(_bash("git status"), tmp_path), tmp_path)
tests/hooks/test_launch_level_guard.py:3333: in _assert_could_not_check
    assert result.returncode == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh'], returncode=0, stdout=b'', stderr=b'').returncode
@@ raw 42-49 sha256=c994f1c2525b96e3f0c0d53119d9aa39e8cc4271150d36265b62ee003596dafc
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard.py::test_deadline_refuses_inside_the_hook_limit[quoted-add-five]
FAILED tests/hooks/test_launch_level_guard.py::test_deadline_refuses_inside_the_hook_limit[long-folder]
FAILED tests/hooks/test_launch_level_guard.py::test_deadline_refuses_inside_the_hook_limit[long-first-word]
FAILED tests/hooks/test_launch_level_guard.py::test_deadline_refuses_inside_the_hook_limit[many-add-words]
FAILED tests/hooks/test_launch_level_guard.py::test_deadline_hit_refuses_a_harmless_command
FAILED tests/hooks/test_launch_level_guard.py::test_second_copy_that_exits_0_unchecked_is_refused
6 failed, 1 passed, 4917 deselected, 1 warning in 93.44s (0:01:33)
