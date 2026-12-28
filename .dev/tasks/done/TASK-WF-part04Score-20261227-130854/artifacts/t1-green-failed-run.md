argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=33 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t1-green-20261227T131417Z-e98d0704.log sha256=e98d0704b94557ee87e635e105acfecca43a23476411945e4fabc89f9de344fc bytes=2468 lines=33 redactions=0
@@ raw 15-33 sha256=a549952d6b38576f7610de18a33af6acb047447303b7324c88df5944c1b1c059
=================================== FAILURES ===================================
_________ test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:367: in test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label
    assert today == {"c1": False, "p1": False}
E   AssertionError: assert {'c1': True, 'p1': False} == {'c1': False, 'p1': False}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'c1': True} != {'c1': False}
E     Use -v to get more diff
________ test_a_summary_names_each_confirmed_dismissed_security_finding ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:375: in test_a_summary_names_each_confirmed_dismissed_security_finding
    assert robustness.value(summary, "B-today", 2) is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: value() missing 1 required positional argument: 'r1'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_failed_row_and_a_clean_case_ask_for_no_b_today_label
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_summary_names_each_confirmed_dismissed_security_finding
2 failed, 983 passed in 29.95s
