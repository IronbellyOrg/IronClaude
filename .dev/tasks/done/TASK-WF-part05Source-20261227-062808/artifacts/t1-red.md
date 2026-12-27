argv: uv run pytest -p no:cacheprovider .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=34 of=41 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261227-062808/t1-red-20261227T063313Z-c9de3082.log sha256=c9de30827ebfffc1630c0a289bd001d5b95a149e0f7718f88467a3a0ba32a44d bytes=3469 lines=41 redactions=0
@@ raw 8-41 sha256=b71b316a7a96c1ae38a71d6bf210a8af7862d878bf7a09600c0f0b49bc957eb4
=================================== FAILURES ===================================
_____ test_the_real_plan_file_names_the_seats_and_limits_and_is_not_frozen _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:48: in test_the_real_plan_file_names_the_seats_and_limits_and_is_not_frozen
    assert got["limits"] == {"helper": {"turns": 30, "seconds": 900}, "adviser_a": {"turns": 30, "seconds": 900},
E   AssertionError: assert {'helper': {'...conds': 3600}} == {'helper': {'...': 3600}, ...}
E     
E     Omitting 4 identical items, use -vv to show
E     Right contains 2 more items:
E     {'fixer': {'seconds': 3600, 'turns': 100},
E      'reviewer': {'seconds': 900, 'turns': 30}}
E     Use -v to get more diff
_ test_seats_returns_the_checked_values_and_lets_the_fixer_share_the_executor_id _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:58: in test_seats_returns_the_checked_values_and_lets_the_fixer_share_the_executor_id
    assert sides.seats(PLAN) == {"seats": PLAN["seats"], "limits": PLAN["limits"]}
E   AssertionError: assert {'seats': {'h...conds': 900}}} == {'seats': {'h...': 900}, ...}}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'limits': {'helper': {'turns': 30, 'seconds': 900}, 'adviser_a': {'turns': 30, 'seconds': 900}, 'adviser_b': {'turns': 30, 'seconds': 900}, 'executor': {'turns': 30, 'seconds': 900}}} != {'limits': {'helper': {'turns': 30, 'seconds': 900}, 'adviser_a': {'turns': 30, 'seconds': 900}, 'adviser_b': {'turns': 30, 'seconds': 900}, 'executor': {'turns': 30, 'seconds': 900}, ...}}
E     Use -v to get more diff
_ test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key[plan12-limits.reviewer] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:78: in test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key
    with pytest.raises(ValueError) as refused:
E   Failed: DID NOT RAISE ValueError
_ test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key[plan13-limits.fixer] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:78: in test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key
    with pytest.raises(ValueError) as refused:
E   Failed: DID NOT RAISE ValueError
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_real_plan_file_names_the_seats_and_limits_and_is_not_frozen
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_seats_returns_the_checked_values_and_lets_the_fixer_share_the_executor_id
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key[plan12-limits.reviewer]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key[plan13-limits.fixer]
4 failed, 456 passed in 46.11s
