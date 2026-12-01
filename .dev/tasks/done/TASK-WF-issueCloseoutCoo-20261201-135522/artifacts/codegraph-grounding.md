# Codegraph grounding (plan TASK-WF-issueCloseoutCoo-20261201-135522, repaired from TASK-WF-issueCloseoutCoo-20261201-134126)

## Run state

- index_state: fresh (codegraph_status, 4561 files, 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-01T13:42Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771
- access mode: MCP tools; no graph:* token
- Note: Markdown and YAML text edits are not symbols, so the Grep/Read floor grounds those; codegraph outlined the one Python test file.

## Resolved symbols

- tests/skills/test_worker_contract.py: helpers `_contract` (line 887), `_duties`, `_bullet`, `_without`; last pre-existing Post-merge anchor `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash`; write-verb audit `AUDIT_ROOTS` covers skills, commands and agents (the contract under core is not audited); repo-setup detector `_REPO_CODE_SPAN_RE` (line 938) and `_check_repo_setup_gated` (line 953) run on the whole contract through `test_every_repo_setup_line_is_gated` (line 1200).
- tests/commands/test_worktrees_command.py: `test_boundaries_and_the_worker_rule`, `test_no_em_or_en_dash`, `test_the_command_is_thin`, `test_no_text_says_every_verb_is_a_dry_run`.
- tests/core/test_how_we_work_worktree_policy.py: `_KEY_PHRASES`.
- src/superclaude/core/WORKER-CONTRACT.md: bullets Completion, Run note, Wake order, Stage progress, Never-as-worker list, Never; text "amendment A5".

## Dependents

- WORKER-CONTRACT.md: read by the 13 `_duties()` tests, the never-as-worker tests and the repo-setup gate test of test_worker_contract.py; the Wake order text is pinned to a design note.
- worktrees.md: read by tests/commands/test_worktrees_command.py and scanned by the write-verb audit of test_worker_contract.py.
- HOW-WE-WORK.md and its plugin mirror: read by tests/core/test_how_we_work_worktree_policy.py (500-word cap, mirror equal).
- docs/user-guide/commands.md: read by tests/commands/test_worktrees_command.py (banned phrases).
- No other indexed file depends on the changed test files.

## Pre-check

34 of 34 checks passed on 2026-12-01 (files exist; every named test, helper, bullet and quoted replacement text found; worktrees.md has 90 lines). The repair added one more dependent (the repo-setup gate test) and no task is missing for it. A later mechanical check of the repaired plan found every Task 6 phrase and Task 7 mutation string in the Task 1 text and no repo-setup detector hit.
