argv: uv run pytest tests/asks/test_decision_matching.py -q -p no:cacheprovider -k exactly_the_cap
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-113032/t3-red-20261226T121140Z-2e8dcf6d.log sha256=2e8dcf6df0d616a8be4aa766dc5d21b8df39b078016e3ae30b7966fb60c93901 bytes=1431 lines=18 redactions=0
@@ raw 2-9 sha256=35a2f37e11734f16e851511dc925834fa124465d2a17374bbe292d5b228250fe
=================================== FAILURES ===================================
_ test_a_region_of_exactly_the_cap_with_no_closing_line_is_accepted_and_one_byte_more_is_cut _
tests/asks/test_decision_matching.py:2084: in test_a_region_of_exactly_the_cap_with_no_closing_line_is_accepted_and_one_byte_more_is_cut
    assert (cut, found[0][2]) == (False, exact)
E   AssertionError: assert (True, '') == (False, 'xxxx...xxxxxxxxxxxx')
E     
E     At index 0 diff: True != False
E     Use -v to get more diff
@@ raw 16-18 sha256=25d246460a5504d31a13fb43b6a87c2c24606d998d467149b8884118763aae8a
=========================== short test summary info ============================
FAILED tests/asks/test_decision_matching.py::test_a_region_of_exactly_the_cap_with_no_closing_line_is_accepted_and_one_byte_more_is_cut
1 failed, 198 deselected, 1 warning in 2.57s
