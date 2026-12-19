65e40644763515adc311d68252d0882a097ae8f6
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family vacuous-mutation-test
defect form: a test that claims a changed example fails but edits the expectation text instead of the records
command: grep -n -F -e "REMOVED" tests/sweep/test_asks.py
before: tests/sweep/test_asks.py:1652-1656 (the replacement runs on the whole example JSON, whose first occurrence of the part is in expect.question_has)
coupled sites: `test_a_replay_example_with_a_field_dropped_fails` and `_replay_problem` of tests/sweep/test_asks.py

family synthetic-counted-as-evidence
defect form: an example whose records hold the ask_format: 1 line is labelled derived and counted as replay evidence
command: grep -n -F -e "ask_format" tests/sweep/fixtures/ask-format-coverage.jsonl
before: tests/sweep/fixtures/ask-format-coverage.jsonl lines 41, 42 (derived/announced-file-ask, derived/unannounced-write) and lines 49, 50 (synthetic) all hold ask_format: 1
coupled sites: the header line of the fixture, `OBSERVED_FORMS`, `FAILED_CRITERIA`, `test_every_observed_form_has_a_replay_example_that_is_not_synthetic` and `test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped` of tests/sweep/test_asks.py
