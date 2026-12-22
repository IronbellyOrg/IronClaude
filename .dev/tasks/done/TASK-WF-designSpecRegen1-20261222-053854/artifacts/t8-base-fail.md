# Task 8: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_verify_citations.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_verify_citations.py -q -p no:cacheprovider`

Result: `13 failed, 10 passed in 1.41s`. The 10 passed are the 9 tests that were in the file before the edit plus the new characterization test, so the other tests of the file still ran.

Failures (the strict tests fail inside their own bodies, none is a collection error):
- 11 tests: `AttributeError: module 'superclaude.cli.review.findings' has no attribute 'CitationCheckError'` (the 8 parameters of `test_hard_fail_raises_for_each_defined_problem`, `test_hard_fail_rejects_an_invalid_citation_list`, `test_hard_fail_reports_all_failures_and_fills_the_cache`, `test_hard_fail_retry_needs_a_fresh_cache`)
- 2 tests: `TypeError: check_finding_citations() got an unexpected keyword argument 'hard_fail'` (`test_hard_fail_passes_a_clean_finding_unchanged`, `test_default_and_explicit_false_only_flag`)

Characterization test (passes on the untouched source, as intended): `test_unresolved_root_reports_outside_root PASSED`.

On the edited tree: `uv run pytest tests/review/test_review_verify_citations.py -q` gives `23 passed in 1.86s`; `uv run ruff check` gives `All checks passed!`; `ruff format` leaves the file unchanged. Existing tests of the file are not edited (the diff only adds an import and new tests at the end).
