# Codegraph grounding

## Run state

- index_state: error
- checked_at: 2026-12-22T19:40:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- access: mcp (lookup tools listed), not used for any conclusion
- token: graph:parse_failed. The status answer listed "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)", which matches none of the guide's fresh or stale answers. The check ran before this package existed (during the design step); this run did not repeat it.

## Resolved symbols

Resolved with Grep and Read (the floor):

- plan_stage, plan_ledger, _empty_plan, _retry_decision, REFUSING_WHYS, _REFUSAL_TEXT in src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
- GitRunner allow-list ALLOWED in src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py
- split_for_limit, SaveUnit, SAVE_MAX_FILES, _DROPPABLE_TOPS, archive_worktree unit loop in scripts/worktree_cleanup.py
- main.add_command registrations in src/superclaude/cli/main.py
- _collect in scripts/ci_selection.py; the collection call in tests/ci_support/test_serial_guard.py

## Dependents

Recorded per task in the plan; each was found with Grep and Read, not with graph callers.

## Pre-check

Floor only (graph:parse_failed). Existing files named by tasks were confirmed present with one read-only existence check: the vcs scripts, tests under tests/vcs, tests/skills, tests/commands, tests/ci_support, tests/worktree_cleanup, scripts/ci_selection.py, scripts/worktree_cleanup.py, the protocol references and their plugin copies. New files (src/superclaude/cli/evidence, tests/evidence, vcs_evidence.py, measure_evidence_limits.py, precommit_dev_evidence_guard.sh) are created by tasks. Dependents of the touched symbols that no task names: other callers of the collection command in scripts/ci_selection.py and tests/ci_support/test_selection_check.py (reads a record file, no change expected, still to be re-verified in Task 8); tests/skills pins for the pr-submit and reflect wording (named generically in Tasks 15 and 16, to be found by grep during those tasks). Plugin copies of the reflect, troubleshoot, auggie-review and post-release skills were not individually confirmed as tracked; Task 16 checks with git ls-files.
