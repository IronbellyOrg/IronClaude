# Codegraph grounding: TASK-WF-designSpec-20261213-055531

## Run state

- index_state: fresh
- checked_at: 2026-12-13T05:56:36Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1319
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1319
- access: mcp (the seven lookup tools are listed; `codegraph_status` reported "Changes since index: 0 added, 0 modified, 0 removed")
- tokens: none (the graph does not index the tests, because they load `remediate.py` by file path; test consumers below come from Grep and Read)

## Resolved symbols

Resolved with `codegraph_node {symbolsOnly:true}` on `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (73 symbols) and confirmed by Read in the design step of this session (same working tree, no change since):

- `ROUTES` line 36 (used at 98 and 1323), `ID_RE` line 38, `REGEN_CAP` line 68, `route` line 71, `_cmd_route` line 125, `_tasks` line 150, `_real_dir` line 157, `_check_tree` line 161, `_key_idx` line 255, `_set_key` line 296, `_contract_edit` line 425, `archive` line 464, `restore` line 549, `_read_regenerations` line 587, `mark` line 612, `place` line 702, `release` line 767, `_gate_package` line 980, `gate` line 1209, `main` line 1307 (route subparser at 1318, mark `--route` choices at 1387).
- Other named files, resolved by Read: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (sections 1 to 7), `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Wave 4R at 97-103, keep-list at 109, Will Not at 117), `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/agents/workflow-reviser.md` (tools line 5), `src/superclaude/output-styles/pragmatic.md` (S2 at 319, Medium bullet at 323), `src/superclaude/core/WORKER-CONTRACT.md` (O8 at 325), `src/superclaude/commands/workflow.md` (54, 102), `tests/skills/test_workflow_remediation.py`, `tests/skills/test_worker_contract.py` (O8 row 4592-4601, order check 4632-4642), `tests/agents/test_workflow_reviser_readonly.py`.

## Dependents

- `route` (def 71): one caller, `_cmd_route` (def line 125); impact depth 2: `route`, `_cmd_route`, `main`. Test callers (Read and Grep): `tests/skills/test_workflow_remediation.py` lines 20-185 (route rows, CLI tests, `REGEN_CAP` at 117, `regenerations=` at 123 and 1187, `--regenerations` at 149-155, `--regenerated-already` at 176) and the prose pins at 1091-1134. No other file in `src/`, `docs/` or `tests/` passes `--regenerations` or `--regenerated-already`; the same text is mirrored in `plugins/superclaude/skills/sc-workflow-protocol/` (SKILL.md, refs/remediation.md, refs/return-contract.md, scripts/remediate.py).
- `_read_regenerations` (def 587): callers `mark` (def line 612, call at 659) and `place` (def line 702, call at 736); impact: `mark`, `main`, `place`.
- `place` (def 702): one caller, `main` (def line 1307).
- `gate` (def 1209) and `mark`: not changed by this plan; consumers are `/sc:implement`, `/sc:pr-submit` and the launch guard (Read of `refs/remediation.md` section 6).
- Pins on the shared wording (Grep and Read): `tests/skills/test_review_severity_rule.py:181-204` (11 verbatim copies), `tests/skills/test_implement_severity_static.py:504-515`, `tests/skills/test_review_severity_mapping.py:123-133`, `tests/skills/test_plan_gate.py:220-229`, `tests/commands/test_workflow_command.py:93-103` (command twin).

## Pre-check

Run before the reflect call (read-only; codegraph state unchanged, no second readiness check):

- Files: all 39 repo files the 18 tasks name exist (Bash `test -e` over the list, no MISSING line), plus the companion `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`.
- Symbols: `_read_regenerations`, `_cmd_route`, `place`, `mark`, `ID_RE`, `_tasks`, `_check_tree` resolve in `remediate.py` (Grep count above zero); `LINEAGE_KEYS` resolves to nothing because the plan creates it (Task 5), as intended.
- S2 line numbers named in Task 15 match the files (rf-qa 109, rf-qa-qualitative 109, reflect-reviewer 120, agent_template_qa 162, skill_template 830, 01_mdtm 645, 02_mdtm 656, the four QA prompts 12, 28, 29, 28); `pragmatic.md` S2 is at 319.
- Dependents of the touched symbols that no task names: none found. A Grep of `src/`, `docs/` and `tests/` for the old flags and for "never repaired", "more than once per run" and "regenerates at most once" finds only files the tasks already name (`refs/remediation.md`, `SKILL.md`, `refs/return-contract.md`, `commands/workflow.md`, `docs/user-guide/commands.md`, `WORKER-CONTRACT.md`, the two test files) and the plugin mirrors (Task 18). `docs/designs/surgical-remediation.md` has seven Wave 4R mentions and gets one dated note (Task 17); its table stays a dated proposal.
- Unconfirmed by this pre-check (not graph facts): the graph does not index the tests, so the test lines in Tasks 1 to 12 come from Read in the design step; the implementation must re-read them before editing.
