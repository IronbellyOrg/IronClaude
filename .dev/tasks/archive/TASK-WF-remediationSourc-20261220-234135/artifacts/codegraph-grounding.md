# Codegraph grounding for TASK-WF-remediationSourc-20261220-234135

## Run state

- index_state: stale (the status call of 2026-12-20T22:43:05Z reports 106396 references left unresolved by an interrupted index run; 0 files added, modified or removed since the index)
- checked_at: 2026-12-20T23:39:48Z (the impact run, the latest readiness reading of this session)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1153
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1153
- access: mcp (lookup tools listed); tokens: graph:stale
- Consequence: the floor (Grep, Glob, Read) is the evidence for every task; graph rows were used only as leads and each was re-Read.

## Resolved symbols

- pr_head_ok: src/superclaude/pr_submit/fsm.py:665-689 (Read); _SHA40 and _BAD_BRANCH_NAMES: fsm.py:634-635 (Read); the new helper goes after line 689
- HALT_REASONS: src/superclaude/pr_submit/conflicts.py:151-178 (Read); REPORT_REASONS: conflicts.py:121-149
- Wave 6 line and the pre-push head guard: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338; the draft-mode bullet: SKILL.md:339; the CI push sentence: SKILL.md:342; Error Handling heading: SKILL.md:384 (Read)
- Step 10: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156-197 (Read); reason table around :304; the halt rule at :284
- Guard reference section 3: refs/merge-guard.md:153-159; state machine pre-push exception: refs/state-machine.md:214-220 (Read)
- Guarded driver: tests/pr_submit/test_merge_guard_scenarios.py:55-70 and pre_push at :290-298 (Read); make_repos: tests/pr_submit/test_conflict_scripts.py:161 (grep); WRITE_VERB_CLASSIFICATION: tests/skills/test_worker_contract.py:3383 (grep)

## Dependents

- pr_head_ok: 11 function callers and 4 file-level import rows, all in tests (tests/pr_submit/test_worktree_binding.py, test_pre_pr_checks.py, test_conflict_e2e.py and the throwaway repro file), plus 3 transitive rows in test_conflict_e2e.py; no production caller (the SKILL prose is not in the graph). The plan does not change pr_head_ok, so these stay valid; Task 1 adds a sibling helper and Task 7 reuses pr_head_ok as the old-guard witness. Source: impact report in the troubleshoot folder (counts are floors, index stale).
- HALT_REASONS: no caller edge; read by name in tests/pr_submit/test_conflicts_core.py:1304-1314 (Task 2 keeps that test passing).

## Pre-check

- Files named by the tasks all exist: fsm.py, conflicts.py, SKILL.md, refs/conflict-mechanical.md, refs/merge-guard.md, refs/state-machine.md, docs/developer-guide/pr-submit-merge-guard.md, tests/pr_submit/test_pre_pr_checks.py, test_conflicts_core.py, test_static_grep.py, test_conflict_sync_protocol.py, test_merge_guard_scenarios.py, test_conflict_scripts.py, tests/skills/test_worker_contract.py; tests/pr_submit/test_pr_open_check.py is created by Task 7.
- Symbols resolve: pr_head_ok, _SHA40, _BAD_BRANCH_NAMES, HALT_REASONS, Guarded, make_repos, WRITE_VERB_CLASSIFICATION.
- Dependents of touched symbols that no task names: none found; unverified because the index is stale.
- Not checked: the exact content of the pins at tests/pr_submit/test_static_grep.py around lines 670-750 against the new bullet (the executor's test run confirms it).
