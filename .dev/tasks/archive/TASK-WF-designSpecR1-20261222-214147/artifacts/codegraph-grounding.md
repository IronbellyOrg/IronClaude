# Codegraph grounding

## Run state

- index_state: error
- checked_at: 2026-12-22T19:40:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1591
- access: mcp (lookup tools listed), not used for any conclusion
- token: graph:parse_failed. The status answer listed "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)", which matches none of the guide's fresh or stale answers. The check ran once in this run (during the design step, before the first package existed); the regeneration after the first review, the surgical repair after the second review and the Medium pass reuse that record and do not repeat it.

## Resolved symbols

Resolved with Grep and Read (the floor):

- plan_stage, plan_ledger, _empty_plan, _retry_decision, REFUSING_WHYS, _REFUSAL_TEXT in src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
- GitRunner allow-list ALLOWED in src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py (cat-file already allows -s and --batch-check, line 199)
- split_for_limit, SaveUnit, SAVE_MAX_FILES, _DROPPABLE_TOPS, archive_worktree unit loop, not_saved_name in scripts/worktree_cleanup.py
- main.add_command registrations in src/superclaude/cli/main.py; EXPECTED_TOP_LEVEL_COMMANDS in tests/cli/test_cli_registration.py (line 34)
- the allow-list of handoff-mark keys (cleanup.claim, cleanup.reason, cleanup.by, cleanup.at) in src/superclaude/cli/issue_pipeline/handoff.py (lines 467 to 470); the closed cleanup key set `_CLEANUP_KEYS` (line 103), its check in the record validator (line 219), the constructor (line 382) and the re-validation on every mark (line 635); step H5 of the coordinator handoff in src/superclaude/core/WORKER-CONTRACT.md (line 461)
- _collect in scripts/ci_selection.py; the collection call in tests/ci_support/test_serial_guard.py; the -qq example in docs/developer-guide/test-suite-and-ci.md (line 89)
- the old save rule in src/superclaude/commands/worktrees.md (line 17) and its wording test tests/commands/test_worktrees_command.py
- the saved-prompt comparison of the final review in src/superclaude/skills/sc-implement-protocol/refs/qa.md (line 297)

## Dependents

Recorded per task in the plan; each was found with Grep and Read, not with graph callers.

## Pre-check

Floor only (graph:parse_failed). Run on the plan after the first surgical repair: 84 repo-relative paths named in backticks; 64 exist; the 20 that do not exist are all files a task creates (the evidence package under `src/superclaude/cli/evidence/`, `vcs_evidence.py` and its plugin copy, `scripts/measure_evidence_limits.py`, `scripts/precommit_dev_evidence_guard.sh` and the new test files). The edited symbols named above resolve at the lines given. No dependent of a touched symbol was found that no task names, except those the two reviews already listed and the plan now covers (the frozen command roster test, the worktrees command wording test, the saved-prompt comparison in `qa.md`, the handoff record validator). The Medium pass added two sentences and changed no path or symbol.
