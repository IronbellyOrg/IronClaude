argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=109 of=110 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t2-red-20261227T223922Z-1db8166f.log sha256=1db8166f2ae5b643d1a1956182e8a36728816dc2896f13de8795098a29da5c6f bytes=8127 lines=110 redactions=0
@@ raw 2-110 sha256=678043e0fd961f12804de61ec31c0ef0be982e1dacdc985f12be3af9d747b5a8
=================================== FAILURES ===================================
_____________ test_the_report_numbers_equal_the_hand_computed_ones _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:256: in test_the_report_numbers_equal_the_hand_computed_ones
    found = numbers(pilot_rows())
            ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
________ test_a_ratio_of_one_and_a_half_is_within_the_limit[150-False] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:276: in test_a_ratio_of_one_and_a_half_is_within_the_limit
    found = numbers(made_rows)
            ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
_________ test_a_ratio_of_one_and_a_half_is_within_the_limit[151-True] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:276: in test_a_ratio_of_one_and_a_half_is_within_the_limit
    found = numbers(made_rows)
            ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
_ test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not[1-False] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:289: in test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not
    found = numbers(made_rows)
            ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
__ test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not[2-True] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:289: in test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not
    found = numbers(made_rows)
            ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
_________ test_an_unknown_counter_gives_no_ratio_and_no_token_forecast _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:295: in test_an_unknown_counter_gives_no_ratio_and_no_token_forecast
    found = numbers(pilot_rows(review=(10, None, 30, 40)))
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
_ test_a_failed_row_or_fixed_call_or_no_disprove_call_is_not_usable_and_named __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:302: in test_a_failed_row_or_fixed_call_or_no_disprove_call_is_not_usable_and_named
    why = numbers(made_rows, checked=False, valid=False)["why_not_usable"]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
___________________ test_no_finding_gives_no_protected_share ___________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:312: in test_no_finding_gives_no_protected_share
    assert numbers(made_rows)["protected_share"] is None
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:243: in numbers
    return pilot.summary(made, fixed, ["m1", "m2"], checked, MODEL, "high", "abc")
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.pilot' has no attribute 'summary'
___ test_the_report_is_written_the_same_twice_and_an_unusable_one_is_exit_1 ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:319: in test_the_report_is_written_the_same_twice_and_an_unusable_one_is_exit_1
    first = [(results / name).read_bytes() for name in ("report.json", "report.md")]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:319: in <listcomp>
    first = [(results / name).read_bytes() for name in ("report.json", "report.md")]
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1050: in read_bytes
    with self.open(mode='rb') as f:
         ^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-5480/test_the_report_is_written_the0/repo/exp/results/pilot-1/report.json'
----------------------------- Captured stdout call -----------------------------
planned calls: 8, at most 11; worst case: 66
----------------------------- Captured stderr call -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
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
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_report_numbers_equal_the_hand_computed_ones
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_a_ratio_of_one_and_a_half_is_within_the_limit[150-False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_a_ratio_of_one_and_a_half_is_within_the_limit[151-True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not[1-False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_ninety_percent_read_at_the_first_ask_passes_and_less_does_not[2-True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_an_unknown_counter_gives_no_ratio_and_no_token_forecast
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_a_failed_row_or_fixed_call_or_no_disprove_call_is_not_usable_and_named
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_no_finding_gives_no_protected_share
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_report_is_written_the_same_twice_and_an_unusable_one_is_exit_1
9 failed, 31 passed in 4.76s
