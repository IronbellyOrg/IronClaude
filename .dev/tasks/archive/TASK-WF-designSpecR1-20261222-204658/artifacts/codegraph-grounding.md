# Codegraph grounding

## Run state

- index_state: error
- checked_at: 2026-12-22T19:40:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- access: mcp (lookup tools listed), not used for any conclusion
- token: graph:parse_failed. The status answer listed "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)", which matches none of the guide's fresh or stale answers. The check ran once in this run (during the design step, before the first package existed); the regeneration after the first review reuses that record and does not repeat it.

## Resolved symbols

Resolved with Grep and Read (the floor):

- plan_stage, plan_ledger, _empty_plan, _retry_decision, REFUSING_WHYS, _REFUSAL_TEXT in src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
- GitRunner allow-list ALLOWED in src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py (cat-file already allows -s and --batch-check, line 199)
- split_for_limit, SaveUnit, SAVE_MAX_FILES, _DROPPABLE_TOPS, archive_worktree unit loop, not_saved_name in scripts/worktree_cleanup.py
- main.add_command registrations in src/superclaude/cli/main.py; EXPECTED_TOP_LEVEL_COMMANDS in tests/cli/test_cli_registration.py (line 34)
- the allow-list of handoff-mark keys (cleanup.claim, cleanup.reason, cleanup.by, cleanup.at) in src/superclaude/cli/issue_pipeline/handoff.py (lines 467 to 470); step H5 of the coordinator handoff in src/superclaude/core/WORKER-CONTRACT.md (line 461)
- _collect in scripts/ci_selection.py; the collection call in tests/ci_support/test_serial_guard.py; the -qq example in docs/developer-guide/test-suite-and-ci.md (line 89)
- the old save rule in src/superclaude/commands/worktrees.md (line 17) and its wording test tests/commands/test_worktrees_command.py

## Dependents

Recorded per task in the plan; each was found with Grep and Read, not with graph callers.

## Pre-check

Floor only (graph:parse_failed). Filled after the plan is written.
