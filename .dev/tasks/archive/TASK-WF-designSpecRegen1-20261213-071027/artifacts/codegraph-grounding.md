# Codegraph grounding: TASK-WF-designSpecRegen1-20261213-071027

## Run state

- index_state: fresh
- checked_at: 2026-12-13T06:02:14Z (the readiness check of the reflect step of this run; the first check of the run, 2026-12-13T05:56:36Z, also read fresh; this regeneration runs Waves 0 to 3 again inside the same run and does not check again)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1319
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1319
- access: mcp (`codegraph_status` reported "Changes since index: 0 added, 0 modified, 0 removed")
- tokens: none (the graph does not index the tests, because they load `remediate.py` by file path; test consumers below come from Grep and Read)

## Resolved symbols

Same working tree as the first plan (no source file changed since); resolved by `codegraph_node {symbolsOnly:true}` on `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (73 symbols) in the design step and by Read:

- `ROUTES` line 36 (used at 98 and 1323), `ID_RE` line 38, `REGEN_CAP` line 68, `route` line 71, `_cmd_route` line 125, `_tasks` line 150, `_real_dir` line 157, `_check_tree` line 161, `_key_idx` line 255, `_set_key` line 296, `_contract_edit` line 425, `archive` line 464, `restore` line 549, `_read_regenerations` line 587, `mark` line 612, `place` line 702 (revision block at 739-744, revision log at 750-757, contract at 758-763), `release` line 767, `_gate_package` line 980, `gate` line 1209, `main` line 1307 (route subparser at 1318, mark `--route` choices at 1387, error handling at 1417-1424).
- Other named files resolved by Read: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (83 and 88 hold the stale sentences), `SKILL.md` (Wave 4R at 97-103), `refs/return-contract.md`, `src/superclaude/agents/workflow-reviser.md`, `src/superclaude/output-styles/pragmatic.md` (S2 at 319, Medium bullet at 323), `src/superclaude/core/WORKER-CONTRACT.md` (O8 at 325), `src/superclaude/commands/workflow.md` (44, 54, 100, 102), `tests/agents/test_agent_frontmatter_policy.py` (body pins at 245-291, `_body_sha256` at 294, `_OWNER_YES` at 50), `tests/skills/test_workflow_remediation.py`, `tests/skills/test_worker_contract.py`, `tests/agents/test_workflow_reviser_readonly.py`.

## Dependents

- `route` (def 71): one caller, `_cmd_route` (def line 125); impact depth 2: `route`, `_cmd_route`, `main`. Test callers: `tests/skills/test_workflow_remediation.py` lines 20-185 and the prose pins at 1091-1200; no other file passes `--regenerations` or `--regenerated-already`; the same text is mirrored in `plugins/superclaude/skills/sc-workflow-protocol/`.
- `_read_regenerations` (def 587): callers `mark` (call at 659) and `place` (call at 736). `place` (def 702): one caller, `main`.
- `gate` and `mark`: not changed by this plan.
- Pins on the shared wording and the twins: `tests/skills/test_review_severity_rule.py:181-204`, `tests/skills/test_implement_severity_static.py:504-515`, `tests/skills/test_review_severity_mapping.py:123-133`, `tests/skills/test_plan_gate.py:220-229`, `tests/commands/test_workflow_command.py:93-103` (skill and command twins), `tests/agents/test_workflow_reviser_readonly.py:52-55` (agent twin), `tests/agents/test_agent_frontmatter_policy.py:277,281,282,290` (four agent body hashes, newly named by this plan).

## Pre-check

Run after the plan passed the Wave 3 gate (read-only; no second readiness check):

- Files: all 28 repo paths the 21 tasks name in backticks exist (Python check over the plan text, no missing path), plus the companion `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`.
- Symbols: `_read_regenerations`, `_cmd_route`, `_body_sha256` and `_OWNER_YES` resolve (counts 3, 2, 4, 13); `LINEAGE_KEYS` resolves to nothing because task 9 creates it, as intended.
- Twins: `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` equals its source today (`cmp`), so the twin guard of task 4 passes on the unchanged code.
- Dependents of the touched symbols that no task names: none found beyond the first review's list; the unnamed ones that review found (the four agent body pins, `commands/workflow.md` lines 44 and 100, `SKILL.md` line 101, `refs/remediation.md` lines 83 and 88) are now named by tasks 4, 11 to 14, 15, 17 and 20.
- Unconfirmed by this pre-check (not graph facts): the graph does not index the tests, so the test lines in the tasks come from Read; the implementation must re-read them before editing.
