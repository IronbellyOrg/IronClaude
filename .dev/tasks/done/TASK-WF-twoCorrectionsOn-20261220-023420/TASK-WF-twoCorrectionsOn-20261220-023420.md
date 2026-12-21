---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-twoCorrectionsOn-20261220-023420
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Correct the hook reminder description and guard test for issue 1552

Source: ./source.md
Goal: Describe when the reminder skips search and show both defects caused by one guard path regression.

## Constraints

- This is a separate correction package for the two findings in `.dev/issues/1552/final-review.md`. Preserve the original plan, ledger, review and all previous evidence. Do not reopen, edit or supersede the earlier package.
- Wait for the running suite to finish before changing inputs. Only the installer comment and existing test below may change. No production behavior change, new test, dependency, fixture, import, project settings edit or unrelated work.
- Keep Tier 0 for helpers by inheritance, without overrides. No commit, push or pull request in this correction plan.

## Phase 1: Match the routing rule

## Task 1: Correct the installer reminder comment

In `src/superclaude/cli/install_hooks.py`, replace only the comment above `sc-recommend-phase0.sh` in `_FRESHNESS_SCRIPTS`. Use `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` and `src/superclaude/hooks/hooks.json` as read-only references for the reminder and registration.

Acceptance criteria:
- The comment describes an advisory, fail-open reminder registered by `hooks.json` for every project under `PreToolUse` with matcher `Skill`. It says that a local routing guide match skips the Auggie query, not that every recommendation requires a search.
- The task diff changes only that comment. The `_FRESHNESS_SCRIPTS` entries used by `_copy_scripts` and the executable installer code stay unchanged.

## Phase 2: Diagnose the single path regression

## Task 2: Report both failures in the existing settings test

In `tests/cli/test_install_hooks.py`, change only `test_project_settings_hooks_use_installed_copies`. Collect the missing installed guard and invalid prefix diagnostics before asserting so neither check masks the other. Keep the test independent of local hook copies.

Acceptance criteria:
- Across all events in `.claude/settings.json`, require `$HOME/.claude/hooks/reject-workspace-writes.sh`, require the `$HOME/.claude/hooks/` prefix on every command containing `.claude/hooks/`, verify installed basenames against `_FRESHNESS_SCRIPTS` from `src/superclaude/cli/install_hooks.py`, and forbid `sc-recommend-phase0` in every command.
- The existing test passes on the current settings. Save the passing result in `./artifacts/t2-guard.log`.
- In a private scratch directory, copy the corrected test file and settings with their relative layout. Change only the copied guard path to `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh`. Run the same test once on that copy without a local hooks directory. Save the one-line settings diff, test invocation, failure output identifying both the missing installed guard and wrong prefix, and exit code 1 in `./artifacts/t2-guard.log`.
