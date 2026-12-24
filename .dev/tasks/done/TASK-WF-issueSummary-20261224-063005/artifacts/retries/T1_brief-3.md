pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Add one reader for the timing files of a run
Acceptance criteria:
- `timings --from DIR` on a flat folder writes the same `files` and `slow_items` as before this change.
- `timings --from DIR` also works on a folder of per-artifact sub-folders, and a test present in two sub-folders is counted once with its larger total.
- A test id in two timing files of the same folder still exits 2.
- A malformed timing file or entry exits 2 with a message that names the file, not a traceback.
- The existing tests in `tests/ci_support/test_selection_partition.py`, including the two direct calls of `build_timings`, pass; new tests there cover the sub-folder layout, the two-lane case and a malformed entry. Run `uv run pytest tests/ci_support/test_selection_partition.py`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:548
AC ids: the bullets above are T1.AC1 to T1.AC6 in order.
Steps:
1. Add `import math`, `PHASES = ("setup", "call", "teardown")` and `_total(phases)` returning `setup + call + teardown` with plain `+`, with a one-line comment on why not `sum()`.
2. Add `_timing_entries(path)`, with no try: returns `{test id: (setup, call, teardown)}`; takes the three values by key; raises ValueError naming the test id unless `type(x) in (int, float)` for each; converts with `float()`; raises ValueError unless every value is >= 0 and `math.isfinite(_total(phases))`.
3. Add `run_item_times(folder)`: sorted `timing-*.json` and `*/timing-*.json`, the existing "no timing-*.json file" InputError when none; per path only the helper call is in `try: ... except Exception as exc: raise InputError(f"cannot read {path}: {type(exc).__name__}: {exc}") from exc`.
4. After the try, merge: a `(path.parent, test id)` seen before raises the existing "has timing entries in both" InputError; else record it and keep the reading if new or its `_total` is larger.
5. `build_timings` loops over `run_item_times(folder)`; signature, rounding, slow limit, commit lookup and output shape unchanged.
6. Tests: re-add the attempt 2 tests (attempt-2.diff:124-185); add the cases `"[" * 100000` and three phases of 1e308; give every case a short `pytest.param` id (the raw text would become the test name in the CI record); with capsys assert `timing-main.json` is in the error output after exit 2.
7. Run the partition tests and ruff check.
differs-by: any exception raised while reading one timing file becomes an input error at a single per-file boundary, instead of a list of error types around reading, checking and merging together.
