# Codegraph grounding

## Run state

- index_state: stale (the status call listed 23 files as "indexing in progress" and 4818 pending references right after the branch switch)
- access: mcp
- checked_at: 2026-12-26T21:34:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- token: graph:stale. No codegraph lookup was made in this run; Grep and Read served every step below.

## Resolved symbols

All in `.dev/eval-workspaces/exp-cost-recording/` (found with Grep, read with Read):

- `expcost/sessions.py:271` `_OPENER`: the pattern for a heredoc opener and its tag.
- `expcost/sessions.py:274` `_executed(command)`: blanks heredoc bodies that are not known to be executed.
- `expcost/sessions.py:231` `_bash_write(command)`: the first write to a task record in a shell command.
- `expcost/sessions.py:249` `_uses(command, name)`: whether a command runs or passes on a written file; it builds two patterns per call.
- `expcost/sessions.py` `_raw_calls(path)`: calls `_uses` for every written file of the session, for every shell call (lines 393 and 394).
- `expcost/realcheck.py`: `packages` (line 18), `candidates` (line 24, reads every session file and helper file of every matching projects folder into memory), `_writes_record` (line 40), `main` (line 65; it leaves its loop at line 115 after the first package that is read).
- `README.md`: section "Known limits" (line 106 holds the sentence on the real-file check); line 45 documents `main(argv)`.

## Dependents

- `_OPENER`: used only by `_executed` (`expcost/sessions.py:287`).
- `_executed`: called only by `_derive` (`expcost/sessions.py:328`). Pinned by `tests/test_totals_calls.py` (the heredoc tests from line 401 on) and `tests/test_rows.py` (`test_a_script_created_by_a_shell_heredoc_and_run_later_rejects_the_package`).
- `_uses`: called by `_executed` (line 303) and `_raw_calls` (lines 393, 394).
- `realcheck.main`, `realcheck.candidates`: called by `tests/test_realcheck.py` (lines 46, 80, 117). `tests/test_realcheck.py:96` checks that the README names only functions the code has, and `tests/test_incomplete_privacy.py:14` checks that `realcheck.py` imports the standard library only.

## Pre-check

Done with Grep and Read (graph:stale, no new readiness check). Plan: `./TASK-WF-issue1947-20261226-213419.md`.

- Task 1: `expcost/sessions.py`, `tests/test_totals_calls.py`, `tests/test_rows.py` and `README.md` exist; `_OPENER`, `_executed` and `_derive` resolve; the two tests named as neighbours exist. Dependents of `_OPENER` and `_executed` that the task does not name: none.
- Task 2: `expcost/realcheck.py` and `tests/test_realcheck.py` exist; `main`, `candidates`, `_raw_calls` and `_uses` resolve; the tests named exist. Dependents that the task does not name: none.
- Task 3: the README section "Known limits" and its entry on the real-file check exist (line 106). The folder `.dev/tasks/done` of this checkout holds 249 entries.
- Count: 3 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

