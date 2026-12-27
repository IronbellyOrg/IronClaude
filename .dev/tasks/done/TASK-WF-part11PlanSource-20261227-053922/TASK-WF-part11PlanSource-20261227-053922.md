---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part11PlanSource-20261227-053922
version: "1"
priority: Low
created_date: "2026-12-27"
---

# Part 11: one shared keep-or-replace copy step in the installers

Source: ./source.md
Goal: The step "keep the user's file, or save a copy and replace it" lives once, in `src/superclaude/cli/install_keep.py`, and the five installers call it with unchanged behaviour.

## Constraints

- No change in behaviour: every report line, count, failure text, exception type caught, backup and file outcome stays as it is. (C1) In particular, only `OSError` is caught around the save step, as today: any other error from it propagates out of the installer.
- Only these files may change: `src/superclaude/cli/install_keep.py`, `install_core.py`, `install_commands.py`, `install_agents.py`, `install_templates.py`, `install_user_setup.py` in the same folder, `tests/cli/test_install_keep.py`, and `CHANGELOG.md`.
- The file-writing helpers are not merged (issue 1773): `_write_settings`, `_private_copy`, the hook script installer and the skill folder installers are not touched. The plugin-copy fallback in `install_commands.py` is not touched (issue 1786).
- `tests/unit/test_cli_install.py` is not edited.
- Tests use a temporary HOME. Never run `superclaude install`, `install-skill`, `update` or `doctor` by hand; nothing is installed on this machine.
- `.claude/` is never staged; `.dev/tasks` is always staged. No commit and no push before the coordinator's word, and no full test run before it; (F5) `make test`, run on that word, passes before the commit. No new GitHub issue.

## Phase 1: Guard tests on today's code

## Task 1: Add guard tests for the two copies the shared table does not cover

File: `tests/cli/test_install_keep.py`.

Add a `commands` row to the `_ROWS` table (installer `install_commands(target_path=..., force=...)`, victims `*.md` in the target, noun `command`, kept note on). The command installer's report lines name a file as `/<stem>` and its failure lines as `<stem>`, so the row needs a way to say the report prefix (a new row field with an empty default) without changing what the other rows assert.

Add one test for the rules installer (`install_rules`, which uses `_copy_tree` in `src/superclaude/cli/install_user_setup.py`): edit one installed rule file, make only its replacement by `shutil.copy2` raise `OSError`, run with force, and assert that the run fails, the message reports the saved copy with its path and names the failed target, and the saved copy holds the edit. Also assert that an exception that is not an `OSError` raised by the replacement still propagates out of `install_rules`, as it does today.

(C1) Add one more test for a caller whose replacement clause is `except Exception` (`install_core_files`): edit one installed file, make only the save step's copy (the `shutil.copy2` whose destination is the `.bak.` file) raise `RuntimeError`, run with force, and assert that the `RuntimeError` propagates out of the installer, as it does today.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_keep.py` with a temporary HOME passes on the unchanged source, with the new `commands` row, the new rules test and the new save-step test (C1) among the tests; ./artifacts/t1-tests.md is its evidence summary.
- No file under `src/` changes in this task.
- The existing rows and tests of the file are unchanged in what they assert.

## Phase 2: One shared step

## Task 2: Move the one-file step into install_keep and call it from the five installers

Depends on: Task 1

Files: `src/superclaude/cli/install_keep.py`, `install_core.py`, `install_commands.py`, `install_agents.py`, `install_templates.py`, `install_user_setup.py`.

Add to `install_keep.py` one function for the save-and-replace step. It takes the shipped file, the target, whether the target existed when the caller looked (F2: the function does not check again), the caller's list of saved-copy paths, the error class the caller catches for the replacement, and whether to create the target's parent folder. It returns `None` when the file was replaced, otherwise the failure text. (C1) Its two steps have separate `try` blocks. When the target existed, it calls `backup_if_differs` inside a `try` that catches `OSError` only and returns `could not save a copy first, left untouched (<error>)`; a saved copy's path is appended to the caller's list before the replacement. Then, inside a second `try` that catches only the caller's error class, it creates the parent folder if asked, runs `shutil.copy2`, and returns the error's text on failure. Update the module's opening text to say this step lives here.

Call it from `install_core_files`, `install_commands`, `install_agents`, `install_templates` and `_copy_tree`. (F2) Each caller reads `target.exists()` outside every `try`, as today, so an error from that check still propagates; when the target exists and `force` is off the caller records the skip itself and does not call the function, and otherwise passes the result in. Each caller keeps: its loop, its names and labels, its counts and messages, and its note on kept files that differ (commands records it at the moment of the skip). (C1) Core, commands, agents and templates pass `Exception` as the replacement's error class and `_copy_tree` passes `OSError`; templates and `_copy_tree` ask for the parent folder; no caller wraps the call in a `try`, and each puts the returned failure text after its own name in its failure list. `_copy_tree` passes a local list when `backups` is None.

The callers outside these functions (`install_rules`, `install_output_styles`, `install_user_setup` and the command line) keep their signatures.

Acceptance criteria:
- (F1) `backup_if_differs` is called by none of `install_core.py`, `install_commands.py`, `install_agents.py`, `install_templates.py` and `install_user_setup.py`; the only call left outside `install_keep.py` is the one in `install_hooks.py`, which this plan does not touch. ./artifacts/t2-refs.md holds `git grep -n -E "backup_if_differs|copy2" -- src/superclaude/cli` after the change, with one line per remaining `copy2` use saying why it is not this step.
- (F4) ./artifacts/t2-tests.md is the evidence summary of `uv run pytest tests/cli/test_install_keep.py tests/cli/test_install_failures.py tests/cli/test_install_user_setup.py tests/cli/test_settings_write_safety.py tests/cli/test_update_command.py tests/unit/test_cli_install.py` with a temporary HOME; every test passes.
- The guard tests can fail: with the line that records the saved copy temporarily moved after the replacement, the `commands` row's `test_save_then_failed_replacement_keeps_the_backup` and the new rules test fail; and (C1) with the save step's clause temporarily widened to `except Exception`, the new save-step test fails; ./artifacts/t2-guard-red.md holds both runs, and the lines are restored (the tests run of the bullet above is made after the restore).
- `git diff --stat` over `src/` shows more lines deleted than added; ./artifacts/t2-diffstat.md holds it.
- `uv run ruff check` and `uv run ruff format --check` on the changed files pass; ./artifacts/t2-lint.md holds them.

## Phase 3: Changelog

## Task 3: Write the changelog entry and run the closing checks

Depends on: Task 2

File: `CHANGELOG.md`. Add one entry at the top of `## [Unreleased]`, titled "Changed: the installers share one copy step (issue 1766, part 11)", saying that the keep-or-save-and-replace step is now in one place and that nothing a user can see changes.

Acceptance criteria:
- The entry is at the top of `## [Unreleased]` and no other line of the file changes.
- `make lint` and `make sync-dev` followed by `make verify-sync` end with exit code 0; ./artifacts/t3-lint.md and ./artifacts/t3-sync.md are their evidence summaries.
