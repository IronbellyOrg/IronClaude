# Codegraph grounding

## Run state

index_state: fresh (codegraph_status: 6448 files, 0 changes since index; 101 references pending from an interrupted index run, so graph rows are leads)
checked_at: 2026-12-27T13:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1442
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1442
access: mcp
graph: truncated-not-used (locations were resolved by text search and read, at HEAD 4f43c739f1)

## Resolved symbols

- scripts/worktree_cleanup.py: SHADOW_DIR 444, read_shadow_state 2620, nested checkouts 1650/1680/2563, status call 1754, archive_worktree 4570, removal 5529, origin rule 2430
- src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py: TOUCHED_RE 1841, _gate_touched 1901, _head_package 1949, gate 2265 (calls at 2272, 2276); no plugin copy tracked
- src/superclaude/cli/evidence/cli.py: _load_policy 74, E-EVIDENCE-POLICY-MISSING 88, _check_changes 444, submodule skip 454, check command 529-540
- src/superclaude/cli/sweep/probes.py: ALLOWED_GIT 112, ignore-submodules 119, _filter_drivers 1811, _filter_blocks_status 1859
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py: tracked_under 438, copy_issue_dir 463
- src/superclaude/cli/dev_archive: core.git 128, age_date 166, index reads 460-504, plan 565, head 622, stage 837-868; clean.plan_clean 454, ls-files 488, ls-tree 490
- tests/test_precommit_evidence_exclusions.py 62; tests/unit/test_shadow_results_rules.py 11 and 19

## Dependents

- core.git and core.stage: src/superclaude/cli/dev_archive/cli.py and clean.py
- _gate_touched and _head_package: gate() only
- always-staged rule: CLAUDE.md 35, src/superclaude/core/CLAUDE.md 37, core/WORKER-CONTRACT.md 46, sc-implement-protocol SKILL.md, refs/ledger.md, refs/managed-workspace.md, sc-reflect-protocol SKILL.md, refs/promotion-adapters.md, sc-workflow-protocol SKILL.md; tests test_project_claude_md_absolute_rules.py, test_implement_unattended.py, test_worker_contract.py, test_shadow_results_rules.py

## Pre-check

Run on the final plan, 2026-12-27. The grounding above was recorded for the earlier regenerated plan at HEAD 4f43c739f1 (unchanged since). Existing files named by the plan resolve; the names not found are files the plan creates, task artifacts, bare basenames, or a test path pattern. Dependent symbols were not looked up again for the final text.
