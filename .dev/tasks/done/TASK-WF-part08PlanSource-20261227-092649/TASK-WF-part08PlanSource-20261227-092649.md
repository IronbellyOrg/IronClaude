---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part08PlanSource-20261227-092649
version: "1"
priority: High
created_date: "2026-12-27"
---

# Part 08: warn when the installer switches off the dangerous-mode permission prompt

Source: ./source.md
Goal: A run of `superclaude install` or `superclaude update` that adds `skipDangerousModePermissionPrompt` says in plain words what that switches off and how to get the question back.

## Constraints

- The default stays: `src/superclaude/cli/user_settings_defaults.json` is not changed.
- No other behaviour changes: what is written to the settings file, the backup, the return value's success flag and the other report text stay as they are.
- Nothing is built before the coordinator approves this plan.
- Besides this plan folder, only these files may change: `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md`, `CHANGELOG.md`.
- Tests use a temporary HOME. Never run `superclaude install`, `update` or `doctor` by hand; nothing is installed on this machine.
- No full local test run: the hosted checks on the pull request are the full gate. `.claude/` is never staged; `.dev/tasks` is always staged. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 08)", with no closing word.

## Phase 1: The warning

## Task 1: Print the warning when the run adds the setting

Files: `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_user_setup.py`.

First add the tests and see the new-warning test fail. Then, in `apply_settings_defaults`, when `skipDangerousModePermissionPrompt` is among the keys this run added and the write succeeded, add to the returned message one warning on its own line. It says that the installer switched off the safety question Claude Code asks before the mode that skips permission prompts, and that to get the question back the user sets `"skipDangerousModePermissionPrompt": false` in the settings file, named by its full path, because a deleted key is added again by the next install or update.

The only caller is `install_user_setup` in the same file, which joins the messages; it keeps working unchanged.

Acceptance criteria:
- On a fresh temporary HOME the returned message holds a line that says the safety question before the mode that skips permission prompts was switched off, with the words `skipDangerousModePermissionPrompt`, `false`, the full settings file path and the statement that deleting the key does not work; ./artifacts/t1-red.md shows the new test failing before the source change and ./artifacts/t1-tests.md shows the whole test file passing after it.
- A temporary HOME whose settings already hold the key, as `true` and as `false`, gets no warning and keeps its value.
- When the settings file cannot be written, the returned message holds no warning.
- The existing assertions of `tests/cli/test_install_user_setup.py` are unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/install_user_setup.py:705

## Phase 2: Guide and changelog

## Task 2: Document the undo step

Depends on: Task 1

Files: `docs/getting-started/installation.md`, `CHANGELOG.md`.

In the guide's table of defaults, fill the Notes cell of the `skipDangerousModePermissionPrompt` row: it switches off the safety question for the mode that skips permission prompts; set it to `false` to get the question back; deleting it does not work, the next run adds it again. Add one entry at the top of `## [Unreleased]` in `CHANGELOG.md`, titled "Changed: the installer says when it switches off the permission prompt (issue 1766, part 08)", saying the default is unchanged and the run now says so with the undo step.

Acceptance criteria:
- The table row carries the note and no other line of the guide changes.
- The changelog entry is at the top of `## [Unreleased]` and no other line of that file changes.
- `make lint` and `make verify-sync` end with exit code 0, and `tests/cli/test_verify_sync_hooks.py` passes; ./artifacts/t2-checks.md is their evidence summary.
