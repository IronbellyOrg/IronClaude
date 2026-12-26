---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part10Source-20261226-214121
version: "1"
priority: Low
created_date: "2026-12-26"
---

# Issue 1766, part 10: remove unused installer code

Source: ./source.md
Goal: The unused session id check and the unused prompt policy module are gone, the comment above the hook script list says what the list holds, every reference found by a saved search is updated or named with the reason it stays, the affected tests pass, and nothing a user can see changes.

## Constraints

- For each file or function that is removed, the reference search `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'` is run and saved before the change, every hit is updated or named with the reason it stays, and the tests pass afterwards. Removing a file is never a result by itself.
- If a removal would change something a user can see, or touches a guard or a check that anything other than its own test uses, stop and ask the coordinator.
- No behaviour changes: no failing-first test exists for this part and none is invented. No new test, no new option, no new file under `src/`.
- Nothing is installed on this machine; `superclaude install`, `update`, `install --list` and `doctor` are never run by hand; every test run uses a temporary HOME; never the real home folder.
- `tests/unit/test_cli_install.py` is not edited. The name `_FRESHNESS_SCRIPTS` and every entry of that list stay unchanged.
- The worker's session guard refuses a command that names `tests/cli/test_install_hooks.py`: the worker sends the coordinator the exact command, and the coordinator runs it and sends back the log. The worker does not respell the command.
- The full test run is not part of this plan: it is run only after the coordinator says so.
- Out of scope: renaming `_FRESHNESS_SCRIPTS`; the file-writing helpers (issue 1773); the fallback to the plugin copy (issue 1786); the fallback to a `skills/` folder at the repository root (issue 1787); line numbers of `install_hooks.py` quoted in documents under `docs/`; the released changelog line `CHANGELOG.md:1214`.
- Non-goals: no GitHub issue, no merge, no force push, no rebase.

## Phase 1: Remove the unused code

## Task 1: Delete the unused session id check and its test

Source section: `./source.md`, "Task 1" and item 1 of "Background". Settles audit statements C-0529 and C-1243.

Before any edit, save the reference searches as evidence: run `git grep -n -F 'validate_session_id' -- . ':!.dev' ':!.claude-audit'` and `git grep -n -F '_SESSION_ID_PATTERN' -- . ':!.dev' ':!.claude-audit'`, each through `superclaude evidence capture --kind command --out <name>.md --owner TASK-WF-part10Source-20261226-212827 -- <command>`, into `./artifacts/t1-refs-before-validate.md` and `./artifacts/t1-refs-before-pattern.md`. The hits expected (read at commit 80518b6f6d) are: `src/superclaude/cli/install_hooks.py:650`, `:653` and `:662`; `tests/cli/test_install_hooks.py:35` and `:548-553`; and `CHANGELOG.md:1214`. If the search shows any other hit, stop and ask the coordinator.

Then change two files:

- `src/superclaude/cli/install_hooks.py`: delete `_SESSION_ID_PATTERN` (`:650`) and the function `validate_session_id` (`:653-662`) with the blank lines that belong to them. `import re` (`:25`) stays, because `_CCSESSION_SCRIPT` (`:119`) uses it.
- `tests/cli/test_install_hooks.py`: delete the name `validate_session_id` from the import at `:32-36`, and delete the section comment "Bonus: session_id sanitization helper" (`:542-544`) with the test `test_session_id_validator` (`:547-553`).

The released line `CHANGELOG.md:1214` describes an earlier release and stays as written; the reason is recorded in `./artifacts/t1-outcome.md`.

Acceptance criteria:
- `./artifacts/t1-refs-before-validate.md` and `./artifacts/t1-refs-before-pattern.md` exist, were written before the edit, and list every hit named above.
- After the edit, `git grep -n -F 'validate_session_id' -- . ':!.dev' ':!.claude-audit'` prints only `CHANGELOG.md` lines, and the search for `_SESSION_ID_PATTERN` prints nothing (exit code 1); both captured in `./artifacts/t1-refs-after.md`.
- `git diff -- src/superclaude/cli/install_hooks.py` shows only the deleted pattern and function: no other function, list or registration changes, and `import re` is still there.
- `git diff -- tests/cli/test_install_hooks.py` shows only the removed import name, the removed section comment and the removed test.
- `uv run ruff check` on the two changed files passes; summary in `./artifacts/t1-lint.md`.
- `tests/cli/test_install_hooks.py` passes in a run with a temporary HOME. The coordinator runs it on the worker's exact command and sends the log; `./artifacts/t1-install-hooks-tests.md` holds the command, who ran it, the pass and fail counts and the last lines of the log.
- `uv run pytest tests/cli/test_settings_write_safety.py tests/cli/test_verify_sync_hooks.py -q` passes with a temporary HOME (the safety tests of the shared settings writer of part 02 and the tests that read the hook script list); summary in `./artifacts/t1-tests.md`.
- `./artifacts/t1-outcome.md` states one outcome for C-0529 and one for C-1243 (the check and its test are removed; its trailing-newline fault goes with it) and names the hit that stays (`CHANGELOG.md:1214`) with the reason.

## Task 2: Delete the prompt policy module and make its test read the policy file

Source section: `./source.md`, "Task 2" and item 2 of "Background". Settles audit statements C-1217, C-0585 and C-0230.

Before any edit, save the reference searches as evidence, each through `superclaude evidence capture --kind command --out <name>.md --owner TASK-WF-part10Source-20261226-212827 -- <command>`: `git grep -n -F 'prompt_policy' -- . ':!.dev' ':!.claude-audit'` into `./artifacts/t2-refs-before-module.md`, `git grep -n -F 'load_bash_inspection_policy' -- . ':!.dev' ':!.claude-audit'` into `./artifacts/t2-refs-before-loader.md`, and `git grep -n -w -F 'BASH_INSPECTION_POLICY' -- '*.py'` into `./artifacts/t2-refs-before-constant.md` (the word form in Python files, because the policy file's own name `BASH_INSPECTION_POLICY.md` appears in many documents and is not the deleted constant). The hits expected (read at commit 80518b6f6d) are: `src/superclaude/cli/prompt_policy.py:8` and `:17`; `tests/cli/test_bash_inspection_policy.py:8-10`, `:18`, `:20` and `:41`; and `PROJECT_INDEX.json:93`. A Python hit that only names the file `BASH_INSPECTION_POLICY.md` as text is not a use of the constant and stays. If the search shows an importer of the module other than that test, stop and ask the coordinator.

Then change three files:

- `src/superclaude/cli/prompt_policy.py`: delete it with `git rm`.
- `tests/cli/test_bash_inspection_policy.py`: remove the import of `superclaude.cli.prompt_policy` (`:8-11`). Read the policy text from the file the deleted loader read, `CORE / "BASH_INSPECTION_POLICY.md"` (`CORE` is defined at `:14`), with `encoding="utf-8"` and stripped as the loader did, and use that text in `test_policy_resource_contains_required_contract` (`:17-28`) and in the comparison with the installed copy in `test_core_install_and_listing_include_policy` (`:36-44`). The assertion `policy == BASH_INSPECTION_POLICY` (`:20`) compared the loader with its own constant and is removed; every other assertion of the three tests stays.
- `PROJECT_INDEX.json`: remove the entry `"prompt_policy.py"` from the list `other_files` at `:93`; nothing else in the file changes.

Acceptance criteria:
- The three `./artifacts/t2-refs-before-*.md` files exist, were written before the edit, and list every hit named above.
- After the edit, `git grep -n -F 'prompt_policy' -- . ':!.dev' ':!.claude-audit'` and the search for `load_bash_inspection_policy` print nothing outside `CHANGELOG.md`; captured in `./artifacts/t2-refs-after.md`.
- `src/superclaude/cli/prompt_policy.py` no longer exists and `git status` shows it as deleted.
- `uv run pytest tests/cli/test_bash_inspection_policy.py -q` passes with a temporary HOME, with three tests; summary in `./artifacts/t2-tests.md`.
- `git diff -- tests/cli/test_bash_inspection_policy.py` shows that the only assertion removed is `policy == BASH_INSPECTION_POLICY`.
- `PROJECT_INDEX.json` still parses as JSON (`uv run python -c "import json; json.load(open('PROJECT_INDEX.json'))"`), and its diff shows only the one name removed.
- `uv run ruff check tests/cli/test_bash_inspection_policy.py` passes.
- `./artifacts/t2-outcome.md` states one outcome each for C-1217, C-0585 and C-0230 (the module is removed; the test reads `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly, so nothing reads a file at import any more).

## Phase 2: Correct the comment and record the change

## Task 3: Correct the comment above the hook script list

Depends on: Task 1

Source section: `./source.md`, "Task 3" and item 3 of "Background". Settles audit statement C-1404.

Before the edit, capture `git grep -n -F '_FRESHNESS_SCRIPTS' -- . ':!.dev' ':!.claude-audit'` into `./artifacts/t3-refs-before.md`.

In `src/superclaude/cli/install_hooks.py`, replace the first paragraph of the comment above `_FRESHNESS_SCRIPTS` (`:34-36`, the three lines that say the paths are the script names and where the freshness scripts live) with a comment that says three things: the list holds every shipped hook script that the installer copies to `~/.claude/hooks/`; the name is historical, because the list began with the freshness scripts; and `make verify-sync` requires every script under `src/superclaude/hooks/scripts/` to be listed here. The fact that `session-init.sh` comes from `src/superclaude/scripts/` stays in the comment. The NOTE paragraph on `freshness-file-changed.sh` (`:38-44`) stays as written. Only comment lines change.

Acceptance criteria:
- `git diff -- src/superclaude/cli/install_hooks.py` shows, besides the deletion of Task 1, only changed comment lines above `_FRESHNESS_SCRIPTS`: no list entry is added, removed or reordered, and the name is unchanged.
- The same search after the edit, captured in `./artifacts/t3-refs-after.md`, lists the same files and the same number of lines as `./artifacts/t3-refs-before.md`.
- `make verify-sync` passes; summary in `./artifacts/t3-verify-sync.md`.
- `./artifacts/t3-outcome.md` states one outcome for C-1404: the comment is corrected and the name is kept, because the `Makefile`, an evaluation suite, tests and documents use it; the session id check, which was the helper used only by a test, is removed by Task 1.

## Task 4: Add the changelog entry and record the closing checks

Depends on: Task 1, Task 2, Task 3

Source section: `./source.md`, "Task 4" and "Task 5".

In `CHANGELOG.md`, under `## [Unreleased]`, add one entry for this part in the form of the neighbouring issue 1766 entries. Its heading names "issue 1766, part 10". Its lines say in plain words: the unused session id check `validate_session_id` was removed from the hook installer; the unused module `src/superclaude/cli/prompt_policy.py` was removed and its test now reads the policy file directly; the comment above the hook script list `_FRESHNESS_SCRIPTS` now says that the list holds every shipped hook script and that the name is historical; nothing a user can see changes. No other entry changes, the released line `CHANGELOG.md:1214` included.

Then run the closing checks and save each summary under `./artifacts/`.

Acceptance criteria:
- The new entry is under `## [Unreleased]`, names "issue 1766, part 10", and `git diff -- CHANGELOG.md` shows only added lines.
- `make lint` passes; summary in `./artifacts/t4-lint.md`.
- `make sync-dev` and then `make verify-sync` pass; summary in `./artifacts/t4-verify-sync.md`.
- `uv run pytest tests/cli/test_bash_inspection_policy.py tests/cli/test_verify_sync_hooks.py tests/cli/test_settings_write_safety.py -q` passes with a temporary HOME; summary in `./artifacts/t4-tests.md`.
- `grep -rnI "prompt_policy\|validate_session_id" src tests` prints nothing (exit code 1); captured in `./artifacts/t4-grep.md`. The option `-I` leaves out compiled files that earlier test runs left in `__pycache__` folders, which git ignores and which are not source.
- `git diff --stat origin/integration -- src` shows more deleted lines than added lines; captured in `./artifacts/t4-diffstat.md`.
- `./artifacts/t4-audit-outcomes.md` lists the six audit statements C-0529, C-1243, C-1404, C-1217, C-0585 and C-0230, each with exactly one outcome and the file that shows it, ready to be copied into the pull request text together with the saved reference searches of Tasks 1 to 3.
