# Codegraph grounding

## Run state

- index_state: fresh (status call: 0 added, 0 modified, 0 removed since the last index)
- checked_at: 2026-12-16T07:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1350-o1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1350-o1
- access: mcp
- tokens: graph:unresolved (status reports 26024 references pending from an interrupted index run, so caller and impact edges may be missing; every dependent below was found with Grep and Read instead)

## Resolved symbols

- `MAX_FIX_CYCLES` (constant) in src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py line 41; used by `route()` (guard `fix_cycles > MAX_FIX_CYCLES` and row R1), `_cycles()` (argparse type for `--fix-cycles`), `_chain_cycles()` (refuses a chain longer than the cap).
- Standing orders O1 (line 328) and O8 (line 335), WC-17 (line 67) in src/superclaude/core/WORKER-CONTRACT.md.
- src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md and row 3 of the wave table in src/superclaude/skills/sc-coordinator-protocol/SKILL.md.

## Dependents

- Tests that pin the old cap: tests/skills/test_workflow_remediation.py (line 323 `MAX_FIX_CYCLES == 2`, line 341 bad count 3, line 364 comment, cycles=2 escalate cases around lines 632 to 821, doc pins at lines 2617, 2631, 2660, 2681, 2720, 2738, 2772, 2841, 2857), tests/skills/test_worker_contract.py (STANDING_ORDERS table around line 5350, O8 entry around line 5428, WC-17 test around line 5513), tests/skills/test_coordinator_protocol.py (`check_refs_agree_with_orders`, line 527 onward).
- Tracked mirrors, identical to src today: plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py, plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md, plugins/superclaude/skills/sc-workflow-protocol/SKILL.md, plugins/superclaude/commands/workflow.md. No generator writes them; they are copied by hand and must stay byte-identical.

## Pre-check

Checked 2026-12-16 with Grep and Read (index edges incomplete, graph:unresolved): all 15 files the six tasks name exist; MAX_FIX_CYCLES is read at the three places Task 3 lists; the pinned test lines were read. Dependents no task names: tests/skills/test_spec_panel_diffgate_fold.py and the stoprule tests already use the 4-review wording and are not touched; plugins/superclaude has no copy of the coordinator or WORKER-CONTRACT files.
