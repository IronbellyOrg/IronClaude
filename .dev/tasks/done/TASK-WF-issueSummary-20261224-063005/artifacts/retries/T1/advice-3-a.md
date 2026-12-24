model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

F2.1 is supported: the list of caught errors has no `RecursionError` (attempt-2.diff:68-75).

| AC | why earlier attempts missed it | change |
|---|---|---|
| T1.AC1 | Met in attempt 2 (review-2.md:3); the rounding blocker is resolved (review-2.md:10) by plain `+` (attempt-2.diff:33-36). | Keep plain `+` in one helper for the slow-test limit, the file total and the larger-total comparison. Keep the 0.7 + 0.2 + 0.1 test. |
| T1.AC2 | Met (review-2.md:4); folder and direct sub-folders (attempt-2.diff:45), larger total (attempt-2.diff:66-67). | Same behaviour, but the merge runs outside the error handling. |
| T1.AC3 | Met (review-2.md:5); duplicates tracked per parent folder (attempt-2.diff:55-59). | Same rule, checked in the merge step, so a broad catch cannot rewrap its InputError. |
| T1.AC4 | Missed (review-2.md:6, review-2.md:14): a hand-written list of error types (attempt-2.diff:68-75). | Put reading, parsing and checking of one file in a helper and turn any Exception from it into an InputError naming the file. Keep the explicit refusals of text, true/false, negative and non-finite values. |
| T1.AC5 | Met (review-2.md:7, extras-2.log:4); no deeply nested case (attempt-2.diff:155-166). | Re-add the attempt 2 tests, add the nested case, check that the printed error names the file. |
| T1.AC6 | Met (review-2.md:8). | Nothing else to do. |

differs-by: any exception raised while reading one timing file becomes an input error at a single per-file boundary, instead of a list of error types around reading, checking and merging together.

1. Add `import math`, `PHASES = ("setup", "call", "teardown")` and `_total(phases)` returning `setup + call + teardown` with plain `+`, with a one-line comment on why not `sum()`.
2. Add `_timing_entries(path)`, with no try: returns `{test id: (setup, call, teardown)}`; takes the three values by key; raises ValueError naming the test id unless `type(x) in (int, float)` for each; converts with `float()`; raises ValueError unless every value is >= 0 and `math.isfinite(_total(phases))`.
3. Add `run_item_times(folder)`: sorted `timing-*.json` and `*/timing-*.json`, the existing "no timing-*.json file" InputError when none; per path only the helper call is in `try: ... except Exception as exc: raise InputError(f"cannot read {path}: {type(exc).__name__}: {exc}") from exc`.
4. After the try, merge: a `(path.parent, test id)` seen before raises the existing "has timing entries in both" InputError; else record it and keep the reading if new or its `_total` is larger.
5. `build_timings` loops over `run_item_times(folder)`; signature, rounding, slow limit, commit lookup and output shape unchanged.
6. Tests: re-add the attempt 2 tests (attempt-2.diff:124-185); add the cases `"[" * 100000` and three phases of 1e308; give every case a short `pytest.param` id (the raw text would become the test name in the CI record); with capsys assert `timing-main.json` is in the error output after exit 2.
7. Run the partition tests and ruff check.
