# Task 8 red-green record: last attempt, age and running-since in the engine status view

Date of the runs: 2026-12-21. Every command ran from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2`
with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`.

Change: `src/superclaude/cli/engine/cli.py` gains `_age_s` (seconds since `finished_at`, or since `started_at`
while the record is still `running`; None with no record), `_status` adds `age_s` to each engine-tick row,
and the text view of `status_command` adds `last_attempt_finished_at=<finished_at> age=<n>s` and, for a
`running` record, `running_since=<started_at>`. `_health` is untouched (600 s rule); nothing is written.

## New tests (`tests/engine/test_cli.py`)

| # | Test | Case |
|---|---|---|
| 1 | `test_a_recent_degraded_attempt_shows_its_finish_and_age` | degraded attempt finished 90 s ago |
| 2 | `test_a_killed_attempt_left_running_shows_running_since_and_a_large_age` | `running`, `started_at` 7200 s old |
| 3 | `test_a_module_with_no_record_shows_no_age_and_no_running_since` | no state file |

Each asserts the JSON output (`age_s`, `state`, `health`) and the text line.
The existing `test_the_json_form_of_status_keeps_its_shape` allowed-key set now also lists `age_s`.

## Red run (original `cli.py` restored from `git show HEAD:...`, tests unchanged)

Command: `uv run pytest tests/engine/test_cli.py -q -p no:cacheprovider -k <test name>`

| Test | Exit | Key line |
|---|---|---|
| 1 | 1 | `E   KeyError: 'age_s'` / `1 failed, 43 deselected` |
| 2 | 1 | `E   KeyError: 'age_s'` / `1 failed, 43 deselected` |
| 3 | 1 | `E   KeyError: 'age_s'` / `1 failed, 43 deselected` |

(An earlier red run of test 2 failed with a TypeError in the test's own record helper, a duplicate
`started_at` keyword; the helper was fixed and all three were re-run red as above.)
The edited `cli.py` was then put back (`git diff --stat`: 16 insertions in `cli.py`).

## Green run (Task 8 `cli.py`)

Same command per test: exit 0 each, `1 passed, 43 deselected`.

## Other checks

- `uv run pytest tests/engine/test_cli.py -q -p no:cacheprovider`: exit 0, `44 passed`
  (`test_status_lists_exactly_the_three_modules` still sees 3 module rows).
- `uv run pytest tests/engine -q -p no:cacheprovider`: exit 0, `585 passed`.
- `uv run ruff check` and `uv run ruff format --check` on `cli.py` and `test_cli.py`: exit 0.
