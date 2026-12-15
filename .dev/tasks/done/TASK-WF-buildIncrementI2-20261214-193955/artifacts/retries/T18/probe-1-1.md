2f06b151f06de4eda030f1d660b0eeb43ac828ef
family: negative-without-journal-assert
defect form: a new negative test of Task 18 checks the plan rows and the write calls but never reads the journal state of the refused piece.
command: uv run python /tmp/i2-t18-probe.py (every new test of test_release_order.py and test_never_overwrite.py that calls shapes(), no_approved_call() or calls_of() and has none of states_of, final_of, order_of, rows_of, why_of)
before: 5 hits (the three reviewed tests, the clock test and the None test)
coupled sites: test_release_order.py approver-rule test, assignee-set test, 81st test, clock test, None test.
after (negative-without-journal-assert): probe prints no hit; the three reviewed tests assert the journal (no approved row, the other pieces verified, assignee-add left-alone, WEB-13's three rows); the clock and None tests assert the final states too.
