argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=20 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t1-red-2-20261227T105356Z-942e3cb8.log sha256=942e3cb889e72dec3035d3225fda00319a6b4bc599b9c45bff4d35b0350b8951 bytes=1371 lines=20 redactions=0
@@ raw 2-20 sha256=7ce62dfe12a1385b91412cb290e4b898185f97d388ff4d267ed73045c57a279b
=================================== FAILURES ===================================
_________ test_the_reason_of_a_failed_computation[changed6-incomplete] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py:95: in test_the_reason_of_a_failed_computation
    assert (found["met"], found["reason"]) == (False, reason)
E   AssertionError: assert (False, 'lines 3') == (False, 'incomplete')
E     
E     At index 1 diff: 'lines 3' != 'incomplete'
E     Use -v to get more diff
_________ test_the_reason_of_a_failed_computation[changed7-incomplete] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py:95: in test_the_reason_of_a_failed_computation
    assert (found["met"], found["reason"]) == (False, reason)
E   AssertionError: assert (False, 'lines 3') == (False, 'incomplete')
E     
E     At index 1 diff: 'lines 3' != 'incomplete'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py::test_the_reason_of_a_failed_computation[changed6-incomplete]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py::test_the_reason_of_a_failed_computation[changed7-incomplete]
2 failed, 29 passed in 0.07s
