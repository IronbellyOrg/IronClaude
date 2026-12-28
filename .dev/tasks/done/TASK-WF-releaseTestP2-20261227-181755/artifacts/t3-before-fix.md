argv: timeout 110 uv run --extra dev pytest tests/skills/test_release_testing_live_session.py -q -n 8
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=124 of=142 truncated=no
raw: .dev/evidence/TASK-WF-releaseTestP2-20261227-181755/t3-before-fix-20261227T183818Z-c591f7ad.log sha256=c591f7ad1e4e8f50c6de51e0d2e18e0fa3ce8e6bf4e5b5b61f7974669d48488c bytes=13596 lines=142 redactions=0
@@ raw 5-112 sha256=d67d61c023eef40ae23dad10c0108fd0c21780cf3742f1a7058eaad67f81387d
=================================== FAILURES ===================================
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace-a b] _
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=a b installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...eady why=commit_differs workspace=a b installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace-a/b/c] _
[gw0] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=a/b/c installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...dy why=commit_differs workspace=a/b/c installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace--x] _
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=-x installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...ready why=commit_differs workspace=-x installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[open---folder--x] _
[gw5] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE idle terminal=term_agent1 screen=s.txt
E     ', '')
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...-x', '--line', 'x', '--out', 's.txt'], returncode=0, stdout='LIVE idle terminal=term_agent1 screen=s.txt\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[close---terminal-term\x1b] _
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE refuse not_opened: term\x1b is not a session this run opened
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...l', 'term\x1b'], returncode=1, stdout='LIVE refuse not_opened: term\x1b is not a session this run opened\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[open---folder-/tmp/a\tb] _
[gw5] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE idle terminal=term_agent1 screen=s.txt
E     ', '')
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...tb', '--line', 'x', '--out', 's.txt'], returncode=0, stdout='LIVE idle terminal=term_agent1 screen=s.txt\n', stderr='').returncode
________________ test_the_site_specific_file_and_port_are_named ________________
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:449: in test_the_site_specific_file_and_port_are_named
    assert "/etc/aidev02/ironclaude-provenance" in header and "6768" in header
E   AssertionError: assert ('/etc/aidev02/ironclaude-provenance' in '#!/bin/bash\n# live-session.sh: drive the Coder test workspace and the Claude Code sessions that release\n# testing o...est-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,\n#           _FORWARD_BOUND and _POLL shorten them.\n')
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version-v1\nv2] _
[gw0] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version--x] _
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version-v1;ls] _
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE not_ready why=commit_differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...differs workspace=nobody/rt-fake-ws-0 installed=unreadable head=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n', stderr='').returncode
_ test_a_value_that_could_be_read_as_an_option_is_a_usage_error[send---terminal--x] _
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:410: in test_a_value_that_could_be_read_as_an_option_is_a_usage_error
    assert res.returncode == 2, (res.stdout, res.stderr)
E   AssertionError: ('LIVE refuse not_opened: -x is not a session this run opened
E     ', '')
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...x', '--out', 's.txt'], returncode=1, stdout='LIVE refuse not_opened: -x is not a session this run opened\n', stderr='').returncode
________________ test_setup_refuses_when_the_save_cannot_write _________________
[gw4] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:278: in test_setup_refuses_when_the_save_cannot_write
    assert res.returncode == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude/skills...stdout='LIVE setup folder=/tmp/rt-live-test-9cc79c35.s4wCKv env=/tmp/rt-live-test-9cc79c35.s4wCKv.rt-env\n', stderr='').returncode
__________ test_setup_never_writes_through_a_link_at_a_guessable_name __________
[gw3] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:443: in test_setup_never_writes_through_a_link_at_a_guessable_name
    assert not (folder / "seen-env").exists()
E   AssertionError: assert not True
E    +  where True = exists()
E    +    where exists = (PosixPath('/tmp/rt-live-test-18dd77f3.EYE5YX') / 'seen-env').exists
_______________ test_setup_keeps_both_saved_files_to_their_owner _______________
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_live_session.py:431: in test_setup_keeps_both_saved_files_to_their_owner
    assert path.stat().st_mode & 0o077 == 0, path
E   AssertionError: PosixPath('/tmp/rt-live-test-a869346c.lDDkMt.rt-env')
E   assert (33188 & 63) == 0
E    +  where 33188 = os.stat_result(st_mode=33188, st_ino=9950402, st_dev=90, st_nlink=1, st_uid=1000, st_gid=1000, st_size=68, st_atime=1798396696, st_mtime=1798396696, st_ctime=1798396696).st_mode
E    +    where os.stat_result(st_mode=33188, st_ino=9950402, st_dev=90, st_nlink=1, st_uid=1000, st_gid=1000, st_size=68, st_atime=1798396696, st_mtime=1798396696, st_ctime=1798396696) = stat()
E    +      where stat = PosixPath('/tmp/rt-live-test-a869346c.lDDkMt.rt-env').stat
@@ raw 127-142 sha256=56e9967c6673daed73fbe89cb2b2c3abfdb16052aa634bf4246b834acc95ba9b
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace-a b]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace-a/b/c]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---workspace--x]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[open---folder--x]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[close---terminal-term\x1b]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[open---folder-/tmp/a\tb]
FAILED tests/skills/test_release_testing_live_session.py::test_the_site_specific_file_and_port_are_named
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version-v1\nv2]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version--x]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[ready---version-v1;ls]
FAILED tests/skills/test_release_testing_live_session.py::test_a_value_that_could_be_read_as_an_option_is_a_usage_error[send---terminal--x]
FAILED tests/skills/test_release_testing_live_session.py::test_setup_refuses_when_the_save_cannot_write
FAILED tests/skills/test_release_testing_live_session.py::test_setup_never_writes_through_a_link_at_a_guessable_name
FAILED tests/skills/test_release_testing_live_session.py::test_setup_keeps_both_saved_files_to_their_owner
14 failed, 17 passed, 9 warnings in 4.72s
