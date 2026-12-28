Implementer claims (attempt 2).
Built: ftd/pilot.py (call order: clean, planted, fixed-cost, repeat of the clean review, spare if no disprove call folder), ftd/run.py (load_cases params, refuse_model, input_hash), run_pilot.py, tests/test_pilot.py.
Why: the pilot reuses the scored run's row functions and supervisor so restarts and call records behave the same.
AC1 pilot.py call order and disproved(); AC3 and AC5 run.refuse_model and case loading; AC7 the two-identifier stop, applied when both reviews have no failure reason or the repeat reason is repeated_id.
