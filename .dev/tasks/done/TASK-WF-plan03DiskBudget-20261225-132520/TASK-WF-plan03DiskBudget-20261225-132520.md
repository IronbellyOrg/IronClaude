---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan03DiskBudget-20261225-132520
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# The disk budget watcher survives a vanished folder, and its advice can be followed

Source: ./source.md
Goal: The background watcher of `superclaude eval run` keeps measuring after a folder vanishes during a measurement and still reports a later run that is over the budget, and the advice it prints names `--keep-home` in a form the command accepts.

## Constraints

- Only these files change: `src/superclaude/cli/eval/disk_budget.py`, `tests/cli/eval/test_disk_budget.py`, `docs/eval/retention.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py` and `tests/cli/eval/test_retention_policy.py` are not edited.
- `_compute_usage` keeps its name, its signature and its only caller `_poll_loop`. It still counts regular files only and does not follow links.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Not part of this plan: a run that goes over the budget and ends before the next measurement still exits 0.
- Use `uv` for every Python command.

## Phase 1: The watcher keeps measuring after a folder vanishes

## Task 1: Make `_compute_usage` in `src/superclaude/cli/eval/disk_budget.py` walk with `os.walk` and read each file inside one `try`

Audit finding C-0424. `DiskBudgetPoller._compute_usage` walks with `root.rglob("*")` and calls `entry.is_symlink()` outside the `try`. When a folder vanishes during the walk the exception leaves `_compute_usage`, and `_poll_loop` (its only caller, which has no `try`) ends the watcher thread, so the budget is no longer enforced.

First add two tests to `tests/cli/eval/test_disk_budget.py` (it already has the helpers `_write_bytes` and `_wait_for_breach`; add `import os`), run the file and save the failing output:

- `test_usage_skips_only_the_vanished_folder(tmp_path, monkeypatch)`: a run folder with `gone/a.bin` (1000 bytes), `kept/b.bin` (2000 bytes) and `c.bin` (500 bytes). `os.scandir` is replaced by a function that raises `FileNotFoundError` when it is called for the folder `gone` and calls the real `os.scandir` for every other path. `DiskBudgetPoller(run, max_disk_mb=1)._compute_usage()` returns 2500.
- `test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach(tmp_path, monkeypatch)`: a run folder with the subfolder `gone` holding one small file. `os.scandir` is replaced by a function that raises `FileNotFoundError` the first time it is called for `gone`, sets a `threading.Event` at that moment, and calls the real `os.scandir` otherwise. `Path.rglob` is replaced by a function that raises `FileNotFoundError` and sets the same event. A real `DiskBudgetPoller(run, max_disk_mb=1, tick_sec=0.02)` is started. The test waits for the event (at most 2 seconds, and asserts it was set), only then writes a file larger than 1 MB into the run folder with `_write_bytes`, and asserts `_wait_for_breach(poller)` is true and `poller.breach_detail()["usage_bytes"]` is larger than the budget. The poller is stopped in a `finally`.

Then change `_compute_usage`: keep the early `return 0` when the folder is missing; walk with `os.walk(root)` (links to folders are not followed, and a folder that cannot be listed is skipped, which is the default of `os.walk`); for each file name call `os.lstat` on the joined path inside one `try` that skips the entry on `OSError`, and add `st_size` only when `stat.S_ISREG(st_mode)` is true (a link is never a regular file under `lstat`, so the link check and the size read are the same call). Add `import os` and `import stat`. Correct the function's docstring and comments and the two sentences in the class docstring's "Notes" that name `Path.rglob`, so they describe the new walk.

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q` taken after adding the two tests and before changing `_compute_usage`; it shows `test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach` failing. The result of `test_usage_skips_only_the_vanished_folder` in that log is recorded as it is (it depends on the Python version).
- `./artifacts/t1-green.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q` after the change, with every test in the file passing.
- `_compute_usage` contains no call to `rglob`, and no file-system call on an entry outside a `try`.
- A link inside the run folder adds nothing to the result and regular files in nested folders are counted, as before: the existing test `test_symlinks_are_skipped` and the breach tests of the file pass without an edit.
- `_poll_loop` is not edited and `git diff --stat` shows no change to `src/superclaude/cli/eval/orchestrator.py` or `src/superclaude/cli/eval/commands.py`.

## Phase 2: The advice can be followed

## Task 2: Change the advice text to "run without --keep-home" in `src/superclaude/cli/eval/disk_budget.py` and `docs/eval/retention.md`, and write the pull request notes

Depends on: Task 1

Audit finding C-0515. `DISK_BUDGET_RETENTION_ADVICE` in `src/superclaude/cli/eval/disk_budget.py` says "and/or pass --keep-home False on the next invocation". `--keep-home` is a plain switch of `eval run` (`is_flag=True` in `src/superclaude/cli/eval/commands.py`), so the command refuses the word `False` after it. `docs/eval/retention.md`, section "Disk-budget breach advice", quotes the same text, and `tests/cli/eval/test_retention_policy.py` fails when the two differ.

First add `test_advice_gives_no_value_to_a_plain_flag` to `tests/cli/eval/test_disk_budget.py`: it imports the Click command `eval_run` from `superclaude.cli.eval.commands` and `DISK_BUDGET_RETENTION_ADVICE`, and for every option of the command that is a plain switch (`is_flag` true) and every spelling of that option asserts that the advice does not contain that spelling followed by white space and `True` or `False`. It also asserts that `--keep-home` is among the spellings checked, so the test cannot pass on an empty list. Run only this test and save the failing output.

Then replace the words "pass --keep-home False on the next invocation" by "run without --keep-home on the next invocation" in the constant, and make the same replacement in the quoted text in `docs/eval/retention.md`. Change nothing else in the constant or in the document. The comment above the constant stays true and is not edited.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-0424 and C-0515 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1830` and `Refs IronbellyOrg/IronClaude#1763`, and one line naming what is not done (a run that goes over the budget and ends before the next measurement still exits 0).

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q -k test_advice_gives_no_value_to_a_plain_flag` taken before the text change, showing the test failing.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py tests/cli/eval/test_retention_policy.py -q` after the change, with every test passing (tests that file already skips stay skipped).
- The advice still contains `disk-budget exceeded`, `--max-disk-mb`, `--keep-home` and `docs/eval/retention.md`, and `docs/eval/retention.md` contains the constant's text byte for byte.
- `src/superclaude/cli/eval/commands.py`, which prints the constant in `eval run`, is not edited.
- `./artifacts/pr-notes.md` exists and holds the two finding lines, the two `Refs` lines and the line about what is not done.
- Before the commit, `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/`, only the three files under Constraints. If the full run or `make lint` fails only in files outside those three, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
