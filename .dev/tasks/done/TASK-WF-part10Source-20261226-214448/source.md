# Issue 1766, part 10: remove unused installer code (tidying with no change a user can see)

Source of this text: the part 10 comment on issue 1766 (https://github.com/IronbellyOrg/IronClaude/issues/1766#issuecomment-8076153368), the coordinator's order of 2026-12-26 21:25 UTC, and a reading of the code at commit 80518b6f6d (branch `ironbelly/issue-1766-p10`).

## Background

An audit of the installer found code that only its own tests use, and a misleading comment. Read at commit 80518b6f6d:

1. `src/superclaude/cli/install_hooks.py:650-662` holds `_SESSION_ID_PATTERN` and `validate_session_id`. The only other uses of `validate_session_id` in the repository are the import at `tests/cli/test_install_hooks.py:35` and the test `test_session_id_validator` at `tests/cli/test_install_hooks.py:542-553` (with its section comment). `CHANGELOG.md:1214` names it in a released entry (history). `re` stays imported in `install_hooks.py`, because `_CCSESSION_SCRIPT` (`:119`) uses it.
2. `src/superclaude/cli/prompt_policy.py` (17 lines) loads `src/superclaude/core/BASH_INSPECTION_POLICY.md` at import. Its only importer is `tests/cli/test_bash_inspection_policy.py:8-11`, which uses `load_bash_inspection_policy` (`:18`) and `BASH_INSPECTION_POLICY` (`:20`, `:41`). `PROJECT_INDEX.json:93` lists the file name.
3. The comment above `_FRESHNESS_SCRIPTS` (`src/superclaude/cli/install_hooks.py:34-36`) says the list holds the freshness scripts; the list holds every shipped hook script. The name is used by the `Makefile` (`:361-377`), an evaluation suite, tests and documents, and stays.

## Tasks

### Task 1: delete the unused session id check

Before the edit, run and save the output of `git grep -n -F 'validate_session_id' -- . ':!.dev' ':!.claude-audit'` and `git grep -n -F '_SESSION_ID_PATTERN' -- . ':!.dev' ':!.claude-audit'`.

Then delete `_SESSION_ID_PATTERN` and `validate_session_id` from `src/superclaude/cli/install_hooks.py`, and in `tests/cli/test_install_hooks.py` delete the import of `validate_session_id`, the test `test_session_id_validator` and its section comment. Nothing else in either file changes. The released line `CHANGELOG.md:1214` is history and stays as written.

AC:
- The saved search output from before the edit is in the task's artifacts and lists every hit.
- After the edit, `git grep -n -F 'validate_session_id' -- . ':!.dev' ':!.claude-audit'` prints only the `CHANGELOG.md` lines (the released history line and the new entry of Task 4), and the search for `_SESSION_ID_PATTERN` prints nothing.
- `import re` stays in `install_hooks.py` and `uv run ruff check src/superclaude/cli/install_hooks.py tests/cli/test_install_hooks.py` passes.
- No other function, list or registration in `install_hooks.py` changes (`git diff` of the file shows only the deleted block and the comment of Task 3).

### Task 2: delete the prompt policy module

Before the edit, run and save the output of `git grep -n -F 'prompt_policy' -- . ':!.dev' ':!.claude-audit'`, and the same for `load_bash_inspection_policy` and for `BASH_INSPECTION_POLICY` (the last one has many hits for the policy file's own name; the plan lists which hits are uses of the deleted module's constant).

Then delete `src/superclaude/cli/prompt_policy.py` with `git rm`, change `tests/cli/test_bash_inspection_policy.py` to read `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly (it already defines `CORE`; the text is read with `encoding="utf-8"` and stripped, as the deleted loader did), and remove `"prompt_policy.py"` from the list at `PROJECT_INDEX.json:93`.

AC:
- The saved search output from before the edit is in the task's artifacts.
- After the edit, `git grep -n -F 'prompt_policy' -- . ':!.dev' ':!.claude-audit'` and the search for `load_bash_inspection_policy` print nothing outside `CHANGELOG.md`.
- The three tests of `tests/cli/test_bash_inspection_policy.py` keep every assertion they have today except `policy == BASH_INSPECTION_POLICY` (which compared the loader with its own constant), and pass: `uv run pytest tests/cli/test_bash_inspection_policy.py -q` with a temporary HOME.
- `PROJECT_INDEX.json` is still valid JSON and only that one name left the list.

### Task 3: correct the comment above the hook script list

In `src/superclaude/cli/install_hooks.py`, replace the first paragraph of the comment above `_FRESHNESS_SCRIPTS` (the three lines that say where the freshness scripts live) with a comment that says: the list holds every shipped hook script that the installer copies to `~/.claude/hooks/`; the name is historical (it began with the freshness scripts); `make verify-sync` requires every script under `src/superclaude/hooks/scripts/` to be listed here. The NOTE paragraph on `freshness-file-changed.sh` stays. The name `_FRESHNESS_SCRIPTS` and every entry of the list stay unchanged.

AC:
- `git diff` shows a comment-only change there: no list entry added, removed or reordered.
- `git grep -n -F '_FRESHNESS_SCRIPTS' -- . ':!.dev' ':!.claude-audit'` prints the same lines before and after (saved output of both in the artifacts).
- `make verify-sync` passes.

### Task 4: the changelog entry

In `CHANGELOG.md`, add one unreleased entry for part 10 (in the form of the neighbouring issue 1766 entries) that says in plain words: the unused session id check `validate_session_id` and the unused module `prompt_policy.py` were removed, the comment above the hook script list was corrected, and nothing a user can see changes.

AC: the entry is there; no other entry changes; the line names "issue 1766, part 10".

### Task 5: the affected tests and checks pass

AC:
- `uv run pytest tests/cli/test_bash_inspection_policy.py tests/cli/test_verify_sync_hooks.py tests/cli/test_settings_write_safety.py -q` passes, run with a temporary HOME.
- `tests/cli/test_install_hooks.py` passes. The worker's session guard refuses a command that names this file, so the worker sends the coordinator the exact command and the coordinator runs it and sends back the log; the log is recorded in the artifacts.
- `make lint`, `make sync-dev` and `make verify-sync` pass.
- `git diff --stat origin/integration` shows fewer lines under `src/` than before (more deleted than added).
- `grep -rn "prompt_policy\|validate_session_id" src tests` prints nothing.

## Constraints

- For each file or function that is removed, the reference search (`git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'`) is run and saved before the change, every hit is updated or named with the reason it stays, and the tests pass afterwards. Removing a file is never a result by itself.
- Each of the six audit statements gets exactly one outcome, recorded in the plan's artifacts for the pull request text: C-0529 and C-1243 (session id check: removed with its test), C-1404 (comment corrected, name kept), C-1217, C-0585 and C-0230 (module removed, the test reads the policy file directly).
- If a removal would change something a user can see, or touches a guard or a check that anything other than its own test uses, stop and ask the coordinator.
- No change to any behaviour: no failing-first test exists for this part, and none is invented.
- Nothing is installed on this machine; `superclaude install`, `update`, `install --list` and `doctor` are never run by hand; every test uses a temporary HOME; never the real home folder.
- `tests/unit/test_cli_install.py` is not edited.
- The full test run is not part of this plan: it is run only after the coordinator says so.

## Out of scope

Renaming `_FRESHNESS_SCRIPTS`; the merge of the file-writing helpers (issue 1773: C-0687, C-1242); the removal of the fallback to the plugin copy (issue 1786: C-1240, C-1383); the fallback to a `skills/` folder at the repository root (issue 1787); line numbers of `install_hooks.py` quoted in documents under `docs/`; the released changelog line `CHANGELOG.md:1214`.

## Non-goals

No new option, no new file under `src/`, no new test, no GitHub issue, no merge, no force push, no rebase.

## Revision 1

- Replaces package: TASK-WF-part10Source-20261226-212827 (archived under .dev/tasks/archive/TASK-WF-part10Source-20261226-212827/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-part10Source-20261226-212827/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part10Source-20261226-214121 (archived under .dev/tasks/archive/TASK-WF-part10Source-20261226-214121/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/archive/TASK-WF-part10Source-20261226-214121/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
