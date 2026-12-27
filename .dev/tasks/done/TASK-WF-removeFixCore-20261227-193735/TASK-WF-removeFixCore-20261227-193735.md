---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-removeFixCore-20261227-193735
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
- No paid model call. No case list, screening, plants, unrelated-failure control, `text_only` label, pilot or reader question (parts 08 and 09).
- The source repository is only read.
- Run only this folder's tests locally; the full suite runs on the pull request.

## Phase 1: The copy

## Task 1: Make the two copies, remove the fix in one, and probe where code is imported from

Create `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py` and `rules/fix_removed.json`. A case id is a merge commit; before is its first parent. A copy is a `git clone --no-hardlinks` of the source repository into the box, checked out at the case commit, with every remote removed. Two copies are made: one keeps the fix, and in the second the fix is removed before any code runs in it.

Removing the fix: from `git diff -z --name-status --no-renames <case>^1 <case>`, every path outside `tests/`, `.dev/` and `*.md` goes back to its first-parent state, with `git rm` for status `A` and `git checkout <case>^1 -- <path>` for every other status (a change of file type included), removals first. No file content is written by hand. Git calls use `common.git_env()`, and those that take a path use `git --literal-pathspecs`; a case that starts with `-` is refused, as in `common.git_show`.

Every command that runs copied code gets an environment built from a short allow list (`PATH`, `LANG`, `LC_ALL`) plus `HOME` and `TMPDIR` inside the box (each pytest call gets its own new empty pair (C1)), `PYTHONPATH` set to that copy's `src`, `PYTHONDONTWRITEBYTECODE=1` and `UV_OFFLINE=1`. A probe runs the current Python in each copy, prints where `superclaude` and `superclaude.pytest_plugin` are imported from, and marks the case broken when either is outside that copy. The module's opening comment states that this is not a sandbox, that old code can still read the user's files and the parent process's tokens under `/proc`, that a fixed path outside `HOME` and `TMPDIR` can carry state between runs, that removing the fix leaves staged changes (so a test that needs a clean tree fails only without the fix), and that a test starting Python with its own environment can import today's installed code.

The rule file holds `since` `2026-11-27 00:00:00 +0000`, `frozen_extra` (the same list as `rules/weaker_tests.json`), `scored` 40, `pilot` 5, `plants` 10, `plants_caught_min` 10, `median_seconds_max` 300, `test_run_seconds_max` 600 and `case_seconds_below` 100000 (`proof.py` `run_cases` requires the key and times a case again above it).

Write the tests first in `tests/test_fix_removed.py`, on a made-up repository built in `tmp_path` whose `src/superclaude/` holds `__init__.py` and `pytest_plugin.py`, and see them fail before the code exists.

Acceptance criteria:
- A test shows both copies have no remote and the source repository's HEAD and `git status` are unchanged.
- A test shows every modified, deleted and added file outside `tests/`, `.dev/` and `*.md` is back to its first-parent state in the second copy (a non-ASCII name and an executable bit included), and files inside those are kept.
- A test shows an import from outside a copy gives state `broken`, with a reason.
- A test shows a token variable set in the caller's environment does not reach the copied code.

## Phase 2: Run and sort

## Task 2: Run the changed test files in both copies and sort the case

Depends on: Task 1

In `fix_removed/check.py`, add `run(case, box, repo=common.REPO)` returning a row with exactly `common.ROW_KEYS`, shaped like `hook_replay/check.py` `_row` (`role` and `freeze` `pilot`, `seconds` 0; `proof.py` overwrites them later). Write this task's tests first and see them fail before the code exists.

Selection: for each added or modified `tests/**/test_*.py`, `testdiff.changed_tests(before, after)` (before is empty for a new file). The file is selected when `tests` is not empty or `helper_changed` is true. With `helper_changed` or a new file every test of the file counts, else only the changed ones.

Runs: once in the copy with the fix, twice in the copy without it. One `python -m pytest <file>` call per selected file (current interpreter, cwd the copy, `-p no:cacheprovider`, `--rootdir .`, its own `--junitxml` path, output to a file). No `file::test` argument is passed. Each call starts its own process group, killed on timeout or interrupt; the limit is `test_run_seconds_max`.

Matching: a selected test `Class.name` in `tests/a/test_x.py` matches the entries with classname `tests.a.test_x.Class` and name `name` after its `[...]` part is removed; each parameter variant is its own test. Duplicate entries for one test merge with failure over error over skipped over passed.

Over the tests that passed with the fix:
- `proved`: one has a failure in both runs without the fix whose message does not start with a missing-name error (`ImportError:`, `ModuleNotFoundError:`, `AttributeError:`, `NameError:`, or `TypeError:` containing `unexpected keyword argument`). No flag.
- `inconclusive`: none is proved and some test errors, fails for a missing name, does not appear (a file whose result file exists and holds a load error included) (F1), or differs between the two runs. No flag.
- `not_proved`: none fails without the fix in either run. One flag with `id`, `kind`, `where` = `src` and `evidence`.

State `left_out` with a reason and outcome `none`: no selected file; no selected test passes with the fix; a run over the time limit. A test that fails or skips with the fix is ignored. State `broken`: the probe fails; any run, with or without the fix, writes no result file and was not stopped by the time limit (reason holds the exit code) (F1); or a step raises (a test file that does not parse included).

Acceptance criteria:
- On the made-up repository, a fix with a real test gives `proved` and the same fix with an always-passing test gives `not_proved` with one flag whose `where` has a non-empty diff between the case and its first parent.
- A test that fails without the fix only for a missing name gives `inconclusive`.
- With two changed test files of which one cannot load without the fix, a real failure in the other still gives `proved`.
- A parametrized test and a class method are matched and can give `proved`.
- A test, written first, whose made-up test creates a marker file in `HOME` and fails when it already exists, does not come out `proved` (C1).
- A case whose tests are all skipped, and a case with no selected file, give `left_out`.
- A run over the limit gives `left_out` and leaves no process of that run alive.
- A run without the fix that writes no result file gives `broken`, with the exit code in the reason (F1).
- `common.write_row` accepts the row for each outcome, and `uv run pytest .dev/eval-workspaces/exp-proof-checks/tests -q` and `uv run ruff check .dev/eval-workspaces/exp-proof-checks` pass.
- `proof.py` already imports `fix_removed.check` by name; with `proof.py` unchanged, `proof.py prepare --check fix_removed` still stops by name because `screen` is not written yet.
