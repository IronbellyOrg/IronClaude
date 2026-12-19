65e40644763515adc311d68252d0882a097ae8f6
Probe for the failing review r2-1 (review-2.md); read-only search on the reviewed tree 5fd4c63115a0d82e50732b6ad0d545adc5193667.

family observed-form-undetected-not-named
defect form: a form that slice 0 observed with asks undetected by the sweep has no example carrying `failed_criterion` and no entry in `FAILED_CRITERIA`
command: grep -n -F -e "failed_criterion" tests/sweep/test_asks.py tests/sweep/fixtures/ask-format-coverage.jsonl
before: tests/sweep/test_asks.py:1703, tests/sweep/test_asks.py:1705, tests/sweep/fixtures/ask-format-coverage.jsonl:6 (unannounced-write), tests/sweep/fixtures/ask-format-coverage.jsonl:7 (unmarked-chat); no hit names announced-file-ask
coupled sites: `FAILED_CRITERIA` (tests/sweep/test_asks.py:1591-1594), `test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped` (tests/sweep/test_asks.py:1701), the generator of the fixture
set size: 1 family, 2 files (tests/sweep/test_asks.py, tests/sweep/fixtures/ask-format-coverage.jsonl); the finding has `ac-outcome-missing=yes`, so the set is non-local (Repair round, item 3) and the adviser route follows.
