# Codegraph grounding (workflow run; package TASK-WF-issueSummary-20261222-233000)

## Run state

- index_state: fresh; checked_at 2026-12-22T19:53:29Z; worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1361; access mcp; tokens none (27757 references were pending from an interrupted index run, so every row was confirmed by Read before use).

## Resolved symbols

- `PUBLISH_FILES`, `publish_files`, `commit_published`, `hash_published_files`, `advance_stage`: `src/superclaude/cli/review/manifest.py` lines 54, 513, 558, 564, 277. `advance_cmd`: `src/superclaude/cli/review/manifest_cmd.py:196` (option :190, staging branch :226, hash branch :243-244).
- Name check: `tests/skills/test_issue_worker_agents.py` lines 352, 383, 399, 409, 472. Publish-path tests: `tests/review/test_review_manifest.py` lines 723 and 958.

## Dependents

- `manifest.py` is used by `scripts/reflect_shadow_exit.py`, `manifest_cmd.py` and four test files; `tests/skills/test_issue_worker_agents.py` is imported by three skill test files. `publish_files` has one source caller (`manifest_cmd.py:231`); tests call it directly.

## Pre-check

- Files, symbols and lines named by the tasks were confirmed by Read. The reviews of this plan (reflect report .dev/reflect/pre-issueSummary-20261222195948/REPORT.md, its two re-reviews and the Medium pass) added: the helper-style cap (`pragmatic-helper.md` 9568 of 9600 characters), the template placeholders in `02_mdtm_template_complex_task.md` lines 1363, 1367, 1425, and the panel engine resolving under `--env anthropic-only`.
- Earlier packages of this run are archived under `.dev/tasks/archive/` (TASK-WF-issueSummary-20261222-195253, -231651 and -232614).
