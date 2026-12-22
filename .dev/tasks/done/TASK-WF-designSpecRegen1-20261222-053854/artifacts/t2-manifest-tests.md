# Task 2 evidence

`uv run pytest tests/review/test_review_manifest.py -q -rs`: `63 passed in 1.97s` (60 before, 3 new); no skip.

The three new tests, run with `-v`:
- `tests/review/test_review_manifest.py::test_stage_tuple_is_pinned PASSED`
- `tests/review/test_review_manifest.py::test_default_manifest_shape_is_pinned PASSED`
- `tests/review/test_review_manifest.py::test_recorded_shadow_manifests_still_validate PASSED` (not skipped: `.dev/reflect` exists in this checkout)

`uv run ruff check tests/review/test_review_manifest.py`: `All checks passed!`; `uv run ruff format --check`: `1 file already formatted`.

The default-manifest digest literal in the test, `a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398`, equals the value in `./base-constants.md`.
