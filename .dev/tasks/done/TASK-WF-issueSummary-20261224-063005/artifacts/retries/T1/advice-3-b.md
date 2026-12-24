model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path verified
outcome: ready

| AC | why earlier attempts missed it | change |
|---|---|---|
| T1.AC1 | Met by attempt 2 (attempt-2.diff:33-36, attempt-2.diff:105, review-2.md:3). | One small total helper with plain `+` for the slow limit and the larger-total comparison; keep the sorted file order and the float conversion; re-add the boundary test. |
| T1.AC2 | Met (attempt-2.diff:45, attempt-2.diff:66-67, review-2.md:4). | Same behaviour in a merge loop over already-checked readings. |
| T1.AC3 | Met (attempt-2.diff:55-59, review-2.md:5). | Keep the folder-plus-id key, checked in the merge loop outside the error block. |
| T1.AC4 | Missed: a hand-written list of six error types (attempt-2.diff:68-75); RecursionError escapes (review-2.md:14); no such test case (attempt-2.diff:155-167). | A one-file helper catches Exception around read, parse and check and raises InputError with the path; keep the explicit refusals. |
| T1.AC5 | Met (extras-2.log:4, attempt-2.diff:128-184, review-2.md:7). | Re-add the tests plus two cases, and check the printed message. |
| T1.AC6 | Met (attempt-2.diff:39-47, review-2.md:8). | No change. |

differs-by: reading one file and merging files become two functions, and the one-file function turns every Exception into an InputError naming the file.

1. Add `import math`, `PHASES` beside SLOW_ITEM_SECONDS, `_total(phases)` with a comment on why not sum().
2. Add `_read_timing_file(path)` with its whole body in one try ending `except Exception as exc: raise InputError(f"cannot read {path}: {exc}") from exc`.
3. Add `run_item_times(folder)`: collect paths, no-file InputError, per path merge with the duplicate check and larger total.
4. `build_timings` loops over it; rounding and shape unchanged.
5. Tests: re-add attempt 2 tests, add `"[" * 100_000` and three 1e308 phases with pytest.param ids; assert exit 2, `timing-main.json` in stderr, no output file.
6. Run ruff check and the partition tests.
7. Limit: a broken record.json can still give a traceback in the commit lookup, as before.
