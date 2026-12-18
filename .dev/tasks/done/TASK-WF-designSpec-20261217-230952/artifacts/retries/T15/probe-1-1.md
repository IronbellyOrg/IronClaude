d1f96f812d435bc2475e65004021ff8e25d37d23
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family golden-coverage
defect form: an inline scenario that an existing marker, selection or dispatch test of tests/sweep/test_asks.py builds is missing from the golden cases
command: grep -n -F -e "def _golden_inline_cases" -e "_ask_command(" -e "_result(" tests/sweep/test_asks.py
before: the golden cases at tests/sweep/test_asks.py:239-345 cover 15 scenarios; the existing tests at lines 237-239, 245-247, 266-278, 281-293, 296-298, 301-309, 312-329, 407-419, 422-443 and 593-608 build scenarios that have no golden case
coupled sites: `_golden_inline_cases`, the `GOLDEN` literal and the test `test_golden_baseline_of_every_existing_ask_form` of tests/sweep/test_asks.py
