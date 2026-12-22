# Task 11 red-green record: the open pull request sweep source and its wake kinds

All runs from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1` and
`-p no:cacheprovider`. Raw output beside this file: `t11-run-red.txt` (before), `t11-run-green.txt` (after),
`t11-run-mutations.txt` (mutations; script kept at `/tmp/t11-rg/mutate.sh`), `t11-run-final.txt` (lint and wide runs).
No gh process was started against GitHub: unit tests replace `subprocess.run` and `probes._git`; two `integration`
tests run a fake `gh` shell script that they put first on `PATH`; the wide runs had a canary `gh` first on `PATH`
(`/tmp/t11-fakegh/gh`, logs and exits 1) and it was never called (no `calls.log` was written).

## What changed

- `src/superclaude/cli/sweep/pr_source.py` (new): `read(root, budget)` returns the pull requests and one `SourceCoverage`
  named `gh pr list`; `parse`; `WATCHED_REPO = "ironbellyorg/ironclaude"`.
- `src/superclaude/cli/sweep/probes.py`: `read_origin_repo` (the allowed `config --show-origin --list -z` read through
  `_origin_repo`), `gh_pr_list_argv(repo)` (the one list literal), `gh_pr_list(repo, timeout)` (`check_gh(argv)` then the one
  `subprocess.run`), `GhCallFailed`. `ALLOWED_GIT` is untouched (still four entries).
- `src/superclaude/cli/sweep/module.py`: `gather` adds the source and the rows; `SPEC.allowlist` names `gh` and `check_gh`.
- `src/superclaude/cli/sweep/models.py`, `classify.py`, `report.py`: `PullRequest`, `PR_ROW_CLASS`, `PR_ROW_RULE`,
  `SweepInput.pull_requests`, `SweepResult.pull_requests`, `report.pull_request_row`, rows appended to `to_json` `rows`.
- `src/superclaude/cli/coord_watch/changes.py`: `GONE_KINDS = {SOURCE_PR: "pr_gone"}`; a gone `pr:` row is announced as
  `pr_gone`, still only for a source scanned complete in that observation (the existing `source_of(row_id) not in scanned` guard).
  `observation.py` needed no edit (Tasks 4 and 5 already accept `pr:` ids and the source completeness).
- Tests: new `tests/sweep/test_pr_source.py` (46 test items); new cases in `tests/coord_watch/test_changes.py` (5 new tests, and the
  existing assertion in `test_a_partial_read_of_a_source_never_makes_its_rows_gone` now expects `pr_gone`) and
  `tests/engine/test_callsite_static.py` (4 new tests). Two existing tests were edited because they assert what Task 11
  changes: `tests/engine/test_allowlist_gh.py::test_the_allowlist_has_an_empty_gh_family_by_default` (the sweep spec now names the
  family; watch and asks stay empty) and `tests/sweep/test_probes_allowlist.py::test_probes_source_holds_no_write_verb_even_as_a_string`
  (`open`, the value of `--state open`, joins `dispatch` as a word allowed in `probes.py`; the Orca templates are still pinned
  verb-free by `test_fr021_forbidden_verbs_are_in_no_template_and_are_refused`).

## Run A: before the change

Command and result (from `t11-run-red.txt`):

| Command | Exit | Key line |
|---|---|---|
| `uv run pytest -p no:cacheprovider tests/sweep/test_pr_source.py -q` | 2 | `ImportError: cannot import name 'pr_source' from 'superclaude.cli.sweep'` (all 46 items cannot be collected, so each fails before the change) |
| `uv run pytest -p no:cacheprovider tests/coord_watch/test_changes.py -q -k '<the new and changed tests>'` | 1 | `2 failed, 4 passed`: a gone `pr:` row is announced as `row_gone` (`test_a_pull_request_gone_after_a_complete_read_is_pr_gone_after_the_hysteresis` and the changed `test_a_partial_read_of_a_source_never_makes_its_rows_gone`) |
| `uv run pytest -p no:cacheprovider tests/engine/test_callsite_static.py -q` | 1 | `3 failed, 9 passed`: `gh_pr_list_argv not found` (the three new static tests; the fourth new test, the renamed-function test, passes before the change by design) |

The 4 `test_changes.py` tests that passed before the change describe behaviour that Tasks 4 and 5 already gave (`pr_new` with the
default class, a failed source never gives `pr_gone`, a first seed not blocked by a failing source, a worker row still `row_gone`);
they are shown to fail under a temporary mutation (Run C). The renamed-function static test passes before the change because it
renames text inside a copy of `probes.py` and only needs `gh_pr_list_argv` to be absent; it is shown by M12.

## Run B: after the change

| Command | Exit | Result |
|---|---|---|
| `uv run pytest -p no:cacheprovider tests/sweep/test_pr_source.py -q` | 0 | `46 passed` |
| the same `test_changes.py -k` selection | 0 | `6 passed, 71 deselected` |
| `uv run pytest -p no:cacheprovider tests/engine/test_callsite_static.py -q` | 0 | `12 passed` |
| `test_allowlist_sweep.py`, `test_allowlist_gh.py`, `test_probes_allowlist.py` | 0 | `541 passed` (`ALLOWED_GIT` still has four entries; `tests/engine/test_allowlist_sweep.py` lines 20 to 24 unchanged) |

## Run C: temporary mutations (every source file restored after each; the md5 of the five touched source files was identical before and after: `RESTORED_IDENTICAL`)

Every mutation exits 1 with the listed failures (`t11-run-mutations.txt`).

| Id | Mutation | Failing tests (new test of this task) |
|---|---|---|
| M1 | a `gh pr list` source gap counts as a gap that blocks the seed (`observation.py`) | `test_a_first_seed_is_not_blocked_by_a_failing_pull_request_source` |
| M2 | a row is "gone" without its source scanned complete (`changes.py`) | `test_a_failed_pull_request_source_never_gives_pr_gone`, `test_a_partial_read_of_a_source_never_makes_its_rows_gone`, `test_a_partial_or_failed_read_never_makes_a_pull_request_gone`, `test_a_wrong_repository_adds_no_rows_and_never_makes_a_row_gone` |
| M3 | a `pr:` row goes through the class rule (`changes.py`) | `test_a_new_pull_request_is_pr_new_with_the_default_fixture_class` |
| M4 | `GONE_KINDS` empty: every gone row is `row_gone` | `test_a_pull_request_gone_after_a_complete_read_is_pr_gone_after_the_hysteresis`, `test_a_partial_read_of_a_source_never_makes_its_rows_gone`, `test_a_row_missing_after_a_complete_read_is_pr_gone` |
| M5 | every gone row is `pr_gone` | `test_a_worker_row_that_is_gone_is_still_row_gone` |
| M6 | the origin is not compared with `WATCHED_REPO` (`pr_source.py`) | `test_any_other_origin_is_unscanned_and_queries_nothing` (the SuperClaude-Org and the longer-name origins) |
| M7 | a result of exactly the limit counts as complete | `test_an_exact_limit_result_is_unscanned` |
| M8 | `check_gh(argv)` removed from `gh_pr_list` | 6 cases of `test_a_rejected_command_starts_no_process`, `test_a_command_outside_the_template_starts_no_process_through_the_source`, and the static `test_the_gh_process_start_takes_its_argv_from_the_function_and_is_checked_first` |
| M9 | a fixed 600 s deadline instead of the sweep budget | `test_a_slow_gh_ends_at_its_own_deadline_and_the_sweep_budget_survives`, `test_a_timeout_that_the_budget_cut_is_reported_as_the_budget`, `test_a_hung_gh_executable_is_stopped_inside_the_budget` |
| M10 | rows handed on in gh's order, not sorted | `test_a_complete_read_gives_sorted_rows_and_a_read_source`, `test_reordered_rows_are_not_a_change` |
| M11 | the real `gh_pr_list_argv` literal says `merge` | static `test_the_gh_argv_function_is_found_in_the_real_probes_and_fits_the_gh_template`, `test_the_same_source_with_merge_instead_of_list_does_not_fit_the_gh_template` |
| M12 | `gh_pr_list_argv` renamed in the real `probes.py` | the three static tests above |
| M13 | the sweep spec does not register `gh` | `test_the_spec_allowlist_carries_the_gh_template_and_its_check`, `test_the_allowlist_has_an_empty_gh_family_by_default` |
| M14 | `gather` does not set `pull_requests` | `test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload` |

## Other checks (`t11-run-final.txt`)

| Command | Exit | Result |
|---|---|---|
| `uv run ruff check` on the 12 touched Python files | 0 | `All checks passed!` |
| `uv run ruff format --check` on the same files | 0 | `12 files already formatted` (after `ruff format` reformatted two of the files I touched: the new test file and `pr_source.py`) |
| `uv run pytest tests/sweep tests/coord_watch tests/engine -q` | 0 | `2498 passed in 117.13s` (before the two edited tests were fixed, the same run had `2 failed, 2496 passed`) |
| `uv run pytest tests/asks tests/observe tests/skills/test_worker_contract.py -q` | 0 | `4329 passed in 80.76s` |
| `git diff -- src/superclaude/cli/coord_watch/policy.py` | 0 | empty: the watcher's send template and policy are unchanged (still one send) |
