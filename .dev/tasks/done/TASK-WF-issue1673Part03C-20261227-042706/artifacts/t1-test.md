# Task 1: tests before and after the change

sha256 before the first edit:

- `collect.py`: `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb`
- `test_collect.py`: `18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7`

Command (with `PYTHONDONTWRITEBYTECODE=1`): `uv run pytest .dev/eval-workspaces/exp-claim-preflight/test_collect.py -q -p no:cacheprovider`

## Run with `collect.py` unchanged

Result: `9 failed, 342 passed in 10.58s`. The failing tests:

- `test_t2_blocker_link_event_names_its_issue_under_blocked_by` (new, real shape)
- `test_t2_blocker_link_event_of_another_shape_is_a_failed_read[old key only]` (new)
- `test_t2_blocker_added_before_t_and_open_at_t_is_listed`
- `test_t2_blocker_added_after_t_is_not_listed`
- `test_t2_blocker_added_before_t_and_removed_after_t_is_listed`
- `test_t2_blocker_added_and_removed_before_t_is_not_listed`
- `test_t2_blocker_of_another_repository_is_left_out`
- `test_t2_missing_or_incomplete_history_of_a_counting_blocker_is_unreadable`
- `test_t2_blocker_named_only_by_its_repository_address_counts`

The last seven use one of the two changed helpers. The new tests `[no number]` and `[no repository]` passed, as the plan expects: the unchanged collector refuses every event without `blocking_issue`.

## Run after the change

Result: `351 passed in 9.93s` (347 tests before this task, 4 new).

## Lint

`uv run ruff check --no-cache` on `collect.py`, `test_collect.py` and `replay.py`: `All checks passed!`

## The old key

`grep -n blocking_issue` over the two files: one line, `test_collect.py:730`, the test that shows the old key is refused. None in `collect.py`.

sha256 after the change:

- `collect.py`: `0d7a6678f86193be2a48e5c05dc1ac7cb2b2bf854a1dbcc1fc16b9dbe2d90e56`
- `test_collect.py`: `e09314abf96af55203b246361143c63427b2ea2b7bb6d56913666fa88fc2309e`
