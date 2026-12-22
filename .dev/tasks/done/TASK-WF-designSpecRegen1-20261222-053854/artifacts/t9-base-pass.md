# Task 9: the default-output pin on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_verify_citations.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_verify_citations.py -q -p no:cacheprovider -k byte_identical -v`

Result: `2 passed, 22 deselected in 1.41s`, with `test_default_output_is_byte_identical PASSED` on the untouched source (it is a characterization test, so it is expected to pass there) and, on the edited tree, `uv run pytest tests/review/test_review_verify_citations.py -q` gives `24 passed in 1.72s`.

The literals in the test equal the values in `./base-constants.md`: `cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3` and `8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871`, with the console lines `{"checked": 6, "flagged": 5, ...}` and `{"checked": 7, "flagged": 6, ...}`. `uv run ruff check tests/review/test_review_verify_citations.py` gives `All checks passed!`.
