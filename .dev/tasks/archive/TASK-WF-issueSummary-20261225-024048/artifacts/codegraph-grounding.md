# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T02:41:22Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1170
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1170
- access: mcp
- tokens: none for the readiness check. Markdown is not indexed, so every Markdown lookup below used Grep and Read (the floor, normal evidence).

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| Standing order O1 | `src/superclaude/core/WORKER-CONTRACT.md:336` (bullet starting `- 2026-12-03 (O1):`) | Read |
| "The coordinator owns the review loop" | `src/superclaude/core/WORKER-CONTRACT.md:545` (the unattended implement route) and `:363` (freeze rule) | Grep, Read |
| Plan approval step | `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md:5-8` | Read |
| Planned plan-check command | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62-63`, `refs/chain.md:6`, `refs/plan-approval.md:6`; no code: Grep for `plan-check` and `plan_check` in `src/` finds only these lines | Grep |
| Command registration pattern | `src/superclaude/cli/main.py:608-610` (`coordinator_standing_group`); roster pin in `tests/cli/test_cli_registration.py:38` and `:117` | Read, Grep |
| Unattended build review check | function `gate` at `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:358`; rule at `src/superclaude/skills/sc-implement-protocol/refs/unattended.md:44` | Read |
| Stated limit of a home-folder store | `src/superclaude/cli/issue_pipeline/release.py:9-13` | Read |
| Order wording pins | `tests/skills/test_worker_contract.py:5484-5497` (`STANDING_ORDERS`, O1 limits), `tests/skills/test_coordinator_protocol.py:556-559`, `tests/skills/test_implement_unattended.py:811` | Read |
| Restatement of the order in docs | `docs/designs/issue-watcher-chain-map.md:141` (row WRK-04) | Read |

## Dependents

- `gate` (`unattended_report.py:358`): codegraph_callers shown/total 1/1: `main` in the same file (definition line 1254; resolution: def-line). Tests in `tests/skills/test_implement_unattended.py` exercise it.
- Phrase `passed review on disk`: `WORKER-CONTRACT.md:336`, `sc-coordinator-protocol/SKILL.md:62`, `tests/skills/test_coordinator_protocol.py:557`, `tests/skills/test_implement_unattended.py:811`, `docs/designs/issue-watcher-chain-map.md:141`.
- Phrase `the coordinator itself reads the passing result for the plan as it now stands`: `WORKER-CONTRACT.md:336`, `tests/skills/test_worker_contract.py:5493`, `docs/designs/issue-watcher-chain-map.md:141`.
- No copy of the coordinator skill or the worker contract under `plugins/` holds these phrases (Grep, 0 hits).

## Pre-check

- Wave 3 gate (full): passed. 5 tasks, 4 phases, every task has acceptance criteria, no checkbox or numbered line, the criteria id sits only on `Covers:` lines.
- Files named by tasks that exist today: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `refs/plan-approval.md`, `refs/chain.md`, `docs/designs/issue-watcher-chain-map.md`, `src/superclaude/cli/main.py`, `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`, `refs/unattended.md`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_implement_unattended.py`, `tests/cli/test_cli_registration.py`.
- Files a task creates: `src/superclaude/cli/coordinator.py`, `tests/cli/test_coordinator_plan_check.py` (Task 4).
- Symbols: `gate` resolves (`unattended_report.py:358`); `STANDING_ORDERS` is at `tests/skills/test_worker_contract.py:5485`.
- Dependents of touched symbols that no task names: none found (Grep; an empty graph answer is not proof of absence).
- Count: 12 existing files confirmed, 2 new, 0 unresolved.
