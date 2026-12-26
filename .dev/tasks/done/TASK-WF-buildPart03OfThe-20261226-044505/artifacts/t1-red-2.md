argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=13 of=15 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t1-green-20261226T051304Z-0994e93d.log sha256=0994e93df2090a70c8899acce2b7db276221f717116cc4af65a458e50ba6fbd1 bytes=1221 lines=15 redactions=0
@@ raw 3-15 sha256=f4db4aeb6e99e536fa92cb4f56a8e41d9173164f41af9ffdfbc776f5b97977be
=================================== FAILURES ===================================
______________ test_pairs_drop_superseded_lines_before_any_check _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:174: in test_pairs_drop_superseded_lines_before_any_check
    assert score.pairs(lines, PLAN, CASES) == score.pairs([*pair(0), line("P01/T1", "A")], PLAN, CASES)
E   AssertionError: assert {'complete': ...ken': [], ...} == {'complete': ...ken': [], ...}
E     
E     Omitting 5 identical items, use -vv to show
E     Differing items:
E     {'half': [{'case': 'P01/T1', 'repeat': 1, 'A': {'case': 'P01/T1', 'side': 'A', 'repeat': 1, 'state': 'valid', ...}}]} != {'half': [{'case': 'P01/T1', 'repeat': 1, 'A': {'case': 'P01/T1', 'side': 'A', 'repeat': 1, 'state': 'valid', ...}}]}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_pairs_drop_superseded_lines_before_any_check
1 failed, 115 passed in 11.15s
