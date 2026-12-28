argv: timeout 150 uv run --extra dev pytest tests/skills/test_release_protocol.py -q -n 8 -k 'fork or says_where or another_repository or with_an_open_pull_request_reports'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=56 of=74 truncated=no
raw: .dev/evidence/TASK-WF-releaseP3-20261227-200907/t1-before-fix-2-20261227T202433Z-b2a539e9.log sha256=b2a539e96015d3564ea950e5690b48d8ac8d526505d8f7472a498cb13377cb80 bytes=4751 lines=74 redactions=0
@@ raw 5-53 sha256=7188f51b58e679da8c69a116e39269daeda554b7b05ea849cc7d99547cd711d2
=================================== FAILURES ===================================
______________ test_a_refused_origin_says_where_the_script_works _______________
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_protocol.py:3410: in test_a_refused_origin_says_where_the_script_works
    assert "works only in a checkout" in res.stderr
E   AssertionError: assert 'works only in a checkout' in ''
E    +  where '' = <tests.skills.test_release_protocol.Result object at 0x7c8e339abf20>.stderr
__________ test_merge_with_only_a_forked_pull_request_finds_none_open __________
[gw3] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_protocol.py:2407: in test_merge_with_only_a_forked_pull_request_finds_none_open
    assert "why=no_open_pr" in res.lines[-1], res.stdout
E   AssertionError: CHECK origin pass
E     CHECK state pass word=PR_OPEN pr=5 open_prs=1 head=a7099e71
E     CHECK select stop code=PR_SELECT why=other_repository pr=5
E     
E   assert 'why=no_open_pr' in 'CHECK select stop code=PR_SELECT why=other_repository pr=5'
_____________ test_open_back_with_an_open_pull_request_reports_it ______________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_protocol.py:2002: in test_open_back_with_an_open_pull_request_reports_it
    assert res.lines[-1] != "CHECK open pass pr=9", res.stdout
E   AssertionError: CHECK origin pass
E     CHECK state pass word=TAGGED tag_commit=63626f10
E     CHECK open pass pr=9
E     
E   assert 'CHECK open pass pr=9' != 'CHECK open pass pr=9'
_ test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip[other_head] _
[gw0] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_protocol.py:3402: in test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip
    assert res.code == 1 and why in res.lines[-1], res.stdout
E   AssertionError: CHECK origin pass
E     CHECK state pass word=TAGGED tag_commit=63626f10
E     CHECK review pass pr=9 decision=APPROVED
E     CHECK checks pass pr=9 count=1 head=bbbbbbbb
E     CHECK back pass pr=9 head=bbbbbbbb
E     
E   assert (0 == 1)
E    +  where 0 = <tests.skills.test_release_protocol.Result object at 0x71923bb5f7a0>.code
__ test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip[fork] ___
[gw4] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_protocol.py:3402: in test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip
    assert res.code == 1 and why in res.lines[-1], res.stdout
E   AssertionError: CHECK origin pass
E     CHECK state pass word=TAGGED tag_commit=63626f10
E     CHECK review pass pr=9 decision=APPROVED
E     CHECK checks pass pr=9 count=1 head=63626f10
E     CHECK back pass pr=9 head=63626f10
E     
E   assert (0 == 1)
E    +  where 0 = <tests.skills.test_release_protocol.Result object at 0x7c4404c31d90>.code
@@ raw 68-74 sha256=a7272a7f38c97cb1c8a57356aab9965351b217031738537b8975af352bd8e100
=========================== short test summary info ============================
FAILED tests/skills/test_release_protocol.py::test_a_refused_origin_says_where_the_script_works
FAILED tests/skills/test_release_protocol.py::test_merge_with_only_a_forked_pull_request_finds_none_open
FAILED tests/skills/test_release_protocol.py::test_open_back_with_an_open_pull_request_reports_it
FAILED tests/skills/test_release_protocol.py::test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip[other_head]
FAILED tests/skills/test_release_protocol.py::test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip[fork]
5 failed, 21 passed, 9 warnings in 2.76s
