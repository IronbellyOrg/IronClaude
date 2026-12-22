# Task 4: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_findings_v2.py` replaced by the edited file:

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_findings_v2.py -q -p no:cacheprovider`

Result: `3 failed, 97 passed in 1.56s`. The 97 passed are the 97 tests that were in the file before the edit.

Failures (all three new tests, for the stated reason, the lens is refused or the tuple has three entries):
- `FAILED tests/review/test_review_findings_v2.py::test_decide_line_and_block_validate`: `assert 'lens must be spec, reflect-pre or reflect-post' is None` for `base(lens='decide')`
- `FAILED tests/review/test_review_findings_v2.py::test_lens_tuple_and_refusal_text_are_pinned`: `assert ('spec', 'reflect-pre', 'reflect-post') == ('spec', 'reflect-pre', 'reflect-post', 'decide')`
- `FAILED tests/review/test_review_findings_v2.py::test_decide_line_lens_must_match_block_lens`: `assert 'lens must be spec, reflect-pre or reflect-post' is None` for `base(lens='decide')` under a decide block

On the edited tree: `uv run pytest tests/review/test_review_findings_v2.py -q` gives `100 passed in 1.81s`; `uv run ruff check` gives `All checks passed!`; `ruff format --check` gives `1 file already formatted`.
