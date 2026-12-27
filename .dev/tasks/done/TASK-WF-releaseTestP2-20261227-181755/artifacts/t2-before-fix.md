argv: timeout 100 uv run --extra dev pytest tests/skills/test_release_testing_build_template.py -q -k appears_during_the_scan
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=17 truncated=no
raw: .dev/evidence/TASK-WF-releaseTestP2-20261227-181755/t2-before-fix-20261227T183405Z-ab8022be.log sha256=ab8022be9d484e578438d83cc1885f449746febee160e349d243b042f1da883d bytes=1834 lines=17 redactions=0
@@ raw 2-8 sha256=c0d706ccd2f7f0bebd1df12edc077cb86f6d8628db483719fcaed2a6d80f51c9
=================================== FAILURES ===================================
_______ test_a_dispatch_run_that_appears_during_the_scan_stops_the_call ________
tests/skills/test_release_testing_build_template.py:657: in test_a_dispatch_run_that_appears_during_the_scan_stops_the_call
    assert res.code == 1 and "why=dispatch_in_flight run=9401" in res.stdout
E   AssertionError: assert (1 == 1 and 'why=dispatch_in_flight run=9401' in 'TEMPLATE_BUILD not_started why=dispatch_refused: HTTP 403: not allowed to run workflows\n')
E    +  where 1 = Result(stdout='TEMPLATE_BUILD not_started why=dispatch_refused: HTTP 403: not allowed to run workflows\n', stderr='', code=1).code
E    +  and   'TEMPLATE_BUILD not_started why=dispatch_refused: HTTP 403: not allowed to run workflows\n' = Result(stdout='TEMPLATE_BUILD not_started why=dispatch_refused: HTTP 403: not allowed to run workflows\n', stderr='', code=1).stdout
@@ raw 15-17 sha256=4494b09adcee4e7139df905955c24529cbf6f11d3bd6ede5049c2e22d6936ff3
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_build_template.py::test_a_dispatch_run_that_appears_during_the_scan_stops_the_call
1 failed, 154 deselected, 1 warning in 1.18s
