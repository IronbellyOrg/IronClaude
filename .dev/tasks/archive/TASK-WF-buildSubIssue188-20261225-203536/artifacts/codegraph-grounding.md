# Codegraph grounding: second plan for sub-issue 1887

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T20:33:33Z)
- checked_at: 2026-12-25T20:39:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- access: mcp
- Note: the experiment folder is under `.dev/`; its files were resolved with Grep and Read (the floor), which is normal evidence.

## Resolved symbols

- `.dev/eval-workspaces/exp-subtract-first/cases.py` (215 lines): `ROOT` (line 19), `CODE` (line 20), `ROLES` (line 21), `git(repo, *args, data=None)` (line 30), `kinds(repo, shas)` (line 35), `census` (line 41), `inputs` (line 185; its last two lines, 214 and 215, read the review, extras and attempt files of attempts 1 and 2 only).
- `.dev/eval-workspaces/exp-subtract-first/run.py` (108 lines): `HERE` (line 20), `LIST` (line 22), `prepare` (line 25), `save` (line 65), `main` (line 94).
- `.dev/eval-workspaces/exp-subtract-first/conftest.py` (6 lines): puts the folder on the import path for the tests.
- `.dev/eval-workspaces/exp-subtract-first/frozen/snapshot-list.tsv`: tab-separated, header `package task start_tree failed_tree accepted_tree`, 42 rows; `task` is a bare number; a snapshot that was never saved is the word `none` (two rows have one).
- `.dev/eval-workspaces/exp-subtract-first/frozen/cases.json`: key `cases` holds the 22 drawn cases, keyed `<package>/T<task>`.
- New files, not yet present: `size.py`, `counter.py`, `tests/test_size.py`, `tests/test_counter.py` in the same folder.
- Review files of a past task: `.dev/tasks/done/<package>/artifacts/retries/T<task>/`. Read today in `TASK-WF-buildIncrementI1-20261212-053710`, tasks 16 and 18:
  - `review-1.md` holds blocking finding lines such as `F1.1 sev=blocking trigger=B1 ac=scope at=<path>:<lines> anchor="..." ... family=<name> fix=...`.
  - `repair-2-1.md` holds, word for word, the blocking finding lines of round 2 that the repair was sent to fix.
  - `review-2.md` holds status lines for those findings (`F2.1 resolved` or `F3.1 open`), the blocking finding lines still open after the repair, and note lines. In task 16 the repaired finding line is still in `review-2.md` beside its `resolved` line; in task 18 the repaired finding line is only in `repair-2-1.md` and `review-2.md` holds `F3.1 open`.
  - Other files in the same folder: `prompt-<n>-<j>.md`, `probe-<n>-<j>.md`, `notes.md`, `q0-head`, `approach-2.md`, `attempt-2.diff`, `extras-2.log`, `advice-3-a.md`, `review-3.md`.
- Retry rules: `src/superclaude/skills/sc-implement-protocol/refs/retry.md` line 23 (briefs sit flat beside the task folders as `T<id>_brief-<n>.md`), line 160 (a repair file copies the blocking finding lines of the review of its round), line 161 (a repair exists for rounds 2 to 5 only, never for round 1).
- Task folders that can hold a past package: `.dev/tasks/done/`, `.dev/tasks/to-do/`, `.dev/tasks/archive/`.
- Measured on the 40 listed cases with both snapshots (start to accepted, paths under `.dev/`): the building run's own records are the package ledger `progress.md` (40 files), the files under `artifacts/retries/` (896 files, 130,233 added lines), and other run records under the package `artifacts/` folder (`diffs/`, `review-diffs/`, `superseded-prompts/`, `codegraph.md`); 14 cases also change a `.dev/decisions/issue-<N>.jsonl` file.

## Dependents

- `run.main`: called by `tests/test_cases.py:329` (`run.main(["--help"])`) and by the file's own `__main__` line. A new command must keep `prepare` and `save` working.
- `run.prepare`, `run.save`: called by `tests/test_cases.py`. Not changed by this plan.
- `cases.git`, `cases.kinds`, `cases.ROOT`, `cases.CODE`: used inside `cases.py` and `run.py` only; this plan only calls them.

## Pre-check

- Checked with Grep and Read (the experiment folder is under `.dev/`), 2026-12-25.
- Task 1: `cases.git` (line 30) and `cases.CODE` (line 20) exist; `size.py` and `tests/test_size.py` do not exist yet (new).
- Task 2: `cases.kinds` (line 35) exists and returns `tree`, another type or `missing`.
- Task 3: `counter.py` and `tests/test_counter.py` do not exist yet (new). The finding line and the status lines `open` and `resolved` were read in real review files (see Resolved symbols).
- Task 4: `run.main` is at line 94, `test_help_lists_the_commands` at `tests/test_cases.py:327`; `frozen/snapshot-list.tsv` has the stated header and 42 rows; `frozen/cases.json` has the key `cases` with 22 entries; the folders `.dev/tasks/done`, `.dev/tasks/to-do` and `.dev/tasks/archive` exist.
- Dependents of touched symbols that no task names: none. `run.main` has one test caller, named in Task 4.
- Count: 4 tasks checked, 0 files missing that should exist, 0 unresolved symbols, 0 unnamed dependents.
