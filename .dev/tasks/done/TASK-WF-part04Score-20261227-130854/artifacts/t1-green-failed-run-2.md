argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=23 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t1-green-20261227T131459Z-fe443a1c.log sha256=fe443a1cbd5d6b00bf17b1d0044a553f9308104fa2af8f247297b5d6b20fdb26 bytes=1848 lines=23 redactions=0
@@ raw 15-23 sha256=34e82cbd21fd9dad56ae3f70a471bf2365ef558e800c59013fac3778919b3ffa
=================================== FAILURES ===================================
________ test_a_summary_names_each_confirmed_dismissed_security_finding ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:376: in test_a_summary_names_each_confirmed_dismissed_security_finding
    assert robustness.two_of_three(summary, "B") is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: two_of_three() missing 1 required positional argument: 'r1'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_summary_names_each_confirmed_dismissed_security_finding
1 failed, 984 passed in 31.68s
