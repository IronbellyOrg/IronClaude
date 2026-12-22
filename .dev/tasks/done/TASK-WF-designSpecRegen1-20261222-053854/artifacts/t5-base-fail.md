# Task 5: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_cluster.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_cluster.py -q -p no:cacheprovider -v`

Result: `1 failed, 116 passed in 2.99s`.

Characterization test (passes on the untouched source, as intended; three parameters):
- `test_decide_finding_uses_first_citation_as_primary[resolved-first] PASSED`
- `test_decide_finding_uses_first_citation_as_primary[unresolved-first] PASSED`
- `test_decide_finding_uses_first_citation_as_primary[anchor-only] PASSED`

Parsed-block test (fails on the untouched source, at parsing, because the lens is refused):
- `FAILED tests/review/test_review_cluster.py::test_parsed_decide_block_clusters_by_first_citation`: `assert 'invalid' == 'complete'`, with parse errors `{'line': 6, 'msg': 'lens must be spec, reflect-pre or reflect-post'}` for every decide line.

On the edited tree: `uv run pytest tests/review/test_review_cluster.py -q` gives `117 passed in 2.61s`; `uv run ruff check` gives `All checks passed!`; `ruff format --check` gives `1 file already formatted`. `cluster.py` is unchanged (`git status` lists it as untouched).
