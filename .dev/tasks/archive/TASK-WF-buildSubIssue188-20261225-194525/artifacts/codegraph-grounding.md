# Codegraph grounding: plan for sub-issue 1887

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T19:25:12Z)
- checked_at: 2026-12-25T19:45:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- access: mcp
- Note: the experiment folder is under `.dev/`; its files were resolved with Grep and Read (the floor), which is normal evidence.

## Resolved symbols

- `.dev/eval-workspaces/exp-subtract-first/cases.py`: `ROOT` (line 19), `CODE` (line 20), `ROLES` (line 21), `git(repo, *args, data=None)` (line 30), `kinds(repo, shas)` (line 35), `census` (line 41; its rule for code and test files is on lines 71 and 72).
- `.dev/eval-workspaces/exp-subtract-first/run.py`: `prepare` (line 25), `save` (line 65), `main` (line 94), constant `HERE` (line 20).
- `.dev/eval-workspaces/exp-subtract-first/conftest.py`: puts the folder on the import path for the tests.
- `.dev/eval-workspaces/exp-subtract-first/frozen/cases.json`: key `cases` holds 22 cases, each with `package`, `task`, `start`, `failed`, `accepted`.
- New files, not yet present: `size.py`, `counter.py`, `tests/test_size.py`, `tests/test_counter.py` in the same folder.
- Review files of a past task: `.dev/tasks/done/<package>/artifacts/retries/T<task>/review-<n>.md` and `repair-<n>-<j>.md`. A blocking finding is one line, for example `F16.2 sev=blocking ... at=tests/review/test_review_handoff_prepare.py:529 ... family=committed-roles-in-test fix=...` (read in `TASK-WF-designSpec-20261223-003354`, task 16).
- All 22 drawn cases have `review-1.md` and `review-2.md`; 6 also have a `repair-2-1.md` or `repair-3-1.md`, 4 have a `review-3.md`.

## Dependents

- `run.main`: called by `tests/test_cases.py:329` (`run.main(["--help"])`) and by the file's own `__main__` line. A new command must keep `prepare` and `save` working.
- `run.prepare`, `run.save`: called by `tests/test_cases.py` (lines 135 to 285). Not changed by this plan.
- `cases.git`, `cases.kinds`, `cases.ROOT`, `cases.CODE`: used inside `cases.py` and `run.py` only; this plan only calls them.

## Pre-check

- Checked with Grep and Read (the experiment folder is under `.dev/`), 2026-12-25.
- Task 1: `cases.git` (line 30) and `cases.CODE` (line 20) exist; `size.py` and `tests/test_size.py` do not exist yet (new). `git diff --no-index --no-renames --numstat -z` was tried on two small folders outside the checkout: binary files print `-`, a new file prints `/dev/null` and the path under the second folder, exit code 1 for differing folders.
- Task 2: `cases.kinds` (line 35) exists and returns `tree`, another type or `missing`.
- Task 3: `counter.py` and `tests/test_counter.py` do not exist yet (new). The finding line shape was read in a real review file.
- Task 4: `run.main` is at line 94, `test_help_lists_the_commands` at `tests/test_cases.py:327`; `frozen/cases.json` has the key `cases` with 22 entries.
- Dependents of touched symbols that no task names: none. `run.main` has one test caller, named in Task 4.
- Count: 4 tasks checked, 0 files missing that should exist, 0 unresolved symbols, 0 unnamed dependents.
