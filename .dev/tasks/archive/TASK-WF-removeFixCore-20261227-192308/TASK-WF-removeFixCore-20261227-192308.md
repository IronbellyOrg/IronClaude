---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-removeFixCore-20261227-192308
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 07: remove the fix and rerun its tests (check 1, the core)

Source: ./source.md
Goal: `fix_removed.check.run(case, box)` sorts a past fix into proved, inconclusive or not proved, shown on a made-up repository.

## Constraints

- Change only under `.dev/eval-workspaces/exp-proof-checks/` and this task folder. New files only there: `fix_removed/check.py`, `rules/fix_removed.json`, `tests/test_fix_removed.py`.
- Change no file under a freeze: `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, their rule files and `frozen/`.
- At most 500 hand-written lines.
- No paid model call. No case list, screening, plants, unrelated-failure control, `text_only` label or pilot (part 08).
- The source repository is only read.
- Run only this folder's tests locally; the full suite runs on the pull request.

## Phase 1: The copy

## Task 1: Make the copy with the fix removed, and probe where code is imported from

Create `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py` and `rules/fix_removed.json`. A case id is a merge commit; before is its first parent. In the box: a `git clone --no-hardlinks` of the source repository, checked out at the case commit, every remote removed. Then, from `git diff --name-status --no-renames <case>^1 <case>`, put every path outside `tests/`, `.dev/` and `*.md` back to its first-parent state: restore modified and deleted files, delete added ones. Git calls use `common.git_env()`; a case or path that starts with `-` is refused, as in `common.git_show`.

The environment for every command that runs copied code is built from a short allow list (`PATH`, `LANG`, `LC_ALL`) plus a `HOME` and `TMPDIR` inside the box, `PYTHONPATH` set to the copy's `src`, and `UV_OFFLINE=1`. A probe runs the current Python, prints where `superclaude` and `superclaude.pytest_plugin` are imported from, and marks the case broken when either is outside the copy.

The rule file holds the design's values: `since` 2026-11-27, `scored` 40, `pilot` 5, `plants` 10, `plants_caught_min` 10, `median_seconds_max` 300, `test_run_seconds_max` 600.

Write the tests first in `tests/test_fix_removed.py`, on a made-up repository built in `tmp_path` whose `src/superclaude/` holds `__init__.py` and `pytest_plugin.py`, and see them fail before the code exists.

Acceptance criteria:
- A test shows the copy has no remote and the source repository's HEAD and `git status` are unchanged.
- A test shows every modified, deleted and added file outside `tests/`, `.dev/` and `*.md` is back to its first-parent state, and files inside those are kept.
- A test shows an import from outside the copy gives state `broken`, with a reason.
- A test shows a token variable set in the caller's environment does not reach the copied code.

## Phase 2: Run and sort

## Task 2: Run the changed tests with and without the fix and sort the case

Depends on: Task 1

In `fix_removed/check.py`, add `run(case, box, repo=common.REPO)` returning a row with exactly `common.ROW_KEYS`, shaped like `hook_replay/check.py` `_row` (`role` and `freeze` `pilot`, `seconds` 0; `proof.py` overwrites them later). Select the tests the change added or edited in `tests/**/test_*.py` with `testdiff.changed_tests`; when it reports `helper_changed`, the whole file runs; a new file runs whole. Run them once with the fix (before removal) and twice without it, `python -m pytest` through the current interpreter, cwd the copy, `-p no:cacheprovider`, results read from the JUnit XML report. Each run starts its own process group, which is killed on timeout or interrupt; the limit is `test_run_seconds_max`.

Over the tests that passed with the fix:
- `proved`: one has a `<failure>` in both runs without the fix whose message is not a missing name. No flag.
- `inconclusive`: none is proved and some test errors, fails only for a missing name (`ImportError`, `ModuleNotFoundError`, `AttributeError`, `NameError`, `TypeError` with `unexpected keyword argument`), does not appear, or differs between the two runs. No flag.
- `not_proved`: none fails without the fix in either run. One flag with `id`, `kind`, `where`, `evidence`.

State `left_out` with a reason and outcome `none`: no changed test function; no selected test passes with the fix; a run over the time limit. A test that fails or skips with the fix is ignored. State `broken`: the probe fails, or a step raises.

Acceptance criteria:
- On the made-up repository, a fix with a real test gives `proved` and the same fix with an always-passing test gives `not_proved` with one flag.
- A test that fails without the fix only for a missing name gives `inconclusive`.
- A case whose tests are all skipped, and a case with no changed test function, give `left_out`.
- A run over the limit gives `left_out` and leaves no process of that run alive.
- `common.write_row` accepts the row for each outcome, and `uv run pytest .dev/eval-workspaces/exp-proof-checks/tests -q` and `uv run ruff check .dev/eval-workspaces/exp-proof-checks` pass.
- `proof.py` already imports `fix_removed.check` by name; `proof.py prepare`, `pilot` and `run` for `fix_removed` still stop by name for the missing step or file, with `proof.py` unchanged.
