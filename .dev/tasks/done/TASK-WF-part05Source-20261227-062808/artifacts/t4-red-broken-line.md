argv: uv run pytest -p no:cacheprovider .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py -q -k broken_line
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=11 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261227-062808/t4-red-broken-line-20261227T070533Z-22f61286.log sha256=22f61286b33659811fa38f77b7e816224fcfb2291b1661c4fb81212019be1a4d bytes=1019 lines=11 redactions=0
@@ raw 2-11 sha256=2f92ba81ddf9d5a2ebbd415b949af5662b31cbba0b12c47e1e733e5511f66da5
=================================== FAILURES ===================================
______________ test_a_broken_line_carries_none_of_the_new_fields _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:230: in test_a_broken_line_carries_none_of_the_new_fields
    assert got["state"] == "broken" and "repair" not in got and "fixer" not in got and "came_back" not in got["rulings"]
E   AssertionError: assert ('broken' == 'broken'
E     
E       broken and 'repair' not in {'case': 'PKG/T1', 'side': 'B', 'repeat': 1, 'state': 'broken', ...} and 'fixer' not in {'case': 'PKG/T1', 'side': 'B', 'repeat': 1, 'state': 'broken', ...} and 'came_back' not in {'not_keep': 0, 'came_back': 0})
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py::test_a_broken_line_carries_none_of_the_new_fields
1 failed, 48 deselected in 2.56s
