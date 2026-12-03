# Scale-grid inventory (Task 4)

Synthetic Run counts and session counts in this grid are test inputs. They are not real orchestrator capacity.

Where the pieces live: `make_rows(n_rows, n_runs)` is defined in `tests/observe/conftest.py` (line 179); `tests/observe/test_fixtures.py` is a caller (lines 289 and 293). The render helpers `generated_view`, `fixture_view`, `policy_for` and `screen_lines` are in `tests/observe/test_render.py` (lines 35 to 61). The fixture variants are the JSON files in `src/superclaude/cli/observe/fixtures/`.

## Size cells (5, 8, 10 Runs against 50, 80, 100 sessions)

Covering test for all nine cells: `tests/observe/test_render.py::test_matrix_lines_fit_counts_are_k_of_n_and_overflow_names_the_total` (lines 99 to 118). It is parametrized over `n_rows` in 50, 80, 100 and `n_runs` in 5, 8, 10 and the widths 160, 116, 80, and it builds even ownership through `make_rows`. It uses the default screen policy only: no NO_COLOR run and no ASCII run.

| Cell (sessions, Runs) | Even ownership at 160, 116, 80 columns | NO_COLOR render | ASCII render |
|---|---|---|---|
| 50, 5 | test_matrix_lines_fit_counts_are_k_of_n_and_overflow_names_the_total | missing | missing |
| 50, 8 | same test | missing | missing |
| 50, 10 | same test | missing | missing |
| 80, 5 | same test | missing | missing |
| 80, 8 | same test | missing | missing |
| 80, 10 | same test | missing | missing |
| 100, 5 | same test | missing | missing |
| 100, 8 | same test | missing | missing |
| 100, 10 | same test | missing | missing |

`tests/observe/test_fixtures.py::test_make_rows_spreads_rows_over_distinct_runs` (line 288) checks the generator itself for (50, 5), (50, 10), (100, 8) and (80, 5).

## Cases

The six cases exist as fixture variants of fixed size, with shape tests and replay tests. Measured rows and Runs of the first cycle of each variant: `base` 80 rows over 8 Runs (grid cell 80, 8); `uneven` 80 rows over 5 Runs (run-a 60, run-b to run-e 5 each; grid cell 80, 5); `shared-unmapped` 3 rows over 2 Runs; `historical` 9 rows over 3 Runs; `duplicate-out-of-order` 4 rows over 1 Run; `missing-fields` 5 rows over 2 Runs (one row has no Run); `source-loss` 5 rows over 1 Run (later cycles fail); `golden-stale` 100 rows over 3 Runs (later cycles fail). Only `uneven` at (80, 5) and `base` at (80, 8) coincide with a grid cell. For every other case-and-cell pair no test builds the case at that cell, so it is "missing"; for `uneven` at (80, 5) the covering tests are named in the table, and they parse the fixture through a cycle but do not render it at 160, 116 and 80 columns, so that render is "missing".

| Case | Variant | Covering tests at the variant's own size | At the nine size cells |
|---|---|---|---|
| Uneven ownership | `uneven` | tests/observe/test_fixtures.py::test_uneven_shared_historical_and_missing_variants_have_their_shapes (60 rows in run-a); tests/observe/test_collector.py::test_every_other_variant_runs_through_a_cycle | cell (80, 5): fixture shape and cycle parse covered by the two tests, render at 160, 116, 80 missing; the other eight cells missing |
| Shared or unmapped worktrees | `shared-unmapped` | the same two tests | missing |
| Historical records | `historical` | the same two tests; `show_historical` is also exercised on `base` in tests/observe/test_render.py::test_every_line_fits_the_width_for_the_base_variant | missing |
| Duplicate and out-of-order events | `duplicate-out-of-order` | tests/observe/test_fixtures.py::test_duplicate_variant_has_duplicates_untimed_rows_and_a_backward_timestamp; tests/observe/test_collector.py::test_duplicate_variant_counts_duplicates_and_flags_the_backward_timestamp | missing |
| Stale sources | `source-loss`, `golden-stale` | tests/observe/test_collector.py::test_source_loss_fixture_publishes_failing_cycles_that_keep_the_last_good_snapshot; tests/observe/test_render.py::test_the_framed_ledger_screen_never_exceeds_the_height (`source-loss` is in `LEDGER_VARIANTS`); tests/observe/test_golden_contract.py replays `golden-stale` (lines 114 and 350) | missing (no variant is a grid cell) |
| Missing fields | `missing-fields` | tests/observe/test_fixtures.py::test_uneven_shared_historical_and_missing_variants_have_their_shapes; tests/observe/test_render.py::test_the_framed_ledger_screen_never_exceeds_the_height (`missing-fields` is in `LEDGER_VARIANTS`) | missing |

Counts above were measured by loading each variant's JSON; `base` (80 rows, 8 Runs) and `uneven` (60 rows in run-a) also match `tests/observe/test_fixtures.py` lines 91 and 111.

## What Task 5 adds

Every cell above marked "missing": the six cases at each of the nine size cells at 160, 116 and 80 columns (including the render of `uneven` at (80, 5)), and the NO_COLOR and ASCII renders of the nine size cells.
