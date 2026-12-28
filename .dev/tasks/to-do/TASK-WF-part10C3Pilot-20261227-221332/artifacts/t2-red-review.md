argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=39 of=40 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t2-red-review-20261227T224328Z-77d5943a.log sha256=77d5943a0ce3ed952d32910dfdc88b839d5fe04497932e96ce82c6477fe616f4 bytes=2663 lines=40 redactions=0
@@ raw 2-40 sha256=df4c77d7d1ede5f14cadcbc45cbd10d4cea135332a51f2e62da07a221ad413d7
=================================== FAILURES ===================================
__ test_a_second_ask_lost_to_an_outside_fault_still_counts_as_not_read_first ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:335: in test_a_second_ask_lost_to_an_outside_fault_still_counts_as_not_read_first
    assert found["read_at_first_ask"] == 6 / 7
E   assert 1.0 == (6 / 7)
----------------------------- Captured stdout call -----------------------------
planned calls: 8, at most 11; worst case: 66
----------------------------- Captured stderr call -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r1-review-2-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-2-a1 INVALID A3,I8
2026-01-01T00:00:00Z start A-p1-r1-review-2-a2 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-2-a2 INVALID A3,I8
2026-01-01T00:00:00Z start A-p1-r1-review-2-a3 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-2-a3 INVALID A3,I8
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
no usable report: p1 A repeat 1 failed: connection_fault
_ test_the_tokens_of_a_failed_fixed_cost_call_are_shown_with_the_failed_attempts _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:339: in test_the_tokens_of_a_failed_fixed_cost_call_are_shown_with_the_failed_attempts
    assert numbers(pilot_rows(), valid=False)["failed_attempt_tokens"] == 7 + 10
E   assert 7 == (7 + 10)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_a_second_ask_lost_to_an_outside_fault_still_counts_as_not_read_first
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_tokens_of_a_failed_fixed_cost_call_are_shown_with_the_failed_attempts
2 failed, 40 passed in 7.17s
